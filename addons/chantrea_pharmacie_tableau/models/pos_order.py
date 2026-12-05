"""Ventes de caisse : un mois gardé pour le graphique du tableau de bord est oublié quand une de ses ventes
change (lot 20)."""
from dateutil.relativedelta import relativedelta

from odoo import api, models

CHAMPS_DU_GRAPHIQUE = {"date_order", "state", "session_id", "lines", "currency_rate"}


class PosOrder(models.Model):
    _inherit = "pos.order"

    @api.model_create_multi
    def create(self, vals_list):
        commandes = super().create(vals_list)
        commandes._chantrea_oublier_mois()
        return commandes

    def write(self, vals):
        if CHAMPS_DU_GRAPHIQUE.isdisjoint(vals):
            return super().write(vals)
        self._chantrea_oublier_mois()  # mois d'avant le changement de date
        resultat = super().write(vals)
        self._chantrea_oublier_mois()
        return resultat

    def _chantrea_oublier_mois(self):
        """Efface les mois gardés des pharmacies de ces ventes autour de leur date (un jour de marge de part et
        d'autre : le mois est celui de l'heure locale)."""
        paires = set()
        for commande in self.sudo():
            pharmacie = commande.session_id.config_id.chantrea_pharmacie_id
            if pharmacie and commande.date_order:
                for jour in (commande.date_order - relativedelta(days=1), commande.date_order + relativedelta(days=1)):
                    paires.add((pharmacie.id, jour.date().replace(day=1)))
        if paires:
            self.env.cr.execute(
                "DELETE FROM chantrea_tableau_mois WHERE (pharmacie_id, mois) IN %s", [tuple(paires)])
