"""Avoirs fournisseur attendus après un retour (lot 15, D79).

Chaque retour au fournisseur validé dans une pharmacie (assistant du lot 8, fin d'un rappel du lot 10,
retour natif d'une réception) crée un avoir attendu : lots, quantités, valeur au prix d'achat de la
commande d'origine du lot (au coût à défaut). Le retour est lié à la ligne de commande d'origine quand le
lot a été reçu dans la même pharmacie : la commande native en tient compte (quantité reçue diminuée).
Depuis la fiche : créer l'avoir (brouillon d'avoir fournisseur natif) ou rattacher un avoir déjà saisi ;
état d'après les avoirs comptabilisés, hors taxes ; relance après N jours ; abandon par un manager.
"""
import logging
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur
from odoo.tools import format_date

_logger = logging.getLogger(__name__)

ETATS = [("attendu", "Expected"), ("partiel", "Partly received"), ("recu", "Settled"), ("abandonne", "Written off")]


class StockLot(models.Model):
    _inherit = "stock.lot"

    def _chantrea_reception_achat(self, societe=None):
        """Dernière ligne de réception fournisseur liée à une commande de ce lot (dans la société donnée,
        sinon dans n'importe quelle pharmacie)."""
        self.ensure_one()
        domaine = [("lot_id", "=", self.id), ("state", "=", "done"), ("location_id.usage", "=", "supplier"),
                   ("move_id.purchase_line_id", "!=", False)]
        if societe:
            domaine.append(("company_id", "=", societe.id))
        return self.env["stock.move.line"].sudo().search(domaine, order="date desc, id desc", limit=1)


