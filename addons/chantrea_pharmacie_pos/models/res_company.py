from odoo import fields, models

MODES_ORDONNANCE = [
    ("obligatoire", "Required"),
    ("facultative", "Optional"),
    ("aucune", "Not asked"),
]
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
    chantrea_ordonnance_mode = fields.Selection(
        MODES_ORDONNANCE, string="Prescription-only medicines", default="facultative", required=True,
        help="Required: the sale needs a prescription or an exception approved by a pharmacist. "
             "Optional: the till offers to record the prescription, the sale can go on without it. "
             "Not asked: nothing at the till.")
    chantrea_stupefiant_ordonnance = fields.Boolean(
        string="Narcotics: prescription always required", default=True,
        help="Narcotics and psychotropics always need a prescription approved by a pharmacist, "
             "whatever the setting for prescription-only medicines.")
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        string="PIN even for the logged-in pharmacist",
        help="Ask for a pharmacist's PIN to approve a prescription even when the employee logged in "
             "at the till is a pharmacist.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_police_ticket",
            "chantrea_ordonnance_mode",
            "chantrea_stupefiant_ordonnance",
            "chantrea_pin_pharmacien_connecte",
        ]
