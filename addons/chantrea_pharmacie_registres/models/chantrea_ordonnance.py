from odoo import api, fields, models


class ChantreaOrdonnance(models.Model):
    """Ordonnance présentée à la pharmacie (au Cambodge, souvent absente : D16, D33).

    Créée ou retrouvée à la réception d'une vente de caisse qui l'enregistre (même pharmacie,
    même n°, même prescripteur, même date), ou saisie au back-office. Réservée aux pharmaciens.
    """
    _name = "chantrea.ordonnance"
    _description = "Prescription"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date desc, id desc"
    _rec_name = "numero"

    numero = fields.Char(string="Prescription No.", tracking=True)
    date = fields.Date(string="Prescription date", tracking=True)
    patient_nom = fields.Char(string="Patient", tracking=True)
    patient_age = fields.Integer(string="Age")
    patient_telephone = fields.Char(string="Patient phone")
    prescripteur_nom = fields.Char(string="Prescriber", tracking=True)
    prescripteur_etablissement = fields.Char(string="Hospital / clinic")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True,
                                   ondelete="restrict")
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    delivrance_ids = fields.One2many("chantrea.delivrance", "ordonnance_id", string="Dispensings")
    commande_ids = fields.Many2many("pos.order", compute="_compute_ventes", string="Sales")
    ligne_ids = fields.Many2many("pos.order.line", compute="_compute_ventes", string="Medicines dispensed")
    nb_ventes = fields.Integer(compute="_compute_ventes", string="Sale count")
    pharmacien_id = fields.Many2one("hr.employee", string="Pharmacist", compute="_compute_pharmacien",
                                    store=True, readonly=False)
    photo = fields.Image(string="Photo of the prescription", max_width=1600, max_height=1600)
    note = fields.Text(string="Notes")

    @api.depends("delivrance_ids.order_id", "delivrance_ids.line_ids")
    def _compute_ventes(self):
        for ordonnance in self:
            ordonnance.commande_ids = ordonnance.delivrance_ids.order_id
            ordonnance.ligne_ids = ordonnance.delivrance_ids.line_ids
            ordonnance.nb_ventes = len(ordonnance.commande_ids)

    @api.depends("delivrance_ids.employe_validateur_id")
    def _compute_pharmacien(self):
        for ordonnance in self:
            premiere = ordonnance.delivrance_ids.sorted(lambda d: d.id)[:1]
            ordonnance.pharmacien_id = (premiere.employe_validateur_id
                                        or ordonnance.pharmacien_id)

    @api.depends("numero", "patient_nom")
    def _compute_display_name(self):
        for ordonnance in self:
            ordonnance.display_name = " – ".join(filter(None, [ordonnance.numero or self.env._("No number"),
                                                               ordonnance.patient_nom]))

    def action_voir_ventes(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Sales"),
            "res_model": "pos.order",
            "view_mode": "list,form",
            "domain": [("id", "in", self.commande_ids.ids)],
        }
