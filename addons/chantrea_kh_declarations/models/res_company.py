from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_acompte_taux = fields.Float(
        string="Prepayment of tax on income (%)", digits=(5, 2), default=1.0,
        help="Share of the monthly turnover proposed as prepayment of tax on income on the T7001 return. "
             "To confirm with the company's accountant.")


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    # Réglage de la société mère, qui déclare pour ses branches (D89, D90).
    chantrea_acompte_taux = fields.Float(related="company_id.root_id.chantrea_acompte_taux", readonly=False,
                                         string="Prepayment of tax on income (%)")
