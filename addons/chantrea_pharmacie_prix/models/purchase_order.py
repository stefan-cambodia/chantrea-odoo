from odoo import models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_approve(self, force=False):
        """Un achat confirmé d'une pharmacie peut changer le coût de référence : prix recalculés et proposés
        (lot 27, D130)."""
        resultat = super().button_approve(force=force)
        for commande in self.filtered(lambda c: c.state in ("purchase", "done") and c.chantrea_pharmacie_id):
            modeles = commande.order_line.filtered(lambda l: not l.display_type).product_id.product_tmpl_id
            modeles.sudo()._chantrea_proposer_prix("achat", commande)
        return resultat
