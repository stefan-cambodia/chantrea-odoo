"""Caisse (lot 32, D142) : remises de déstockage en cours de la pharmacie chargées à l'ouverture (hors ligne
comprise)."""
from odoo import api, models


class PosSession(models.Model):
    _inherit = "pos.session"

    @api.model
    def _load_pos_data_models(self, config):
        modeles = super()._load_pos_data_models(config)
        if config.chantrea_pharmacie_id:
            modeles += ["chantrea.destockage"]
        return modeles
