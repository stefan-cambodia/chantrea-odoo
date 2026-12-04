from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglage de la société mère (comme les autres réglages des pharmacies).
    chantrea_resume_hebdo = fields.Boolean(
        string="Weekly summary by email", default=True,
        help="Every Monday at 7:00, the pharmacy managers receive the summary of the past week for all their "
             "pharmacies, and each responsible pharmacist the one of their pharmacy.")
