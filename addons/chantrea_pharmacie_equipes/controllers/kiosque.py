"""Borne de pointage d'une pharmacie (D103) : PIN toujours exigé, 5 PIN faux bloquent l'employé 15 minutes."""
from odoo import http
from odoo.http import request

from odoo.addons.hr_attendance.controllers.main import HrAttendance


class HrAttendancePharmacie(HrAttendance):

    @http.route()
    def manual_selection(self, token, employee_id, pin_code, latitude=False, longitude=False):
        company = self._get_company(token)
        if company and request.env["chantrea.pharmacie"].sudo().search_count([("company_id", "=", company.id)]):
            employe = request.env["hr.employee"].sudo().browse(employee_id).exists()
            if not employe or employe.company_id != company or employe._chantrea_essai_pin(pin_code) != "ok":
                return {}
            # PIN vérifié ci-dessus, même si la borne avait été réglée sans PIN.
            employe.sudo()._attendance_action_change(self._get_geoip_response(
                "kiosk", latitude=latitude, longitude=longitude,
                device_tracking_enabled=company.attendance_device_tracking))
            return self._get_employee_info_response(employe)
        return super().manual_selection(token, employee_id, pin_code, latitude=latitude, longitude=longitude)
