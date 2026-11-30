from odoo import fields, models

POLICES_TICKET = [
    ("sans", "Noto Sans Khmer"),
    ("serif", "Noto Serif Khmer"),
]


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglages de la caisse des pharmacies, définis sur la société mère et recopiés sur ses branches.
    chantrea_police_ticket = fields.Selection(
        POLICES_TICKET, string="Khmer font of receipts", default="sans", required=True,
        help="Font embedded in the till for the Khmer text of receipts (D14).")
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        string="PIN even for the logged-in pharmacist",
        help="Ask for a pharmacist's PIN to approve a prescription even when the employee logged in "
             "at the till is a pharmacist.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_police_ticket",
            "chantrea_pin_pharmacien_connecte",
        ]
