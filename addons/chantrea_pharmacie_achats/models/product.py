from odoo import models


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _chantrea_prix_vente_ht(self, societe):
        """Prix de vente public à l'unité du médicament, hors taxes (taxes de vente de la société)."""
        self.ensure_one()
        produit = self.with_company(societe)
        taxes = produit.taxes_id._filter_taxes_by_company(societe)
        if not taxes:
            return produit.lst_price
        return taxes.compute_all(produit.lst_price, currency=societe.currency_id, product=produit)["total_excluded"]

    def _chantrea_marge(self, prix_achat, societe):
        """D78 : (prix de vente hors taxes, marge en %, marge sous le seuil). Sans prix de vente : pas d'alerte."""
        self.ensure_one()
        vente = self._chantrea_prix_vente_ht(societe)
        if vente <= 0 or prix_achat <= 0:
            return vente, 0.0, False
        marge = (vente - prix_achat) / vente * 100.0
        return vente, marge, marge < societe.chantrea_achat_marge_min - 1e-9 or prix_achat >= vente
