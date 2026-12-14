"""Calcul de la nuit (lot 32, D140) : après les péremptions, le risque (lot 7) et l'équilibrage (lot 26)."""
import logging

from odoo import api, models

_logger = logging.getLogger(__name__)


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    @api.model
    def _cron_peremptions(self):
        resultat = super()._cron_peremptions()
        try:  # un échec n'annule pas les péremptions ni l'équilibrage de la nuit
            with self.env.cr.savepoint():
                self.env["chantrea.destockage"]._chantrea_nuit()
        except Exception:  # noqa: BLE001
            _logger.exception("Déstockage : calcul de la nuit en échec.")
        return resultat
