from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_controle_visa = fields.Selection(
        related="company_id.root_id.chantrea_controle_visa", readonly=False)
    chantrea_alerte_licence_jours = fields.Integer(
        related="company_id.root_id.chantrea_alerte_licence_jours", readonly=False)
