from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_prix_coefficient = fields.Float(related="company_id.root_id.chantrea_prix_coefficient", readonly=False)
    chantrea_prix_arrondi = fields.Float(related="company_id.root_id.chantrea_prix_arrondi", readonly=False)
    chantrea_prix_seuil = fields.Float(related="company_id.root_id.chantrea_prix_seuil", readonly=False)
