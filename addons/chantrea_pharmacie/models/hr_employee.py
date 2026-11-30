from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    chantrea_pharmacien = fields.Boolean(
        string="Pharmacist",
        help="Can approve prescriptions and dispensing exceptions at the till with their PIN.")
    chantrea_numero_ordre = fields.Char(
        string="Pharmacist registration No.",
        help="Registration number of the pharmacist with the professional body (optional).")


class HrEmployeePublic(models.Model):
    """Fiche publique des employés : sans ces champs, un utilisateur sans droits RH (un caissier)
    ne peut plus lire aucun employé (Odoo refuse les champs absents de la fiche publique)."""
    _inherit = "hr.employee.public"

    chantrea_pharmacien = fields.Boolean(related="employee_id.chantrea_pharmacien")
    chantrea_numero_ordre = fields.Char(related="employee_id.chantrea_numero_ordre")
