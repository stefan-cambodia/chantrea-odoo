"""Commandes à distance à la caisse (lot 19, D97 à D100)."""
from collections import defaultdict

from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart

from .res_company import REGLES


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Lus par la caisse (pos.config est chargé en entier). Calcul et non champ lié : root_id n'est pas
    # cherchable, un champ lié à travers lui fait avertir Odoo à chaque démarrage.
    chantrea_distance_regle = fields.Selection(REGLES, string="Prescription-only medicines ordered remotely",
                                               compute="_compute_chantrea_distance_regle")
    chantrea_frais_livraison_id = fields.Many2one(
        "product.product", string="Delivery fee product", compute="_compute_chantrea_frais_livraison_id")

    @api.depends("company_id")
    def _compute_chantrea_distance_regle(self):
        for config in self:
            config.chantrea_distance_regle = config.company_id.sudo().root_id.chantrea_distance_regle

    def _compute_chantrea_frais_livraison_id(self):
        produit = self.env.ref("chantrea_pharmacie_distance.produit_frais_livraison", raise_if_not_found=False)
        for config in self:
            config.chantrea_frais_livraison_id = produit


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_commande_distance_id = fields.Many2one("chantrea.commande.distance", string="Remote order",
                                                    readonly=True, index="btree_not_null")
    # Commande à distance rechargée à la caisse (identifiant) : le serveur en fait chantrea_commande_distance_id.
    chantrea_commande_distance = fields.Integer(string="Remote order (till)", copy=False)

    @api.model
    def _process_order(self, order, existing_order):
        numero = order.get("chantrea_commande_distance")
        commande = self.env["chantrea.commande.distance"].browse(int(numero)).exists() if numero else False
        session = self.env["pos.session"].browse(order.get("session_id") or [])
        # Seulement une commande prête de la pharmacie de cette caisse.
        # Jamais un retour ni un ticket à zéro, ni une commande déjà encaissée (D5).
        order["chantrea_commande_distance_id"] = commande.id if (
            commande and commande.state in ("prete", "en_route") and not commande.pos_order_id
            and float(order.get("amount_total") or 0) > 0
            and commande.pharmacie_id == session.config_id.chantrea_pharmacie_id) else False
        return super()._process_order(order, existing_order)

    def _chantrea_anomalies(self):
        """Ticket d'une commande à distance moins cher que la préparation, ou sans tous ses médicaments (audit du
        lot 20, D5) : signalé comme les autres écarts aux règles de la pharmacie."""
        anomalies = super()._chantrea_anomalies()
        commande = self.chantrea_commande_distance_id.sudo()
        if not commande:
            return anomalies
        if self.currency_id.compare_amounts(self.amount_total, commande.montant) < 0:
            ajouter_ecart(anomalies, "distance", self.env._(
                "Remote order %(name)s: ticket total %(total)s below the prepared amount %(amount)s.",
                name=commande.name, total=self.amount_total, amount=commande.montant))
        vendues = defaultdict(float)
        for ligne in self.lines:
            vendues[ligne.product_id] += ligne.qty
        manquants = commande.ligne_ids.filtered(lambda l: vendues[l.product_id] < l.quantite)
        if manquants:
            ajouter_ecart(anomalies, "distance", self.env._(
                "Remote order %(name)s: prepared medicines missing from the ticket: %(products)s.",
                name=commande.name, products=", ".join(manquants.product_id.mapped("display_name"))))
        return anomalies

    def _process_saved_order(self, draft):
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self.chantrea_commande_distance_id:
            self.chantrea_commande_distance_id.sudo()._depuis_vente(self)
        return resultat


class PosPayment(models.Model):
    _inherit = "pos.payment"

    def _chantrea_rattacher_verification(self):
        """Le QR KHQR d'une commande à distance ne vaut que pour le ticket de cette commande : repris sur une
        autre vente (commande annulée et remboursée, par exemple), le paiement est signalé, jamais « vérifié »
        (audit du lot 20, D4)."""
        self.ensure_one()
        if self.chantrea_khqr_md5:
            commande = self.env["chantrea.commande.distance"].sudo().search(
                [("khqr_md5", "=", self.chantrea_khqr_md5)], limit=1)
            if commande and self.pos_order_id.chantrea_commande_distance_id != commande:
                self.sudo().write({"chantrea_khqr_etat": "ecart"})
                self._chantrea_signaler_khqr()
                return
        return super()._chantrea_rattacher_verification()
