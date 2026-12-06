"""Guides en PDF (D110) : servis seulement aux rôles concernés, dans la langue de l'utilisateur.

Les PDF sont dans ``guides/`` (et non ``static/``, servi sans connexion) ; ils sont fabriqués par
``scripts/guides_pharmacie.sh`` à partir des sources de ``docs/pharmacy/guides/``.
"""
import logging

from werkzeug.exceptions import Forbidden, NotFound

from odoo import http
from odoo.http import content_disposition, request
from odoo.tools import file_open

_logger = logging.getLogger(__name__)

# Rôle : groupe qui y donne accès (les groupes des pharmacies s'impliquent : manager ⊃ pharmacien ⊃ assistant).
GUIDES = {
    "caissier": "chantrea_pharmacie.groupe_assistant",
    "pharmacien": "chantrea_pharmacie.groupe_pharmacien",
    "manager": "chantrea_pharmacie.groupe_manager",
    "administrateur": "base.group_system",
}
LANGUES = ("km", "en")


class GuidesPharmacie(http.Controller):

    @staticmethod
    def _roles_permis():
        """Guides de l'utilisateur ; l'administrateur les voit tous."""
        utilisateur = request.env.user
        if utilisateur.has_group("base.group_system"):
            return list(GUIDES)
        return [role for role, groupe in GUIDES.items() if utilisateur.has_group(groupe)]

    @staticmethod
    def _langue(langue=None):
        if langue in LANGUES:
            return langue
        return "km" if (request.env.user.lang or "").startswith("km") else "en"

    @staticmethod
    def _fichier(role, langue, fiche=False):
        return f"{'fiche_' if fiche else ''}{role}_{langue}.pdf"

    @http.route("/chantrea_pharmacie/guides", type="http", auth="user", methods=["GET"])
    def liste(self, **_kw):
        roles = self._roles_permis()
        if not roles:
            raise Forbidden()
        return request.render("chantrea_pharmacie_guides.page_guides", {
            "roles": roles, "langue": self._langue(),
        })

    @http.route(["/chantrea_pharmacie/guide/<string:role>", "/chantrea_pharmacie/guide/<string:role>/fiche"],
                type="http", auth="user", methods=["GET"])
    def guide(self, role, langue=None, **_kw):
        if role not in self._roles_permis():
            raise Forbidden()
        fiche = request.httprequest.path.rstrip("/").endswith("/fiche")
        nom = self._fichier(role, self._langue(langue), fiche)
        try:
            with file_open(f"chantrea_pharmacie_guides/guides/{nom}", "rb") as fichier:
                contenu = fichier.read()
        except FileNotFoundError:
            _logger.warning("Guide %s absent du module.", nom)
            raise NotFound()
        return request.make_response(contenu, headers=[
            ("Content-Type", "application/pdf"),
            ("Content-Disposition", content_disposition(nom, disposition_type="inline")),
            ("Cache-Control", "private, max-age=3600"),
        ])
