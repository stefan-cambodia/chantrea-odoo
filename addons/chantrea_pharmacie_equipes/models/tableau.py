"""Tableau de bord (lot 14) : pharmacie ouverte sans pharmacien (D106)."""
from datetime import timedelta

from odoo import fields, models


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _points_attention(self, pharmacies, instantanes, courant):
        points = super()._points_attention(pharmacies, instantanes, courant)
        _ = self.env._
        plusieurs = len(pharmacies) > 1
        Periode = self.env["chantrea.equipe.periode"].sudo()
        depuis = fields.Datetime.now() - timedelta(days=7)
        for pharmacie in pharmacies:
            en_cours = Periode.search([("pharmacie_id", "=", pharmacie.id), ("fin", "=", False)], limit=1)
            if en_cours:
                points.insert(0, {"niveau": "danger", "pharmacie": pharmacie.name if plusieurs else False,
                                  "texte": _("Open without a pharmacist checked in")})
            semaine = Periode.search_count([("pharmacie_id", "=", pharmacie.id), ("debut", ">=", depuis),
                                            ("fin", "!=", False)])
            if semaine:
                points.append({"niveau": "warning", "pharmacie": pharmacie.name if plusieurs else False,
                               "texte": _("%s period(s) without a pharmacist in the last 7 days", semaine)})
        return points
