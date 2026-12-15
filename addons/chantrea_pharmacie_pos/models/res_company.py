from odoo import fields, models

MODES_ORDONNANCE = [
    ("obligatoire", "Required"),
    ("facultative", "Optional"),
    ("aucune", "Not asked"),
]
MODES_VALIDATION = [
    ("en_ligne", "Verified by the server when the till is online"),
    ("toujours", "Always verified by the server (no approval offline)"),
    ("non", "Till PIN only (not recommended)"),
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
    chantrea_ordonnance_reprise_max = fields.Integer(
        string="Medicines on one prescription without a new approval", default=3,
        help="In a sale, a further medicine added to a prescription already entered needs the pharmacist's "
             "approval again beyond this number; a narcotic always does (D159). 0: no limit for other medicines.")
    chantrea_validation_serveur = fields.Selection(
        MODES_VALIDATION, string="Pharmacist approval", default="en_ligne", required=True,
        help="Prescriptions and exceptions are approved with the pharmacist's validation code, checked by "
             "the server and never sent to the till (D43). Offline, the till PIN is checked on the spot and "
             "the dispensing is flagged to the responsible pharmacist. « Always »: no approval offline. "
             "« Till PIN only »: former behaviour; the till PIN can be recovered from the till's data.")
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        string="PIN even for the logged-in pharmacist",
        help="Ask for a pharmacist's PIN to approve a prescription even when the employee logged in "
             "at the till is a pharmacist.")

    # Remises et retours (D61).
    chantrea_remise_max = fields.Float(
        string="Discount without approval up to (%)", default=10.0, digits=(5, 2),
        help="A larger discount on a line needs the approval of a pharmacist at the till. 0: no control.")
    chantrea_retour_accord = fields.Boolean(
        string="Refunds approved by a pharmacist", default=True,
        help="Every refund at the till needs the approval of a pharmacist.")
    chantrea_retours_alerte = fields.Float(
        string="Refunds alert above (% of sales)", default=5.0, digits=(5, 2),
        help="Each week, an employee whose refunds are above this share of their sales is reported to the "
             "pharmacies managers. 0: no alert.")
    # Ventes à vérifier (lot 25, D122).
    chantrea_verification_delai = fields.Integer(
        string="Sales to check: late after (days)", default=3,
        help="A sale to check that nobody has checked after this many days is late: it is reported to the "
             "pharmacies managers in the daily summary. 0: never late.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_police_ticket",
            "chantrea_ordonnance_mode",
            "chantrea_stupefiant_ordonnance",
            "chantrea_ordonnance_reprise_max",
            "chantrea_pin_pharmacien_connecte",
            "chantrea_validation_serveur",
            "chantrea_remise_max",
            "chantrea_retour_accord",
            "chantrea_retours_alerte",
            "chantrea_verification_delai",
        ]
