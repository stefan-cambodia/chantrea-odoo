from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_resume_hebdo = fields.Boolean(related="company_id.root_id.chantrea_resume_hebdo", readonly=False)
