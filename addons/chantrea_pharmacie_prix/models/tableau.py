from odoo import models

from .referentiels import MANAGERS


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _points_attention(self, pharmacies, instantanes, courant):
        """Prix changés à valider (lot 27, D130) : communs à toutes les pharmacies, montrés aux managers."""
        points = super()._points_attention(pharmacies, instantanes, courant)
        if self.env.user.has_group(MANAGERS):
            nombre = self.env["chantrea.prix.changement"].sudo().search_count([("state", "=", "proposee")])
            if nombre:
                points.append({"niveau": "warning", "pharmacie": False,
                               "texte": self.env._("%s sale price change(s) to validate", nombre)})
        return points
