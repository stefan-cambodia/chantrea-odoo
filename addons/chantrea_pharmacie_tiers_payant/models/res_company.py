"""Réglage du tiers payant (lot 17, D87) : compte des refus passés en perte, sur la société du client."""
from odoo import api, fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_tiers_compte_perte_id = fields.Many2one(
        "account.account", string="Third-party refusals written off to",
        help="Expense account of the third-party sales refused by the payer and written off (not charged to the "
             "patient).")

    @api.model
    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + ["chantrea_tiers_compte_perte_id"]


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_tiers_compte_perte_id = fields.Many2one(
        related="company_id.root_id.chantrea_tiers_compte_perte_id", readonly=False,
        domain="[('account_type', 'in', ('expense', 'expense_other'))]")
