from odoo import api, fields, models


class HrAttendance(models.Model):
    _inherit = "hr.attendance"

    chantrea_pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", compute="_compute_chantrea_pharmacie",
                                            store=True, index="btree_not_null")
    chantrea_pharmacien = fields.Boolean(related="employee_id.chantrea_pharmacien", store=True, string="Pharmacist")

    @api.depends("employee_id.company_id")
    def _compute_chantrea_pharmacie(self):
        pharmacies = {p.company_id: p for p in self.env["chantrea.pharmacie"].sudo().search(
            [("company_id", "in", self.employee_id.company_id.ids)])}
        for pointage in self:
            pointage.chantrea_pharmacie_id = pharmacies.get(pointage.employee_id.company_id, False)
