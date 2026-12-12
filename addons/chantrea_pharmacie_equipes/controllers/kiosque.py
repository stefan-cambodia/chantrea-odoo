"""Borne de pointage d'une pharmacie (D103) : code de validation de l'employé toujours exigé, 5 codes faux bloquent
l'employé 15 minutes.

Audit du lot 31 : le PIN des employés est envoyé à chaque caisse (empreinte SHA-1 de `pos_hr`, retrouvée en moins
d'une seconde) ; la borne d'une pharmacie demande donc le code de validation, haché sur le serveur. Le badge (sans
code) et le bouton de pointage d'Odoo (de n'importe où) ne pointent pas dans une pharmacie : un pharmacien « présent »
débloque les médicaments à la caisse (D104)."""
from odoo import http
from odoo.exceptions import AccessError
from odoo.http import request

from odoo.addons.hr_attendance.controllers.main import HrAttendance


def societe_de_pharmacie(societe):
    return bool(societe) and bool(request.env["chantrea.pharmacie"].sudo().search_count(
        [("company_id", "=", societe.id)]))


class HrAttendancePharmacie(HrAttendance):

    @http.route()
    def manual_selection(self, token, employee_id, pin_code, latitude=False, longitude=False):
        company = self._get_company(token)
        if societe_de_pharmacie(company):
            employe = request.env["hr.employee"].sudo().browse(employee_id).exists()
            if not employe or employe.company_id != company or employe._chantrea_essai_pin(pin_code) != "ok":
                return {}
            # Code vérifié ci-dessus, même si la borne avait été réglée sans PIN.
            employe.sudo()._attendance_action_change(self._get_geoip_response(
                "kiosk", latitude=latitude, longitude=longitude,
                device_tracking_enabled=company.attendance_device_tracking))
            return self._get_employee_info_response(employe)
        return super().manual_selection(token, employee_id, pin_code, latitude=latitude, longitude=longitude)

    @http.route()
    def scan_barcode_with_geolocation(self, token, barcode, latitude=False, longitude=False):
        if societe_de_pharmacie(self._get_company(token)):
            return {}  # pas de pointage au badge seul dans une pharmacie
        return super().scan_barcode_with_geolocation(token, barcode, latitude=latitude, longitude=longitude)

    @http.route()
    def systray_attendance(self, latitude=False, longitude=False):
        employe = request.env.user.with_company(self._get_active_company(request)).employee_id
        if societe_de_pharmacie(employe.company_id):
            raise AccessError(request.env._("In a pharmacy, check in at the attendance kiosk or at the till."))
        return super().systray_attendance(latitude=latitude, longitude=longitude)
