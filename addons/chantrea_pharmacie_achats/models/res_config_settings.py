from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_achat_ecart_prix = fields.Float(related="company_id.root_id.chantrea_achat_ecart_prix", readonly=False)
    chantrea_achat_marge_min = fields.Float(related="company_id.root_id.chantrea_achat_marge_min", readonly=False)
    chantrea_avoir_relance_jours = fields.Integer(related="company_id.root_id.chantrea_avoir_relance_jours",
                                                  readonly=False)
