from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_police_ticket = fields.Selection(
        related="company_id.root_id.chantrea_police_ticket", readonly=False)
    chantrea_ordonnance_mode = fields.Selection(
        related="company_id.root_id.chantrea_ordonnance_mode", readonly=False)
    chantrea_stupefiant_ordonnance = fields.Boolean(
        related="company_id.root_id.chantrea_stupefiant_ordonnance", readonly=False)
    chantrea_validation_serveur = fields.Selection(
        related="company_id.root_id.chantrea_validation_serveur", readonly=False)
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        related="company_id.root_id.chantrea_pin_pharmacien_connecte", readonly=False)