class ChantreaAvoirFournisseur(models.Model):
    _name = "chantrea.avoir.fournisseur"
    _description = "Expected supplier credit"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default="/")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, readonly=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    currency_id = fields.Many2one(related="company_id.currency_id", string="Currency")
    partner_id = fields.Many2one("res.partner", string="Supplier", required=True, readonly=True, tracking=True)
    picking_id = fields.Many2one("stock.picking", string="Return", required=True, readonly=True, index=True,
                                 ondelete="restrict")
    date = fields.Date(string="Returned on", required=True, readonly=True)
    motif = fields.Selection(related="picking_id.chantrea_retour_motif", string="Reason", store=True)
    user_id = fields.Many2one("res.users", string="Follow-up by", tracking=True,
                              help="Buyer of the original order, otherwise the responsible pharmacist: reminded "
                                   "when the credit is late.")
    ligne_ids = fields.One2many("chantrea.avoir.fournisseur.ligne", "avoir_id", string="Lots", readonly=True)
    montant_attendu = fields.Monetary(string="Expected (excl. tax)", compute="_compute_montants", store=True)
    facture_ids = fields.Many2many(
        "account.move", "chantrea_avoir_fournisseur_facture_rel", "avoir_id", "move_id", string="Credit notes",
        domain="[('move_type', '=', 'in_refund'), ('commercial_partner_id', '=', partner_id), "
               "('company_id', '=', company_id), ('state', '!=', 'cancel')]",
        help="Credit notes of the supplier for this return (posted ones count).")
    montant_recu = fields.Monetary(string="Received (excl. tax)", compute="_compute_montants", store=True)
    reste = fields.Monetary(string="Still expected", compute="_compute_montants", store=True)
    abandonne = fields.Boolean(string="Written off", readonly=True, copy=False, tracking=True)
    motif_abandon = fields.Text(string="Reason for writing off", tracking=True)
    state = fields.Selection(ETATS, string="Status", compute="_compute_montants", store=True, tracking=True)
    relance_le = fields.Date(string="Reminded on", readonly=True, copy=False)
    en_retard = fields.Boolean(string="Late", compute="_compute_en_retard", search="_search_en_retard")

    @api.depends("ligne_ids.montant", "facture_ids.state", "facture_ids.amount_untaxed_signed", "abandonne")
    def _compute_montants(self):
        for avoir in self:
            avoir.montant_attendu = sum(avoir.ligne_ids.mapped("montant"))
            avoir.montant_recu = sum(abs(f.amount_untaxed_signed) for f in avoir.facture_ids if f.state == "posted")
            avoir.reste = max(avoir.montant_attendu - avoir.montant_recu, 0.0)
            if avoir.abandonne:
                avoir.state = "abandonne"
            elif avoir.currency_id.compare_amounts(avoir.reste, 0.0) <= 0:
                avoir.state = "recu"
            elif avoir.montant_recu:
                avoir.state = "partiel"
            else:
                avoir.state = "attendu"

    def _delai_relance(self):
        return self.company_id.chantrea_avoir_relance_jours

    @api.depends("date", "state", "company_id.chantrea_avoir_relance_jours")
    def _compute_en_retard(self):
        aujourd_hui = fields.Date.context_today(self)
        for avoir in self:
            delai = avoir._delai_relance()
            avoir.en_retard = bool(avoir.state in ("attendu", "partiel") and delai
                                   and avoir.date + timedelta(days=delai) <= aujourd_hui)

    def _search_en_retard(self, operator, value):
        if operator not in ("=", "!=") or not isinstance(value, bool):
            return NotImplemented
        ids = self.search([("state", "in", ("attendu", "partiel"))]).filtered("en_retard").ids
        return [("id", "in" if (operator == "=") == value else "not in", ids)]

    # Le pharmacien rattache les avoirs reçus, choisit le suivi et le motif d'abandon ; le reste vient du retour
    # et des actions (audit du lot 16).
    _CHAMPS_SERVEUR = ("name", "pharmacie_id", "partner_id", "picking_id", "date", "ligne_ids", "montant_attendu",
                       "montant_recu", "reste", "abandonne", "state", "relance_le")

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("An expected supplier credit is created when a return is validated."))
        for vals in vals_list:
            vals["name"] = self.env["ir.sequence"].sudo().next_by_code("chantrea.avoir.fournisseur") or "/"
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
        if not self.env.su and "motif_abandon" in vals and self.filtered("abandonne"):
            raise UserError(self.env._("The reason of a written-off credit cannot be changed."))
        return super().write(vals)

    @api.constrains("facture_ids")
    def _check_factures(self):
        """Un avoir rattaché est un avoir de ce fournisseur, dans cette pharmacie : sinon n'importe quel avoir
        comptabilisé ferait passer l'avoir attendu pour reçu."""
        for avoir in self:
            etrangeres = avoir.facture_ids.filtered(
                lambda f: f.move_type != "in_refund" or f.company_id != avoir.company_id
                or f.commercial_partner_id != avoir.partner_id.commercial_partner_id)
            if etrangeres:
                raise UserError(self.env._("%(moves)s: not a credit note of %(supplier)s in this pharmacy.",
                                           moves=", ".join(etrangeres.mapped("display_name")),
                                           supplier=avoir.partner_id.display_name))

    # Création au retour

    @api.model
    def _creer_depuis_retour(self, retour):
        """Avoir attendu d'un retour au fournisseur validé dans une pharmacie (en sudo)."""
        pharmacie = self.env["chantrea.pharmacie"].sudo().search(
            [("warehouse_id", "=", retour.picking_type_id.warehouse_id.id)], limit=1)
        if not pharmacie or not retour.partner_id or self.sudo().search_count([("picking_id", "=", retour.id)]):
            return self.browse()
        societe = pharmacie.company_id
        lignes, acheteurs = [], self.env["res.users"]
        surfacture = {}  # ligne de commande -> quantité facturée au-delà de la quantité reçue (unité du produit)
        for ml in retour.move_line_ids.filtered(lambda ml: ml.quantity_product_uom > 0):
            produit = ml.product_id.with_company(societe)
            achat = ml.move_id.purchase_line_id
            if not achat and ml.lot_id:
                achat = ml.lot_id._chantrea_reception_achat(societe).move_id.purchase_line_id
                if not achat:
                    # Réception dans une autre pharmacie : son prix d'achat n'est repris que pour un achat groupé qui
                    # concernait aussi celle-ci (c'est alors son prix, D76) ; sinon, le coût de la pharmacie (R6).
                    autre = ml.lot_id._chantrea_reception_achat().move_id.purchase_line_id
                    if pharmacie in autre.order_id.chantrea_achat_groupe_id.pharmacie_ids:
                        achat = autre
            if achat and achat.product_uom_qty:
                prix = achat.price_subtotal / achat.product_uom_qty / (achat.order_id.currency_rate or 1.0)
                acheteurs |= achat.order_id.user_id
            else:
                prix = produit.standard_price
            lie = achat if achat and achat.company_id == societe else self.env["purchase.order.line"]
            deduit = 0.0
            if lie and ml.move_id.purchase_line_id == lie:
                # Retour lié à la commande : la quantité reçue a diminué. Ce qui n'était pas encore facturé est
                # simplement déduit de la facture du fournisseur ; seul le déjà facturé attend un avoir.
                if lie not in surfacture:
                    surfacture[lie] = max(lie.product_uom_id._compute_quantity(
                        lie.qty_invoiced - lie.qty_received, produit.uom_id, round=False), 0.0)
                credite = min(ml.quantity_product_uom, surfacture[lie])
                surfacture[lie] -= credite
                deduit = ml.quantity_product_uom - credite
            lignes.append((0, 0, {
                "product_id": produit.id, "lot_id": ml.lot_id.id, "quantite": ml.quantity_product_uom,
                "quantite_deduite": deduit, "prix_unite": prix, "au_cout": not achat, "purchase_line_id": lie.id}))
        avoir = self.sudo().create({
            "pharmacie_id": pharmacie.id, "partner_id": retour.partner_id.commercial_partner_id.id,
            "picking_id": retour.id, "date": fields.Date.context_today(self, retour.date_done),
            "user_id": (acheteurs[:1] or pharmacie._destinataire_des_rappels()).id, "ligne_ids": lignes})
        avoir.message_post(body=self.env._("Credit expected after the return %s.", retour.name))
        _logger.info("Pharmacie %s : avoir attendu %s de %s (%.2f) après le retour %s.", pharmacie.name, avoir.name,
                     avoir.partner_id.name, avoir.montant_attendu, retour.name)
        return avoir

    # Actions

    def _verifier_pharmacien(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can follow supplier credits."))

    def action_creer_avoir(self):
        """Brouillon d'avoir fournisseur natif, lignes liées à la commande d'origine quand il y en a une."""
        self._verifier_pharmacien()
        self.ensure_one()
        if self.state not in ("attendu", "partiel"):
            raise UserError(self.env._("This credit is not expected any more."))
        self.check_access("write")
        lignes = []
        for ligne in self.ligne_ids.filtered(lambda l: l.quantite > l.quantite_deduite):
            valeurs = {"product_id": ligne.product_id.id, "quantity": ligne.quantite - ligne.quantite_deduite,
                       "product_uom_id": ligne.product_id.uom_id.id, "price_unit": ligne.prix_unite,
                       "name": f"{ligne.product_id.display_name} – {ligne.lot_id.name or ''}"}
            if ligne.purchase_line_id:
                valeurs.update({"purchase_line_id": ligne.purchase_line_id.id,
                                "tax_ids": [(6, 0, ligne.purchase_line_id.tax_ids.ids)]})
            lignes.append((0, 0, valeurs))
        avoir = self.env["account.move"].with_company(self.company_id).create({
            "move_type": "in_refund", "partner_id": self.partner_id.id, "company_id": self.company_id.id,
            "currency_id": self.currency_id.id, "invoice_origin": self.name,
            "ref": self.env._("Return %s", self.picking_id.name), "invoice_line_ids": lignes,
        })
        self.facture_ids |= avoir
        self.message_post(body=self.env._("Draft credit note created: post it when the supplier's credit note "
                                          "arrives (its number in the reference)."))
        return {"type": "ir.actions.act_window", "res_model": "account.move", "res_id": avoir.id,
                "view_mode": "form", "name": self.env._("Credit note")}

    def action_abandonner(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can write off a supplier credit."))
        for avoir in self:
            if not avoir.motif_abandon:
                raise UserError(self.env._("Enter the reason for writing off this credit (it becomes a loss)."))
            avoir.check_access("write")
            avoir.sudo().abandonne = True
            avoir.activity_unlink(["mail.mail_activity_data_todo"])
        return True

    def action_reprendre(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can write off a supplier credit."))
        self.check_access("write")
        self.sudo().write({"abandonne": False})
        return True

    def action_voir_factures(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "account.move", "name": self.env._("Credit notes"),
                "view_mode": "list,form", "domain": [("id", "in", self.facture_ids.ids)],
                "context": {"default_move_type": "in_refund"}}

    @api.model
    def _rattacher(self, factures):
        """Avoirs comptabilisés dont une ligne vient d'une commande d'un retour : rattachés à son avoir attendu."""
        for facture in factures.filtered(lambda f: f.move_type == "in_refund"):
            achats = facture.invoice_line_ids.purchase_line_id
            if not achats:
                continue
            attendus = self.sudo().search([("state", "in", ("attendu", "partiel")),
                                           ("ligne_ids.purchase_line_id", "in", achats.ids),
                                           ("facture_ids", "not in", facture.ids)], order="date, id", limit=1)
            if attendus:
                attendus.facture_ids |= facture
                attendus.message_post(body=self.env._("Credit note %s attached.", facture.name))

    @api.model
    def _cron_relances(self):
        """Avoirs attendus depuis plus de N jours : une activité, une seule fois."""
        aujourd_hui = fields.Date.context_today(self)
        for avoir in self.search([("state", "in", ("attendu", "partiel")), ("relance_le", "=", False)]):
            if not avoir.en_retard:
                continue
            destinataire = avoir.user_id or self.env.ref("base.user_admin")
            env = self.with_context(lang=destinataire.lang or "en_US").env  # dans la langue du destinataire
            avoir.activity_schedule(
                "mail.mail_activity_data_todo", user_id=destinataire.id,
                summary=env._("Supplier credit still expected"),
                note=env._("%(supplier)s: %(amount)s still expected for the return %(picking)s of %(date)s.",
                           supplier=avoir.partner_id.name, amount=avoir.currency_id.format(avoir.reste),
                           picking=avoir.picking_id.name, date=format_date(env, avoir.date)))
            avoir.relance_le = aujourd_hui
            _logger.info("Avoir %s : relance envoyée à %s.", avoir.name, avoir.user_id.login)


class ChantreaAvoirFournisseurLigne(models.Model):
    _name = "chantrea.avoir.fournisseur.ligne"
    _description = "Expected supplier credit: lot"

    avoir_id = fields.Many2one("chantrea.avoir.fournisseur", string="Credit", required=True, ondelete="cascade",
                               index=True)
    currency_id = fields.Many2one(related="avoir_id.currency_id", string="Currency")
    product_id = fields.Many2one("product.product", string="Product", required=True)
    lot_id = fields.Many2one("stock.lot", string="Lot")
    quantite = fields.Float(string="Quantity", digits="Product Unit")
    quantite_deduite = fields.Float(
        string="Deducted from the bill", digits="Product Unit",
        help="Returned before the supplier's bill: the bill of the order is for less, no credit note is needed.")
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    prix_unite = fields.Float(string="Price per unit", digits="Product Price",
                              help="Purchase price of the original order, per unit (cost if none).")
    au_cout = fields.Boolean(string="At cost", help="No purchase order found for this lot: valued at cost.")
    montant = fields.Monetary(string="Amount", compute="_compute_montant", store=True)
    purchase_line_id = fields.Many2one("purchase.order.line", string="Purchase order line", index="btree_not_null")

    @api.depends("quantite", "quantite_deduite", "prix_unite")
    def _compute_montant(self):
        for ligne in self:
            ligne.montant = (ligne.quantite - ligne.quantite_deduite) * ligne.prix_unite
