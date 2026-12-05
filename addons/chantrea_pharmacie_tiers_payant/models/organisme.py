"""Organismes de tiers payant (lot 17, D83) : assureur, employeur, ONG ou organisme public qui paie une part des
médicaments à la place du patient. Communs aux pharmacies du client ; créés par un manager des pharmacies."""
from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError

TYPES = [("assureur", "Insurer"), ("employeur", "Employer"), ("ong", "NGO"), ("public", "Public body"),
         ("autre", "Other")]
MANAGERS = "chantrea_pharmacie.groupe_manager"


class ChantreaTiersPayant(models.Model):
    _name = "chantrea.tiers.payant"
    _description = "Third-party payer"
    _inherit = ["mail.thread", "pos.load.mixin"]
    _order = "name"

    name = fields.Char(string="Name", required=True, tracking=True)
    active = fields.Boolean(default=True, tracking=True)
    type = fields.Selection(TYPES, string="Type", required=True, default="assureur", tracking=True)
    partner_id = fields.Many2one(
        "res.partner", string="Invoiced partner", required=True, tracking=True, ondelete="restrict",
        help="The company that pays: its customer account receives the third-party part of each sale.")
    taux = fields.Float(string="Coverage (%)", digits=(5, 2), default=80.0, required=True, tracking=True,
                        help="Share of the covered lines paid by the third party.")
    plafond_vente = fields.Float(string="Limit per sale", digits=(12, 2), tracking=True,
                                 help="Most the third party pays for one sale. 0: no limit.")
    plafond_annuel = fields.Float(string="Yearly limit per member", digits=(12, 2), tracking=True,
                                  help="Most the third party pays for one card in a calendar year. 0: no limit. A card "
                                       "can have its own limit.")
    ordonnance_requise = fields.Boolean(
        string="Prescription required", tracking=True,
        help="Only the lines dispensed on a prescription are covered (not the exceptions without prescription).")
    medicaments_seulement = fields.Boolean(string="Medicines only", default=True, tracking=True,
                                           help="Products that are not medicines are never covered.")
    classe_exclue_ids = fields.Many2many(
        "chantrea.pharmacie.classe", string="Excluded classes",
        help="Medicines of these therapeutic classes (or their sub-classes) are not covered.")
    delai_paiement = fields.Integer(string="Payment term (days)", default=30, tracking=True,
                                    help="Due date of the monthly statement, after its date.")
    email = fields.Char(string="Statements sent to", help="E-mail address for the monthly statements. Empty: the "
                                                         "e-mail of the invoiced partner.")
    note = fields.Text(string="Notes", help="Contract reference, contact, what the cards look like.")
    adhesion_ids = fields.One2many("chantrea.adhesion", "tiers_id", string="Cards")
    nb_adhesions = fields.Integer(string="Number of cards", compute="_compute_nb_adhesions")

    _taux_valide = models.Constraint("CHECK(taux > 0 AND taux <= 100)", "The coverage is between 0 and 100 %.")

    @api.constrains("plafond_vente", "plafond_annuel", "delai_paiement")
    def _check_valeurs(self):
        for tiers in self:
            if tiers.plafond_vente < 0 or tiers.plafond_annuel < 0 or tiers.delai_paiement < 0:
                raise ValidationError(self.env._("Limits and payment term cannot be negative."))

    def _compute_nb_adhesions(self):
        nombres = dict(self.env["chantrea.adhesion"]._read_group(
            [("tiers_id", "in", self.ids)], ["tiers_id"], ["__count"]))
        for tiers in self:
            tiers.nb_adhesions = nombres.get(tiers, 0)

    # Règles de prise en charge : un manager des pharmacies (un pharmacien les lit, la caisse aussi).
    def _verifier_manager(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can set up a third-party payer."))

    @api.model_create_multi
    def create(self, vals_list):
        self._verifier_manager()
        return super().create(vals_list)

    def write(self, vals):
        self._verifier_manager()
        if set(vals) - {"note"}:
            self._verifier_toutes_pharmacies()
        return super().write(vals)

    def _verifier_toutes_pharmacies(self):
        """Un organisme sert toutes les pharmacies (D83) : ses règles, son adresse et son compte client ne sont
        changés que par un manager de toutes les pharmacies (audit du lot 20, T10)."""
        if self.env.su:
            return
        manquantes = self.env["chantrea.pharmacie"].sudo().search([]).company_id - self.env.user.company_ids
        if manquantes:
            raise AccessError(self.env._("%(payer)s is shared by all the pharmacies: only a manager of all of them "
                                         "can change it (missing: %(companies)s).",
                                         payer=", ".join(self.mapped("name")),
                                         companies=", ".join(manquantes.mapped("name"))))

    def _ligne_couverte(self, produit, ordonnance):
        """La ligne de ce produit est-elle couverte ? « ordonnance » : délivrée sur ordonnance."""
        self.ensure_one()
        modele = produit.product_tmpl_id
        if self.medicaments_seulement and not modele.chantrea_medicament:
            return False
        if self.ordonnance_requise and not ordonnance:
            return False
        classe = modele.chantrea_classe_id
        if classe and self.classe_exclue_ids:
            exclus = {str(c.id) for c in self.classe_exclue_ids}
            if exclus & set((classe.parent_path or "").strip("/").split("/")):
                return False
        return True

    def action_voir_adhesions(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.adhesion", "name": self.env._("Cards"),
                "view_mode": "list,form", "domain": [("tiers_id", "=", self.id)],
                "context": {"default_tiers_id": self.id}}

    # Caisse : règles chargées pour le calcul hors ligne (D85).
    @api.model
    def _load_pos_data_domain(self, data, config):
        return [("active", "=", True)]

    @api.model
    def _load_pos_data_fields(self, config):
        return ["id", "name", "taux", "plafond_vente", "ordonnance_requise", "medicaments_seulement",
                "classe_exclue_ids"]
