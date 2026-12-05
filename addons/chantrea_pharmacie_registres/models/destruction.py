"""Procès-verbal de destruction des médicaments (lot 8, D49).

Le pharmacien prépare le procès-verbal (rempli depuis la quarantaine), puis le valide devant le
témoin : chaque ligne devient un rebut natif d'Odoo (sortie du stock et de sa valeur, vers
l'emplacement des pertes). Le registre des stupéfiants montre ces rebuts en sortie. Le PDF bilingue
numéroté sert aux signatures. Un procès-verbal qui contient un stupéfiant demande le représentant
des autorités (hypothèse à faire valider par le pharmacien responsable, comme D16).
"""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur, verifier_pharmacie_accessible

_logger = logging.getLogger(__name__)

METHODES = [("incineration", "Incineration"), ("authority", "Handed to the health authority"),
            ("encapsulation", "Encapsulation / inertization"), ("other", "Other")]


class ChantreaDestruction(models.Model):
    _name = "chantrea.destruction"
    _description = "Destruction report"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default=lambda self: self.env._("Draft"))
    pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", required=True, tracking=True,
        default=lambda self: self.env["chantrea.pharmacie"].search(
            [("company_id", "in", self.env.companies.ids)], limit=1))
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    date = fields.Date(string="Date", required=True, default=fields.Date.context_today, tracking=True)
    state = fields.Selection([("draft", "Draft"), ("done", "Done"), ("cancel", "Cancelled")], string="Status",
                             default="draft", required=True, readonly=True, tracking=True, copy=False)
    methode = fields.Selection(METHODES, string="Method", required=True, default="incineration", tracking=True)
    lieu = fields.Char(string="Place")
    temoin = fields.Char(string="Witness", tracking=True, help="Name and role of the person who witnesses the destruction.")
    autorite = fields.Char(string="Authority representative", tracking=True,
                           help="Required when narcotics or psychotropics are destroyed.")
    pharmacien_id = fields.Many2one("res.users", string="Validated by", readonly=True, copy=False)
    note = fields.Text(string="Notes")
    ligne_ids = fields.One2many("chantrea.destruction.ligne", "destruction_id", string="Lots", copy=True)
    scrap_ids = fields.One2many("stock.scrap", "chantrea_destruction_id", string="Scraps", readonly=True)
    valeur = fields.Float(string="Value at cost", compute="_compute_totaux", store=True, digits="Product Price")
    contient_stupefiant = fields.Boolean(string="Contains narcotics", compute="_compute_totaux", store=True)

    @api.depends("ligne_ids.valeur", "ligne_ids.product_id.chantrea_delivrance")
    def _compute_totaux(self):
        for destruction in self:
            destruction.valeur = sum(destruction.ligne_ids.mapped("valeur"))
            destruction.contient_stupefiant = any(
                ligne.product_id.product_tmpl_id.chantrea_delivrance == "stupefiant" for ligne in destruction.ligne_ids)

    # Écrits seulement par les actions (audit du lot 16) ; un procès-verbal validé ou annulé est figé.
    _CHAMPS_SERVEUR = ("state", "name", "pharmacien_id", "scrap_ids")

    @api.model_create_multi
    def create(self, vals_list):
        for valeurs in vals_list:
            refuser_champs_serveur(self, valeurs, self._CHAMPS_SERVEUR)
            verifier_pharmacie_accessible(self, valeurs)
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
        verifier_pharmacie_accessible(self, vals)
        self._verifier_brouillon()
        return super().write(vals)

    def _verifier_brouillon(self):
        if not self.env.su and self.filtered(lambda d: d.state != "draft"):
            raise UserError(self.env._("A validated or cancelled destruction report cannot be changed."))

    def _verifier_pharmacien(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can prepare or validate a destruction."))

    def action_remplir_quarantaine(self):
        """Ajoute le stock en quarantaine de la pharmacie qui n'est pas déjà sur le procès-verbal."""
        self._verifier_pharmacien()
        for destruction in self.filtered(lambda d: d.state == "draft"):
            quarantaine = destruction.pharmacie_id.quarantaine_location_id
            deja = {(l.lot_id, l.location_id) for l in destruction.ligne_ids}
            quants = self.env["stock.quant"].search([("location_id", "=", quarantaine.id), ("quantity", ">", 0)])
            destruction.ligne_ids = [(0, 0, {"product_id": q.product_id.id, "lot_id": q.lot_id.id,
                                             "location_id": q.location_id.id, "quantite": q.quantity})
                                     for q in quants if (q.lot_id, q.location_id) not in deja]
        return True

    def action_valider(self):
        """Rebuts natifs de chaque ligne ; numéro ; procès-verbal figé."""
        self._verifier_pharmacien()
        for destruction in self:
            if destruction.state != "draft":
                raise UserError(self.env._("Only a draft destruction report can be validated."))
            lignes = destruction.ligne_ids.filtered(lambda l: l.quantite > 0)
            if not lignes:
                raise UserError(self.env._("Add the lots to destroy."))
            if not destruction.temoin:
                raise UserError(self.env._("Enter the witness of the destruction."))
            if destruction.contient_stupefiant and not destruction.autorite:
                raise UserError(self.env._("Narcotics are destroyed in front of a representative of the health "
                                           "authority: enter their name."))
            destruction.check_access("write")
            destruction = destruction.sudo()
            pharmacie = destruction.pharmacie_id
            for ligne in lignes:
                ligne._verifier_disponible()
            Rebut = self.env["stock.scrap"].sudo().with_company(pharmacie.company_id)
            for ligne in lignes:
                produit = ligne.product_id.with_company(pharmacie.company_id)
                ligne.sudo().cout_unitaire = produit.standard_price
                rebut = Rebut.create({
                    "product_id": produit.id, "product_uom_id": produit.uom_id.id, "scrap_qty": ligne.quantite,
                    "lot_id": ligne.lot_id.id, "location_id": ligne.location_id.id,
                    "company_id": pharmacie.company_id.id, "chantrea_destruction_id": destruction.id})
                rebut.do_scrap()
            numero = self.env["ir.sequence"].sudo().next_by_code("chantrea.destruction") or "0"
            destruction.write({"name": f"DEST/{pharmacie.code}/{destruction.date.year}/{numero}", "state": "done",
                               "pharmacien_id": self.env.user.id})
            # Rebuts nommés d'après le procès-verbal : c'est la référence lue dans le registre des stupéfiants.
            destruction.scrap_ids.write({"name": destruction.name, "origin": destruction.name})
            destruction.scrap_ids.move_ids.write({"origin": destruction.name})
            _logger.info("Pharmacie %s : destruction %s validée par %s (%d lots, %.2f).", pharmacie.name,
                         destruction.name, self.env.user.login, len(lignes), destruction.valeur)
        return True

    def action_annuler(self):
        self._verifier_pharmacien()
        if self.filtered(lambda d: d.state != "draft"):
            raise UserError(self.env._("A validated destruction cannot be cancelled: the goods are gone."))
        self.check_access("write")
        self.sudo().state = "cancel"
        return True

    def action_imprimer(self):
        return self.env.ref("chantrea_pharmacie_registres.action_rapport_destruction").report_action(self)

    @api.ondelete(at_uninstall=False)
    def _unlink_brouillon(self):
        if self.filtered(lambda d: d.state == "done"):
            raise UserError(self.env._("A validated destruction report cannot be deleted."))


class ChantreaDestructionLigne(models.Model):
    _name = "chantrea.destruction.ligne"
    _description = "Destruction report: lot"
    _order = "destruction_id, product_id, id"

    destruction_id = fields.Many2one("chantrea.destruction", string="Destruction report", required=True,
                                     ondelete="cascade", index=True)
    pharmacie_id = fields.Many2one(related="destruction_id.pharmacie_id", store=True, string="Pharmacy")
    company_id = fields.Many2one(related="destruction_id.company_id", store=True, string="Branch")
    date = fields.Date(related="destruction_id.date", store=True, string="Date")
    state = fields.Selection(related="destruction_id.state", store=True, string="Status")
    product_id = fields.Many2one("product.product", string="Product", required=True,
                                 domain="[('is_storable', '=', True)]")
    lot_id = fields.Many2one("stock.lot", string="Lot", required=True, domain="[('product_id', '=', product_id)]")
    expiration_date = fields.Datetime(related="lot_id.expiration_date", string="Expiry")
    location_id = fields.Many2one("stock.location", string="From", required=True,
                                  domain="[('usage', '=', 'internal')]")
    quantite = fields.Float(string="Quantity", digits="Product Unit", required=True)
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    cout_unitaire = fields.Float(string="Unit cost", digits="Product Price", compute="_compute_cout", store=True,
                                 readonly=False, help="Cost of the product in the branch, fixed at validation.")
    valeur = fields.Float(string="Value", digits="Product Price", compute="_compute_valeur", store=True)

    @api.depends("product_id", "destruction_id.company_id")
    def _compute_cout(self):
        for ligne in self:
            if ligne.state != "done":
                ligne.cout_unitaire = ligne.product_id.with_company(ligne.destruction_id.company_id).standard_price

    @api.depends("quantite", "cout_unitaire")
    def _compute_valeur(self):
        for ligne in self:
            ligne.valeur = ligne.quantite * ligne.cout_unitaire

    @api.onchange("lot_id")
    def _onchange_lot_id(self):
        """Emplacement proposé : la quarantaine de la pharmacie si le lot y est, sinon son stock."""
        if self.lot_id and self.destruction_id.pharmacie_id:
            pharmacie = self.destruction_id.pharmacie_id
            quant = self.env["stock.quant"].search([
                ("lot_id", "=", self.lot_id.id), ("quantity", ">", 0),
                ("location_id", "child_of", pharmacie.warehouse_id.view_location_id.id)],
                order="in_date", limit=1)
            if quant:
                self.location_id = quant.location_id
                self.quantite = self.quantite or quant.quantity

    @api.model_create_multi
    def create(self, vals_list):
        for valeurs in vals_list:
            refuser_champs_serveur(self, valeurs, ("cout_unitaire",))
        lignes = super().create(vals_list)
        lignes.destruction_id._verifier_brouillon()
        return lignes

    def write(self, vals):
        refuser_champs_serveur(self, vals, ("cout_unitaire",))
        self.destruction_id._verifier_brouillon()
        resultat = super().write(vals)
        self.destruction_id._verifier_brouillon()  # ligne déplacée vers un procès-verbal validé
        return resultat

    @api.ondelete(at_uninstall=False)
    def _unlink_brouillon(self):
        if self.destruction_id.filtered(lambda d: d.state == "done"):
            raise UserError(self.env._("A validated destruction report cannot be changed."))

    def _verifier_disponible(self):
        quantite = sum(self.env["stock.quant"].sudo().search([
            ("lot_id", "=", self.lot_id.id), ("location_id", "=", self.location_id.id)]).mapped("quantity"))
        if self.product_id.uom_id.compare(self.quantite, quantite) > 0:
            raise UserError(self.env._("%(product)s, lot %(lot)s: only %(qty)s in %(location)s.",
                                       product=self.product_id.display_name, lot=self.lot_id.name,
                                       qty=quantite, location=self.location_id.display_name))
        entrepot = self.destruction_id.pharmacie_id.sudo().warehouse_id
        if self.location_id.warehouse_id != entrepot:
            raise UserError(self.env._("%s is not a location of this pharmacy.", self.location_id.display_name))


class StockScrap(models.Model):
    _inherit = "stock.scrap"

    chantrea_destruction_id = fields.Many2one("chantrea.destruction", string="Destruction report", readonly=True,
                                              index="btree_not_null", copy=False)
