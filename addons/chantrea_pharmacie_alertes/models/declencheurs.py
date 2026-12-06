"""Ce qui déclenche une alerte immédiate (D118) : une vente de caisse et un rappel de lot."""
from odoo import models


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _process_saved_order(self, draft):
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self.config_id.chantrea_pharmacie_id:
            self._chantrea_alerter()
        return resultat

    def _chantrea_alerter(self):
        Alerte = self.env["chantrea.alerte"]
        pharmacie = self.config_id.chantrea_pharmacie_id
        if any(d.type == "derogation" for d in self.chantrea_delivrance_ids):
            Alerte._declarer(pharmacie, "derogation", self.name)
        if any(ligne.product_id.product_tmpl_id.chantrea_delivrance == "stupefiant" for ligne in self.lines):
            Alerte._declarer(pharmacie, "stupefiant", self.name)
        if self.chantrea_a_verifier:
            Alerte._declarer(pharmacie, "anomalie", self.name)


class ChantreaRappel(models.Model):
    _inherit = "chantrea.rappel"

    def action_lancer(self):
        resultat = super().action_lancer()
        for rappel in self.filtered(lambda r: r.state == "active"):
            for pharmacie in rappel.pharmacie_ids:
                self.env["chantrea.alerte"]._declarer(pharmacie, "rappel", rappel.name)
        return resultat
