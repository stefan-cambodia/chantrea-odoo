from odoo import api, models
from odoo.exceptions import UserError


class ResCompany(models.Model):
    _inherit = "res.company"

    def write(self, vals):
        if "attendance_kiosk_use_pin" in vals and not vals["attendance_kiosk_use_pin"] and \
                self.env["chantrea.pharmacie"].sudo().search_count([("company_id", "in", self.ids)]):
            raise UserError(self.env._("The attendance kiosk of a pharmacy always asks for the employee's validation code."))
        return super().write(vals)


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    @api.model_create_multi
    def create(self, vals_list):
        pharmacies = super().create(vals_list)
        pharmacies._chantrea_borne_avec_pin()
        return pharmacies

    @api.model
    def _chantrea_borne_avec_pin(self):
        """La borne de pointage de chaque pharmacie demande le PIN (D103) ; appelé aussi à l'installation."""
        pharmacies = self or self.search([])
        pharmacies.company_id.sudo().write({"attendance_kiosk_use_pin": True})
