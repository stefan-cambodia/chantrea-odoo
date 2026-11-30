from odoo import fields, models

CONTROLES_VISA = [
    ("aucun", "No check"),
    ("avertissement", "Warning"),
    ("blocage", "Blocking"),
]


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglages des pharmacies : définis sur la société mère et recopiés sur ses branches
    # (une branche = une pharmacie), comme la devise.
    chantrea_controle_visa = fields.Selection(
        CONTROLES_VISA, string="Ministry registration check", default="avertissement", required=True,
        help="What happens when a medicine without a valid Ministry of Health registration (visa) "
             "is sold: nothing, a warning, or the sale is refused.")
    chantrea_alerte_licence_jours = fields.Integer(
        string="Licence renewal alert (days)", default=60,
        help="Number of days before a pharmacy licence expires when the responsible pharmacist "
             "receives a reminder.")

    _check_chantrea_alerte_licence_jours = models.Constraint(
        "CHECK(chantrea_alerte_licence_jours >= 0)",
        "The licence renewal alert cannot be negative.",
    )

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_controle_visa",
            "chantrea_alerte_licence_jours",
        ]
