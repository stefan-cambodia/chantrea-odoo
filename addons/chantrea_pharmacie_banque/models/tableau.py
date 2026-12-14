"""Point d'attention du tableau de bord (et du résumé quotidien) : paiements KHQR absents du relevé bancaire et
encaissements du relevé sans paiement de caisse, pas encore expliqués (lot 30, D138)."""
from odoo import models


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _points_attention(self, pharmacies, instantanes, courant):
        points = super()._points_attention(pharmacies, instantanes, courant)
        manquants = dict(self.env["chantrea.releve.manquant"].sudo()._read_group(
            [("releve_id.pharmacie_id", "in", pharmacies.ids), ("retrouve", "=", False),
             ("explication", "=", False)], ["releve_id.pharmacie_id"], ["__count"]))
        seules = dict(self.env["chantrea.releve.ligne"].sudo()._read_group(
            [("releve_id.pharmacie_id", "in", pharmacies.ids), ("paiement_id", "=", False),
             ("explication", "=", False), ("releve_id.state", "=", "rapproche")],
            ["releve_id.pharmacie_id"], ["__count"]))
        plusieurs = len(pharmacies) > 1
        for pharmacie in pharmacies:
            if manquants.get(pharmacie):
                points.append({"niveau": "danger", "pharmacie": pharmacie.name if plusieurs else False,
                               "texte": self.env._("%s KHQR payment(s) not found on the bank statement",
                                                   manquants[pharmacie])})
            if seules.get(pharmacie):
                points.append({"niveau": "warning", "pharmacie": pharmacie.name if plusieurs else False,
                               "texte": self.env._("%s bank receipt(s) without a till payment", seules[pharmacie])})
        return sorted(points, key=lambda point: point["niveau"] != "danger")
