from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglages de la société mère, recopiés sur les branches (pharmacies).
    chantrea_achat_ecart_prix = fields.Float(
        string="Cheaper supplier: minimum difference (%)", default=5.0, digits=(5, 1),
        help="A purchase order line is flagged when another supplier sold this medicine cheaper in the last "
             "12 months, or offers it cheaper in its price list, by at least this percentage. 0: any difference.")
    chantrea_achat_marge_min = fields.Float(
        string="Minimum margin on purchases (%)", default=0.0, digits=(5, 1),
        help="A purchase order line is flagged when the margin on the public sale price (per unit, excluding "
             "taxes) is below this percentage; a manager accepts these prices when confirming the order. "
             "0: flagged only when the purchase price reaches the sale price.")
    chantrea_avoir_relance_jours = fields.Integer(
        string="Remind of a supplier credit after (days)", default=30,
        help="A credit still expected this many days after the goods went back to the supplier is reminded "
             "to the buyer of the original order (or the responsible pharmacist). 0: no reminder.")

    _check_chantrea_achats = models.Constraint(
        "CHECK(chantrea_achat_ecart_prix >= 0 AND chantrea_avoir_relance_jours >= 0)",
        "Purchase settings cannot be negative.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_achat_ecart_prix", "chantrea_achat_marge_min", "chantrea_avoir_relance_jours",
        ]
