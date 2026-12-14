"""Suivi du déstockage au tableau de bord (lot 32, D145) : péremption évitée et remises accordées par période,
remises à valider et pastilles à imprimer en points d'attention (repris dans le résumé quotidien)."""
from odoo import fields, models
from odoo.tools import format_amount

from odoo.addons.chantrea_pharmacie_tableau.models.tableau import ETATS_VENDUS

MANAGERS = "chantrea_pharmacie.groupe_manager"


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _indicateurs_periode(self, pharmacies, debut, fin):
        resultat = super()._indicateurs_periode(pharmacies, debut, fin)
        # Ventes en déstockage de la période : quantités au coût du lot (péremption évitée) et remises accordées.
        self.env.cr.execute("""
            SELECT d.pharmacie_id,
                   SUM(l.qty * COALESCE(d.cout, 0)),
                   SUM(COALESCE(l.chantrea_destockage_montant, 0) / COALESCE(NULLIF(o.currency_rate, 0), 1.0))
              FROM pos_order_line l
              JOIN pos_order o ON o.id = l.order_id
              JOIN chantrea_destockage d ON d.id = l.chantrea_destockage_id
             WHERE o.state IN %s AND o.date_order >= %s AND o.date_order < %s AND d.pharmacie_id = ANY(%s)
             GROUP BY d.pharmacie_id""", [ETATS_VENDUS, self._instant_utc(debut), self._instant_utc(fin),
                                         pharmacies.ids])
        for pharmacie_id, evite, remises in self.env.cr.fetchall():
            resultat[pharmacie_id]["destockage"] = evite or 0.0
            resultat[pharmacie_id]["destockage_remises"] = remises or 0.0
        return resultat

    def _tuiles(self, pharmacies, bornes, courant, precedent, an_dernier):
        tuiles = super()._tuiles(pharmacies, bornes, courant, precedent, an_dernier)
        totaux = self._totaux(courant)
        debut, fin = bornes["courante"]
        devise = self.env.company.sudo().root_id.currency_id
        aide = self.env._("%s of short-expiry discounts given",
                          format_amount(self.env, totaux["destockage_remises"], devise))
        action = self._action(
            "chantrea_pharmacie_destockage.action_ventes_destockage",
            [("order_id.chantrea_pharmacie_id", "in", pharmacies.ids),
             ("order_id.date_order", ">=", fields.Datetime.to_string(self._instant_utc(debut))),
             ("order_id.date_order", "<", fields.Datetime.to_string(self._instant_utc(fin)))])
        tuiles.append({
            "cle": "destockage", "libelle": self.env._("Saved by short-expiry sales"), "format": "monetaire",
            "sens": 1, "action": action, "detail": aide, "valeur": totaux["destockage"],
            "precedente": self._totaux(precedent)["destockage"] if precedent is not None else None,
            "an_dernier": self._totaux(an_dernier)["destockage"],
        })
        return tuiles

    def _points_attention(self, pharmacies, instantanes, courant):
        points = super()._points_attention(pharmacies, instantanes, courant)
        plusieurs = len(pharmacies) > 1
        Destockage = self.env["chantrea.destockage"].sudo()
        a_valider = dict(Destockage._read_group(
            [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "proposee")], ["pharmacie_id"], ["__count"]))
        en_cours = dict(Destockage._read_group(
            [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "en_cours")], ["pharmacie_id"], ["__count"]))
        a_imprimer = dict(Destockage._read_group(
            [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "en_cours"), ("pastilles_imprimees", "=", False)],
            ["pharmacie_id"], ["__count"]))
        manager = self.env.user.has_group(MANAGERS)
        for pharmacie in pharmacies:
            messages = []
            if manager and a_valider.get(pharmacie):
                messages.append(self.env._("%s short-expiry discount(s) to validate", a_valider[pharmacie]))
            if a_imprimer.get(pharmacie):
                messages.append(self.env._("%s lot(s) on short-expiry discount: print their stickers",
                                           a_imprimer[pharmacie]))
            elif en_cours.get(pharmacie):
                messages.append(self.env._("%s lot(s) on short-expiry discount", en_cours[pharmacie]))
            points += [{"niveau": "warning", "pharmacie": pharmacie.name if plusieurs else False, "texte": texte}
                       for texte in messages]
        return points
