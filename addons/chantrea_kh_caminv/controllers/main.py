"""Retour du portail CamInv après l'autorisation de la société (flux « connect », lot 18, D94)."""
import logging

from markupsafe import escape

from odoo import http
from odoo.exceptions import UserError
from odoo.http import request

_logger = logging.getLogger(__name__)


class CamInvRetour(http.Controller):

    @http.route("/chantrea_caminv/retour", type="http", auth="user", methods=["GET"])
    def retour(self, authToken=None, state=None, **_kw):
        try:
            info = request.env.company._chantrea_caminv_retour(authToken, state)
        except UserError as erreur:
            _logger.warning("Connexion CamInv refusée : %s", erreur)
            return request.make_response(
                f"<html><body style='font-family: sans-serif; padding: 2em'><h3>CamInv</h3><p>{escape(str(erreur))}</p>"
                f"<p><a href='/odoo/settings'>Settings</a></p></body></html>",
                headers=[("Content-Type", "text/html; charset=utf-8")], status=400)
        _logger.info("Société connectée à CamInv : %s (%s).", info.get("company_name_en"), info.get("endpoint_id"))
        return request.redirect("/odoo/settings")
