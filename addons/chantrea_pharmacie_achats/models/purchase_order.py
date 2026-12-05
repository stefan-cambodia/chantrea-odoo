"""Commandes fournisseur des pharmacies (lot 15).

D75 : seul un manager des pharmacies confirme une commande d'une pharmacie (le pharmacien prépare).
D77 : prix ramené à l'unité du médicament, ligne signalée quand un autre fournisseur est moins cher ;
      le tarif du fournisseur prend le prix de chaque commande confirmée.
D78 : marge sur le prix de vente public sous un seuil : ligne signalée, prix acceptés par le manager
      à la confirmation (nom et date notés sur la commande).
"""
from collections import defaultdict

import logging
from contextvars import ContextVar

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.tools import float_compare

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

# Confirmation en cours par un manager (button_approve, après son contrôle) : variable du serveur, que
# l'appelant ne peut pas fournir, contrairement au contexte (audit du lot 16).
CONFIRMATION_MANAGER = ContextVar("chantrea_confirmation_manager", default=False)
# Écrits seulement par l'application : acceptation des prix (D78), achat groupé (D76).
CHAMPS_SERVEUR = ("chantrea_prix_acceptes_par", "chantrea_prix_acceptes_le", "chantrea_achat_groupe_id")
ETATS_CONFIRMES = ("to approve", "purchase", "done")
# Ce qui change ce que l'on achète ou son prix, sur une ligne de commande.
CHAMPS_LIGNE_ACHAT = {"product_id", "product_qty", "product_uom_qty", "product_uom_id", "price_unit",
                      "technical_price_unit", "discount", "tax_ids", "order_id"}


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    chantrea_pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy",
                                            compute="_compute_chantrea_pharmacie_id")
    chantrea_achat_groupe_id = fields.Many2one("chantrea.achat.groupe", string="Grouped purchase", readonly=True,
                                               copy=False, index="btree_not_null")
    chantrea_alerte_marge = fields.Boolean(string="Margin too low", compute="_compute_chantrea_alertes")
    chantrea_alerte_prix = fields.Boolean(string="Cheaper elsewhere", compute="_compute_chantrea_alertes")
    chantrea_prix_acceptes_par = fields.Many2one("res.users", string="Prices accepted by", readonly=True, copy=False)
    chantrea_prix_acceptes_le = fields.Datetime(string="Prices accepted on", readonly=True, copy=False)

    @api.depends("company_id")
    def _compute_chantrea_pharmacie_id(self):
        pharmacies = self.env["chantrea.pharmacie"].sudo().search([("company_id", "in", self.company_id.ids)])
        par_societe = {pharmacie.company_id: pharmacie for pharmacie in pharmacies}
        for commande in self:
            commande.chantrea_pharmacie_id = par_societe.get(commande.company_id, False)

    @api.depends("order_line.chantrea_alerte_marge", "order_line.chantrea_alerte_prix")
    def _compute_chantrea_alertes(self):
        for commande in self:
            commande.chantrea_alerte_marge = any(commande.order_line.mapped("chantrea_alerte_marge"))
            commande.chantrea_alerte_prix = any(commande.order_line.mapped("chantrea_alerte_prix"))

    def _chantrea_verifier_manager(self):
        """D75 : une commande d'une pharmacie n'est confirmée que par un manager des pharmacies."""
        if self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager"):
            return
        if any(commande.chantrea_pharmacie_id for commande in self):
            raise AccessError(self.env._(
                "Only a pharmacies manager can confirm a purchase order of a pharmacy. "
                "Send the request for quotation to a manager."))

    def _chantrea_confirmation_libre(self):
        """Hors confirmation par un manager, un pharmacien ne fait pas passer une commande de pharmacie à
        « confirmée » par une simple écriture (D75, audit du lot 16)."""
        return self.env.su or CONFIRMATION_MANAGER.get() or self.env.user.has_group("chantrea_pharmacie.groupe_manager")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
            if vals.get("state") in ETATS_CONFIRMES and not self._chantrea_confirmation_libre():
                raise AccessError(self.env._("A purchase order is confirmed with its button."))
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
        if vals.get("state") in ETATS_CONFIRMES and not self._chantrea_confirmation_libre() \
                and self.filtered("chantrea_pharmacie_id"):
            raise AccessError(self.env._(
                "Only a pharmacies manager can confirm a purchase order of a pharmacy. "
                "Send the request for quotation to a manager."))
        return super().write(vals)

    def button_draft(self):
        # Prix acceptés pour une commande remise en brouillon : à accepter de nouveau (D78).
        self.sudo().write({"chantrea_prix_acceptes_par": False, "chantrea_prix_acceptes_le": False})
        return super().button_draft()

    def button_confirm(self):
        a_confirmer = self.filtered(lambda c: c.state in ("draft", "sent"))
        a_confirmer._chantrea_verifier_manager()
        a_accepter = a_confirmer.filtered(
            lambda c: c.chantrea_pharmacie_id and c.chantrea_alerte_marge and not c.chantrea_prix_acceptes_par)
        if a_accepter:
            if len(self) > 1:
                raise UserError(self.env._(
                    "%(orders)s: purchase prices leave a margin below the minimum. Confirm these orders one by "
                    "one to accept their prices.", orders=", ".join(a_accepter.mapped("name"))))
            return a_accepter._chantrea_action_accepter_prix()
        return super().button_confirm()

    def button_approve(self, force=False):
        self._chantrea_verifier_manager()
        # Appelé directement, button_approve ne doit pas confirmer des prix à marge trop faible non acceptés (D78).
        sans_accord = self.filtered(lambda c: c.chantrea_pharmacie_id and c.chantrea_alerte_marge
                                    and not c.chantrea_prix_acceptes_par)
        if sans_accord:
            raise UserError(self.env._("%s: accept the purchase prices first (button Confirm Order).",
                                       ", ".join(sans_accord.mapped("name"))))
        jeton = CONFIRMATION_MANAGER.set(True)
        try:
            resultat = super().button_approve(force=force)
        finally:
            CONFIRMATION_MANAGER.reset(jeton)
        self.filtered(lambda c: c.state == "purchase" and c.chantrea_pharmacie_id)._chantrea_mettre_a_jour_tarifs()
        return resultat

    def _chantrea_action_accepter_prix(self):
        self.ensure_one()
        assistant = self.env["chantrea.confirmation.prix"].create({
            "order_id": self.id,
            "ligne_ids": [(6, 0, self.order_line.filtered("chantrea_alerte_marge").ids)],
        })
        return {
            "type": "ir.actions.act_window", "res_model": "chantrea.confirmation.prix", "res_id": assistant.id,
            "view_mode": "form", "target": "new", "name": self.env._("Accept the purchase prices"),
        }

    def _chantrea_mettre_a_jour_tarifs(self):
        """D77 : le tarif de base du fournisseur (la plus petite quantité minimale, 1 au plus) prend le
        prix de la commande et devient commun aux pharmacies ; créé s'il n'existe pas. Les tarifs par
        quantité ne sont pas touchés."""
        Tarif = self.env["product.supplierinfo"].sudo()
        for commande in self:
            fournisseur = commande.partner_id.commercial_partner_id
            for ligne in commande.order_line.filtered(lambda l: l.product_id and not l.display_type
                                                      and l.product_qty > 0):
                modele = ligne.product_id.product_tmpl_id
                tarifs = modele.sudo().seller_ids.filtered(
                    lambda s: s.partner_id.commercial_partner_id == fournisseur
                    and s.product_id in (ligne.product_id, self.env["product.product"])
                    and float_compare(s.min_qty, 1.0, precision_digits=3) <= 0
                    and (not s.company_id or s.company_id == commande.company_id.root_id
                         or s.company_id == commande.company_id))
                # Tarif commun à toutes les pharmacies (Odoo le crée dans la société de la commande).
                valeurs = {"price": ligne.price_unit, "discount": ligne.discount, "currency_id": commande.currency_id.id,
                           "product_uom_id": ligne.product_uom_id.id, "company_id": False}
                tarif = tarifs.sorted(lambda s: (s.min_qty, not s.product_id, s.sequence, s.id))[:1]
                if tarif:
                    if (tarif.price, tarif.discount, tarif.currency_id, tarif.product_uom_id, tarif.company_id) != (
                            ligne.price_unit, ligne.discount, commande.currency_id, ligne.product_uom_id,
                            self.env["res.company"]):
                        tarif.write(valeurs)
                else:
                    Tarif.create({**valeurs, "partner_id": fournisseur.id, "product_tmpl_id": modele.id, "min_qty": 0.0})
        _logger.info("Tarifs fournisseurs mis à jour d'après %s.", ", ".join(self.mapped("name")))

    def action_chantrea_prix_fournisseurs(self):
        """Comparaison des prix fournisseurs des médicaments de la commande (D77)."""
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("chantrea_pharmacie_achats.action_prix_fournisseurs")
        action["domain"] = [("product_id", "in", self.order_line.product_id.ids), ("company_id", "=", self.company_id.id)]
        action["context"] = {}
        action["display_name"] = self.env._("Supplier prices for %s", self.name)
        return action


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    chantrea_prix_unite = fields.Float(
        string="Price per unit", compute="_compute_chantrea_prix", digits="Product Price",
        help="Purchase price per unit of the medicine (tablet, capsule…), discount deducted, in the currency of the "
             "company.")
    chantrea_prix_vente = fields.Float(
        string="Sale price per unit", compute="_compute_chantrea_prix", digits="Product Price",
        help="Public sale price of the medicine per unit, excluding taxes.")
    chantrea_marge = fields.Float(string="Margin (%)", compute="_compute_chantrea_prix", digits=(16, 1),
                                  help="Margin on the public sale price, excluding taxes.")
    chantrea_alerte_marge = fields.Boolean(string="Margin too low", compute="_compute_chantrea_prix")
    chantrea_meilleur_prix = fields.Float(
        string="Best other price", compute="_compute_chantrea_prix", digits="Product Price",
        help="Lowest price per unit of another supplier: last purchase in the last 12 months or price list.")
    chantrea_meilleur_fournisseur_id = fields.Many2one("res.partner", string="Cheaper supplier",
                                                       compute="_compute_chantrea_prix")
    chantrea_alerte_prix = fields.Boolean(string="Cheaper elsewhere", compute="_compute_chantrea_prix")

    def _chantrea_verifier_commande_ouverte(self, commandes, champs):
        """Une commande de pharmacie confirmée ne change plus de produits, de quantités ni de prix, sauf par un
        manager : sinon un pharmacien achèterait plus, ou plus cher, que ce qui a été confirmé (D75, D78)."""
        if not (champs & CHAMPS_LIGNE_ACHAT) or commandes._chantrea_confirmation_libre():
            return
        confirmees = commandes.filtered(lambda c: c.state in ETATS_CONFIRMES and c.chantrea_pharmacie_id)
        if confirmees:
            raise AccessError(self.env._(
                "%s: a confirmed order of a pharmacy is changed by a pharmacies manager.",
                ", ".join(confirmees.mapped("name"))))

    @api.model_create_multi
    def create(self, vals_list):
        commandes = self.env["purchase.order"].browse({v["order_id"] for v in vals_list if v.get("order_id")})
        self._chantrea_verifier_commande_ouverte(commandes, {"order_id"})
        return super().create(vals_list)

    def write(self, vals):
        commandes = self.order_id | self.env["purchase.order"].browse(vals.get("order_id") or [])
        self._chantrea_verifier_commande_ouverte(commandes, set(vals))
        if {"price_unit", "discount", "product_uom_id", "product_id"} & set(vals):
            # Prix changé après l'acceptation d'un manager : à accepter de nouveau (D78).
            self.order_id.filtered(lambda c: c.state in ("draft", "sent") and c.chantrea_prix_acceptes_par).sudo().write(
                {"chantrea_prix_acceptes_par": False, "chantrea_prix_acceptes_le": False})
        return super().write(vals)

    @api.depends("price_unit", "discount", "product_id", "product_uom_id", "order_id.partner_id",
                 "order_id.currency_id", "order_id.company_id")
    def _compute_chantrea_prix(self):
        Prix = self.env["chantrea.prix.fournisseur"].sudo()
        Prix.invalidate_model()  # vue SQL : relue après les commandes confirmées dans la même transaction
        lignes = self.filtered(lambda l: l.product_id and not l.display_type)
        autres = Prix.search_fetch([("product_id", "in", lignes.product_id.ids), ("prix_reference", ">", 0),
                                    ("company_id", "in", lignes.order_id.company_id.ids)],
                                   ["product_id", "partner_id", "company_id", "prix_reference"])
        par_produit = defaultdict(lambda: Prix)  # (médicament, société) → prix des fournisseurs, lus une fois
        for prix_fournisseur in autres:
            par_produit[prix_fournisseur.product_id.id, prix_fournisseur.company_id.id] |= prix_fournisseur
        memoire = {}  # prix de vente hors taxes : taxes filtrées une fois par médicament et société
        for ligne in self:
            valeurs = {"chantrea_prix_unite": 0.0, "chantrea_prix_vente": 0.0, "chantrea_marge": 0.0,
                       "chantrea_alerte_marge": False, "chantrea_meilleur_prix": 0.0,
                       "chantrea_meilleur_fournisseur_id": False, "chantrea_alerte_prix": False}
            if ligne in lignes:
                commande = ligne.order_id
                societe = commande.company_id or self.env.company
                produit = ligne.product_id.with_company(societe)
                prix = ligne.product_uom_id._compute_price(ligne.price_unit_discounted, produit.uom_id) \
                    if ligne.product_uom_id else ligne.price_unit_discounted
                prix = commande.currency_id._convert(prix, societe.currency_id, societe,
                                                     commande.date_order or fields.Date.context_today(ligne),
                                                     round=False) if commande.currency_id else prix
                vente, marge, faible = produit._chantrea_marge(prix, societe, memoire)
                fournisseur = commande.partner_id.commercial_partner_id
                concurrents = par_produit[produit.id, societe.id].filtered(lambda p: p.partner_id != fournisseur)
                meilleur = concurrents.sorted("prix_reference")[:1]
                ecart = societe.chantrea_achat_ecart_prix / 100.0
                valeurs.update({
                    "chantrea_prix_unite": prix, "chantrea_prix_vente": vente, "chantrea_marge": marge,
                    "chantrea_alerte_marge": faible and bool(commande.chantrea_pharmacie_id),
                    "chantrea_meilleur_prix": meilleur.prix_reference,
                    "chantrea_meilleur_fournisseur_id": meilleur.partner_id.id,
                    "chantrea_alerte_prix": bool(meilleur) and prix > 0
                    and meilleur.prix_reference < prix * (1 - ecart) - 1e-9,
                })
            ligne.update(valeurs)
