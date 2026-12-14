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
        self._chantrea_lots_mis_de_cote(anomalies)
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

    def _chantrea_lots_mis_de_cote(self, anomalies):
        """Vente qui a pris un lot mis de côté pour une autre commande à distance (caisse hors ligne, ou ouverte avant
        la préparation, lot 34, D150) : la vente payée passe, elle est à vérifier, et la commande est avertie."""
        pharmacie = self.config_id.chantrea_pharmacie_id
        lignes = self.lines.filtered(lambda l: l.qty > 0 and l.pack_lot_ids)
        if not pharmacie or not lignes or self.amount_total < 0:
            return
        propre = ("chantrea.commande.distance", self.chantrea_commande_distance_id.id)
        Lot = self.env["stock.lot"].sudo()
        vendus = defaultdict(float)
        for ligne in lignes:
            for nom in set(ligne.pack_lot_ids.mapped("lot_name")):
                lot = Lot.search([("product_id", "=", ligne.product_id.id), ("name", "=", nom)], limit=1)
                if lot:
                    vendus[lot] += ligne.qty / max(len(ligne.pack_lot_ids), 1)
        if not vendus:
            return
        mis_de_cote = self.env["chantrea.stock.reserve"]._quantites(pharmacie, Lot.browse([l.id for l in vendus]),
                                                                    sauf=propre)
        if not mis_de_cote:
            return
        stock = pharmacie.sudo().warehouse_id.lot_stock_id
        sortie_faite = any(p.state == "done" for p in self.picking_ids)
        for lot, quantite in vendus.items():
            reserve = mis_de_cote.get((pharmacie.id, lot.id), 0.0)
            if not reserve:
                continue
            en_stock = sum(self.env["stock.quant"].sudo().search([
                ("lot_id", "=", lot.id), ("location_id", "child_of", stock.id)]).mapped("quantity"))
            reste = en_stock if sortie_faite else en_stock - quantite
            if reste >= reserve - 1e-6:
                continue
            commandes = self.env["chantrea.commande.distance"].sudo().browse(self.env["chantrea.stock.reserve"].sudo().search([
                ("pharmacie_id", "=", pharmacie.id), ("lot_id", "=", lot.id),
                ("res_model", "=", "chantrea.commande.distance"), ("res_id", "!=", propre[1] or 0)]).mapped("res_id"))
            noms = ", ".join(commandes.mapped("name"))
            ajouter_ecart(anomalies, "distance", self.env._(
                "%(product)s: lot %(lot)s was set aside for remote order %(orders)s and sold here: prepare that order "
                "again.", product=lot.product_id.display_name, lot=lot.name, orders=noms))
            for commande in commandes:
                if not commande.activity_ids.filtered(lambda a: lot.name in (a.summary or "")):
                    commande.activity_schedule(
                        "mail.mail_activity_data_todo", user_id=commande._responsable().id or self.env.uid,
                        summary=self.env._("Prepare %(order)s again: lot %(lot)s sold", order=commande.name,
                                           lot=lot.name),
                        note=self.env._("Sale %(sale)s took lot %(lot)s of %(product)s set aside for this order.",
                                        sale=self.name, lot=lot.name, product=lot.product_id.display_name))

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
