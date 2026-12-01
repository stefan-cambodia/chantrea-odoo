from contextvars import ContextVar
from uuid import uuid4

from odoo import api, fields, models
from odoo.exceptions import AccessError

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
# Vrai pendant l'enregistrement d'une vente reçue de la caisse (pos.order._process_order). Variable
# du serveur et non clé du contexte : le contexte d'un appel RPC est fourni par le client.
SYNCHRONISATION_CAISSE = ContextVar("chantrea_synchronisation_caisse", default=False)

TYPES_DELIVRANCE = [
    ("ordonnance", "Prescription"),
    ("derogation", "Dispensing exception"),
]


class ChantreaDelivrance(models.Model):
    """Délivrance d'un médicament sur ordonnance ou par dérogation, validée par un pharmacien.

    Créée par la caisse, hors ligne au besoin (identifiée par son uuid comme les lignes de commande),
    enregistrée avec la commande à la synchronisation. Une délivrance couvre une ou plusieurs lignes.
    Aucune contrainte bloquante : une vente payée hors ligne ne doit jamais être refusée à la
    synchronisation ; les écarts sont signalés sur la commande (D10).
    """
    _name = "chantrea.delivrance"
    _description = "Prescription dispensing"
    _inherit = ["pos.load.mixin"]
    _order = "date_validation desc, id desc"
    _rec_name = "numero_ordonnance"

    uuid = fields.Char(readonly=True, default=lambda self: str(uuid4()), copy=False, index=True)
    order_id = fields.Many2one("pos.order", string="Order", ondelete="cascade", index="btree_not_null")
    line_ids = fields.One2many("pos.order.line", "chantrea_delivrance_id", string="Order lines")
    company_id = fields.Many2one(related="order_id.company_id", store=True, index=True)
    partner_id = fields.Many2one(related="order_id.partner_id", store=True, index="btree_not_null",
                                 string="Customer")
    pharmacie_id = fields.Many2one(related="order_id.config_id.chantrea_pharmacie_id", store=True, index=True,
                                   string="Pharmacy")
    type = fields.Selection(TYPES_DELIVRANCE, string="Type", required=True, default="ordonnance")
    patient_nom = fields.Char(string="Patient")
    patient_age = fields.Integer(string="Age")
    patient_telephone = fields.Char(string="Patient phone")
    prescripteur_nom = fields.Char(string="Prescriber")
    prescripteur_etablissement = fields.Char(string="Hospital / clinic")
    date_ordonnance = fields.Date(string="Prescription date")
    numero_ordonnance = fields.Char(string="Prescription No.")
    photo = fields.Image(string="Photo of the prescription", max_width=1600, max_height=1600)
    motif_derogation = fields.Text(string="Reason for the exception")
    employe_validateur_id = fields.Many2one("hr.employee", string="Approved by", ondelete="restrict")
    date_validation = fields.Datetime(string="Approved on")
    produits = fields.Char(string="Medicines", compute="_compute_produits")

    _unique_uuid = models.Constraint("unique (uuid)", "A dispensing with this uuid already exists.")

    def _chantrea_verifier_ecriture(self):
        """Une délivrance est la trace d'une validation par un pharmacien : elle entre par la caisse
        (synchronisation d'une vente) ; hors de ce chemin, seul un pharmacien la crée ou la corrige.
        Un caissier ne peut donc ni fabriquer ni modifier une délivrance par un appel direct."""
        if self.env.su or SYNCHRONISATION_CAISSE.get() or self.env.user.has_group(PHARMACIENS):
            return
        raise AccessError(self.env._(
            "Prescriptions and exceptions are recorded by the till; only a pharmacist can correct them."))

    @api.model_create_multi
    def create(self, vals_list):
        self._chantrea_verifier_ecriture()
        return super().create(vals_list)

    def write(self, vals):
        self._chantrea_verifier_ecriture()
        return super().write(vals)

    @api.depends("line_ids.product_id")
    def _compute_produits(self):
        for delivrance in self:
            delivrance.produits = ", ".join(delivrance.line_ids.product_id.mapped("display_name"))

    @api.depends("type", "numero_ordonnance", "patient_nom")
    def _compute_display_name(self):
        for delivrance in self:
            if delivrance.type == "derogation":
                delivrance.display_name = self.env._("Exception – %s", delivrance.patient_nom or "?")
            else:
                delivrance.display_name = self.env._("Prescription %s", delivrance.numero_ordonnance or "?")

    @api.model
    def _load_pos_data_domain(self, data, config):
        return [("order_id", "in", [order["id"] for order in data["pos.order"]])]

    @api.model
    def _load_pos_data_fields(self, config):
        return ["uuid", "order_id", "type", "patient_nom", "patient_age", "patient_telephone",
                "prescripteur_nom", "prescripteur_etablissement", "date_ordonnance", "numero_ordonnance",
                "motif_derogation", "employe_validateur_id", "date_validation", "photo", "write_date"]
