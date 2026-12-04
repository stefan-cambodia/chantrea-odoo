"""Retour au fournisseur (lot 8) lié à la commande d'origine des lots (lot 15, D79)."""
from odoo import models


class ChantreaRetourFournisseur(models.TransientModel):
    _inherit = "chantrea.retour.fournisseur"

    def _ligne_achat(self, ligne):
        """Ligne de commande qui a fait entrer ce lot dans cette pharmacie, chez ce fournisseur."""
        if not ligne.lot_id:
            return self.env["purchase.order.line"]
        achat = ligne.lot_id._chantrea_reception_achat(self.pharmacie_id.sudo().company_id).move_id.purchase_line_id
        if achat.partner_id.commercial_partner_id != self.partner_id.commercial_partner_id:
            return self.env["purchase.order.line"]
        return achat

    def _cle_mouvement(self, ligne):
        return (ligne.product_id, self._ligne_achat(ligne))

    def _valeurs_mouvement(self, lignes):
        achat = self._ligne_achat(lignes[:1])
        return {"purchase_line_id": achat.id} if achat else {}
