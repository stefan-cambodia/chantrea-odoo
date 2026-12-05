"""Déclarations d'effets indésirables (pharmacovigilance, lot 10, D57).

Un pharmacien note l'effet signalé par un patient, l'imprime (khmer / anglais) pour le Ministère de la
Santé et note la date et la référence de l'envoi. Données de santé : réservées aux pharmaciens. Un lot
visé par plusieurs déclarations est signalé ; un manager peut en tirer une fiche de rappel.
"""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur, verifier_pharmacie_accessible

_logger = logging.getLogger(__name__)

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
GRAVITES = [("non_serious", "Not serious"), ("hospital", "Hospitalisation or longer stay"),
            ("life", "Life-threatening"), ("disability", "Disability"), ("birth_defect", "Birth defect"),
            ("death", "Death"), ("other_serious", "Other serious medical event")]
EVOLUTIONS = [("recovered", "Recovered"), ("recovering", "Recovering"), ("not_recovered", "Not recovered"),
              ("sequelae", "Recovered with sequelae"), ("death", "Death"), ("unknown", "Unknown")]
SEXES = [("female", "Female"), ("male", "Male")]
ETATS = [("draft", "To send"), ("sent", "Sent"), ("cancel", "Cancelled")]


class ChantreaEffetIndesirable(models.Model):
    _name = "chantrea.effet.indesirable"
    _description = "Adverse drug reaction report"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date_effet desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default=lambda self: self.env._("New"))
    state = fields.Selection(ETATS, string="Status", default="draft", required=True, readonly=True, tracking=True,
                             copy=False)
    pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", required=True,
        default=lambda self: self.env["chantrea.pharmacie"].search(
            [("company_id", "in", self.env.companies.ids)], limit=1))
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    declarant_id = fields.Many2one("res.users", string="Reported by", required=True,
                                   default=lambda self: self.env.user)
    date_declaration = fields.Date(string="Report date", required=True, default=fields.Date.context_today)
    # Patient : le strict nécessaire au formulaire, sans téléphone ni adresse.
    partner_id = fields.Many2one("res.partner", string="Patient record",
                                 help="Customer record of the patient, if they have one.")
    patient_nom = fields.Char(string="Patient", required=True,
                              help="Name or initials, as the patient agrees.")
    patient_age = fields.Integer(string="Age")
    patient_sexe = fields.Selection(SEXES, string="Sex")
    patient_poids = fields.Float(string="Weight (kg)", digits=(5, 1))
    product_id = fields.Many2one(
        "product.product", string="Suspected medicine", required=True, tracking=True,
        domain="[('product_tmpl_id.chantrea_medicament', '=', True)]")
    lot_id = fields.Many2one("stock.lot", string="Lot", tracking=True, domain="[('product_id', '=', product_id)]")
    posologie = fields.Char(string="Dose and frequency")
    date_debut_traitement = fields.Date(string="Treatment started on")
    date_effet = fields.Date(string="Reaction began on", required=True, default=fields.Date.context_today)
    description = fields.Text(string="Description of the reaction", required=True)
    gravite = fields.Selection(GRAVITES, string="Seriousness", required=True, default="non_serious", tracking=True)
    grave = fields.Boolean(string="Serious", compute="_compute_grave", store=True)
    evolution = fields.Selection(EVOLUTIONS, string="Outcome", required=True, default="unknown", tracking=True)
    mesures = fields.Text(string="Actions taken", help="Medicine stopped, dose reduced, sent to a doctor…")
    autres_medicaments = fields.Text(string="Other medicines taken")
    date_envoi = fields.Date(string="Sent on", tracking=True)
    reference_autorite = fields.Char(string="Ministry reference", tracking=True,
                                     help="Reference given by the Ministry of Health when it received the report.")
    nb_autres_sur_lot = fields.Integer(string="Other reports on this lot", compute="_compute_nb_autres_sur_lot")
    rappel_id = fields.Many2one("chantrea.rappel", string="Recall", readonly=True, copy=False)

    @api.depends("gravite")
    def _compute_grave(self):
        for effet in self:
            effet.grave = effet.gravite != "non_serious"

    @api.depends("lot_id")
    def _compute_nb_autres_sur_lot(self):
        for effet in self:
            effet.nb_autres_sur_lot = self.sudo().search_count([
                ("lot_id", "=", effet.lot_id.id), ("state", "!=", "cancel"), ("id", "!=", effet._origin.id or 0)
            ]) if effet.lot_id else 0

    @api.onchange("partner_id")
    def _onchange_partner_id(self):
        if self.partner_id and not self.patient_nom:
            self.patient_nom = self.partner_id.name

    @api.model_create_multi
    def create(self, vals_list):
        if not (self.env.su or self.env.user.has_group(PHARMACIENS)):
            raise AccessError(self.env._("Only a pharmacist can report an adverse reaction."))
        if not self.env.su:
            # Le déclarant est celui qui déclare ; numéro et état viennent de l'application (audit du lot 16).
            for vals in vals_list:
                refuser_champs_serveur(self, vals, ("state", "name"))
                verifier_pharmacie_accessible(self, vals)
                vals["declarant_id"] = self.env.uid
        effets = super().create(vals_list)
        for effet in effets:
            numero = self.env["ir.sequence"].sudo().next_by_code("chantrea.effet.indesirable") or "0"
            effet.sudo().name = f"ADR/{effet.pharmacie_id.sudo().code}/{effet.date_declaration.year}/{numero}"
            _logger.info("Pharmacie %s : effet indésirable %s déclaré par %s (%s, grave : %s).",
                         effet.pharmacie_id.name, effet.name, self.env.user.login, effet.product_id.display_name,
                         effet.grave)
        return effets

    def write(self, vals):
        """Une déclaration envoyée au Ministère ne change plus (audit du lot 16)."""
        refuser_champs_serveur(self, vals, ("state", "name", "declarant_id"))
        verifier_pharmacie_accessible(self, vals)
        if not self.env.su and self.filtered(lambda e: e.state == "sent"):
            raise UserError(self.env._("A report sent to the Ministry cannot be changed."))
        return super().write(vals)

    def action_imprimer(self):
        return self.env.ref("chantrea_pharmacie_registres.action_rapport_effet_indesirable").report_action(self)

    def action_envoye(self):
        """Envoyé au Ministère : la date est obligatoire, la référence quand elle est donnée."""
        for effet in self:
            if effet.state != "draft":
                raise UserError(self.env._("This report has already been sent or cancelled."))
            if not effet.date_envoi:
                raise UserError(self.env._("Enter the date the report was sent to the Ministry."))
        self.check_access("write")
        self.sudo().state = "sent"
        return True

    def action_annuler(self):
        if self.filtered(lambda e: e.state == "sent"):
            raise UserError(self.env._("A report sent to the Ministry cannot be cancelled."))
        self.check_access("write")
        self.sudo().state = "cancel"
        return True

    def action_preparer_rappel(self):
        """Fiche de rappel en brouillon pour ce médicament et ce lot (décision interne), à compléter."""
        self.ensure_one()
        if not self.lot_id:
            raise UserError(self.env._("Enter the lot of the suspected medicine first."))
        if not self.rappel_id:
            self.check_access("write")
            self.sudo().rappel_id = self.env["chantrea.rappel"].create({
                "product_id": self.product_id.id, "lot_ids": [(6, 0, self.lot_id.ids)], "source": "internal",
                "reference": self.name,
                "motif": self.env._("Adverse reaction reported (%(report)s, %(seriousness)s).", report=self.name,
                                    seriousness=dict(self._fields["gravite"]._description_selection(self.env))[
                                        self.gravite])})
        return {"type": "ir.actions.act_window", "res_model": "chantrea.rappel", "res_id": self.rappel_id.id,
                "view_mode": "form"}

    @api.ondelete(at_uninstall=False)
    def _unlink_non_envoye(self):
        if self.filtered(lambda e: e.state == "sent"):
            raise UserError(self.env._("A report sent to the Ministry cannot be deleted."))


class StockLot(models.Model):
    _inherit = "stock.lot"

    chantrea_nb_effets_indesirables = fields.Integer(
        string="Adverse reactions", compute="_compute_chantrea_nb_effets_indesirables",
        help="Adverse reaction reports that name this lot.")

    def _compute_chantrea_nb_effets_indesirables(self):
        """Nombre seulement (lu sans droits) : le contenu reste réservé aux pharmaciens."""
        groupes = dict(self.env["chantrea.effet.indesirable"].sudo()._read_group(
            [("lot_id", "in", self.ids), ("state", "!=", "cancel")], ["lot_id"], ["__count"]))
        for lot in self:
            lot.chantrea_nb_effets_indesirables = groupes.get(lot, 0)

    def action_chantrea_voir_effets_indesirables(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.effet.indesirable",
                "name": self.env._("Adverse reactions: %s", self.name), "view_mode": "list,form",
                "domain": [("lot_id", "=", self.id)]}
