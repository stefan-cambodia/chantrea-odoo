from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_police_ticket = fields.Selection(
        related="company_id.root_id.chantrea_police_ticket", readonly=False)
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        related="company_id.root_id.chantrea_pin_pharmacien_connecte", readonly=False)
