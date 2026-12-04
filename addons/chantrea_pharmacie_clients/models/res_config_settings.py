from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_credit_retard_max = fields.Integer(related="company_id.root_id.chantrea_credit_retard_max",
                                                readonly=False)
    chantrea_credit_facturation = fields.Selection(related="company_id.root_id.chantrea_credit_facturation",
                                                   readonly=False)
