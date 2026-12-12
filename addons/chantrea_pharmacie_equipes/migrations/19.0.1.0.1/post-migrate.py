"""Audit du lot 31 : seuls les pointages contrôlés (borne, caisse) font un pharmacien présent. Ceux d'avant, faits à la
borne ou à la caisse (mode « kiosk »), le sont."""
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    cr.execute("UPDATE hr_attendance SET chantrea_controle = TRUE WHERE in_mode = 'kiosk' AND NOT chantrea_controle")
    _logger.info("Lot 31 : %d pointage(s) de la borne ou de la caisse marqués contrôlés.", cr.rowcount)
