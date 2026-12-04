from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglage commun aux pharmacies : lu sur la société mère (root_id), comme ceux des registres.
    chantrea_credit_retard_max = fields.Integer(
        string="Overdue invoices: approval after (days)", default=60,
        help="A credit sale to a customer with an invoice overdue by more than this needs a pharmacist's approval "
             "(0: no check).")
    chantrea_credit_facturation = fields.Selection(
        [("vente", "Each credit sale"), ("mensuelle", "Monthly, one invoice per customer")],
        string="Invoicing of credit sales", default="mensuelle", required=True,
        help="Each credit sale: invoiced at once. Monthly: on the 1st, one invoice per customer and till for the "
             "credit sales of the past month.")
    chantrea_relance_1 = fields.Integer(string="First reminder (days overdue)", default=15)
    chantrea_relance_2 = fields.Integer(string="Second reminder (days overdue)", default=30)
    chantrea_relance_3 = fields.Integer(string="Last reminder (days overdue)", default=60)
