"""Ce qui déclenche une alerte immédiate (D118) : une vente de caisse et un rappel de lot."""
from datetime import timedelta

from odoo import fields, models

from odoo.addons.chantrea_pharmacie_equipes.models.periode import RELEVE_MINUTES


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
        # Vente sans pharmacien pointé : une alerte pour toute la période, pas une par vente. La vente n'a sa propre
        # alerte « à vérifier » que si elle a aussi un autre écart (une ligne de chantrea_anomalie par écart).
        sans_pharmacien = bool(self.sudo()._chantrea_lignes_sans_pharmacien())
        if sans_pharmacien:
            self._chantrea_alerter_sans_pharmacien(pharmacie)
        ecarts = [ligne for ligne in (self.chantrea_anomalie or "").split("\n") if ligne.strip()]
        if self.chantrea_a_verifier and len(ecarts) > (1 if sans_pharmacien else 0):
            Alerte._declarer(pharmacie, "anomalie", self.name)

    def _chantrea_alerter_sans_pharmacien(self, pharmacie):
        """Période couverte par la vente ; sans période encore relevée (le relevé passe toutes les 15 minutes) et
        pour une vente du moment, elle est ouverte tout de suite."""
        Periode = self.env["chantrea.equipe.periode"]
        moment = self.sudo()._chantrea_moment_presence()
        periode = Periode._chantrea_periode_de(pharmacie, moment)
        if not periode and fields.Datetime.now() - moment <= timedelta(minutes=RELEVE_MINUTES):
            periode = Periode._chantrea_ouvrir(pharmacie, moment)
        self.env["chantrea.alerte"]._declarer_sans_pharmacien(pharmacie, periode, moment)


class ChantreaRappel(models.Model):
    _inherit = "chantrea.rappel"

    def action_lancer(self):
        resultat = super().action_lancer()
        for rappel in self.filtered(lambda r: r.state == "active"):
            for pharmacie in rappel.pharmacie_ids:
                self.env["chantrea.alerte"]._declarer(pharmacie, "rappel", rappel.name)
        return resultat
