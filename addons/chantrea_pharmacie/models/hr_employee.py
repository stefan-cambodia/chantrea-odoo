from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    chantrea_pharmacien = fields.Boolean(
        string="Pharmacist",
        help="Can approve prescriptions and dispensing exceptions at the till with their PIN.")
    chantrea_numero_ordre = fields.Char(
        string="Pharmacist registration No.",
        help="Registration number of the pharmacist with the professional body (optional).")
