import logging

from odoo import models

_logger = logging.getLogger(__name__)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_approve(self, force=False):
        """Un achat confirmé d'une pharmacie peut changer le coût de référence : prix recalculés et proposés
        (lot 27, D130)."""
        resultat = super().button_approve(force=force)
        for commande in self.filtered(lambda c: c.state in ("purchase", "done") and c.chantrea_pharmacie_id):
            modeles = commande.order_line.filtered(lambda l: not l.display_type).product_id.product_tmpl_id
            try:  # une proposition impossible ne bloque pas la confirmation de l'achat (audit du lot 31)
                with self.env.cr.savepoint():
                    modeles.sudo()._chantrea_proposer_prix("achat", commande)
            except Exception:  # noqa: BLE001
                _logger.exception("Prix de vente non proposés après la confirmation de %s.", commande.name)
        return resultat
