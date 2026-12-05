from odoo import models


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _chantrea_prix_vente_ht(self, societe, memoire=None):
        """Prix de vente public à l'unité du médicament, hors taxes (taxes de vente de la société).
        « memoire » (dict) : partagé entre les appels d'un même calcul, il évite de refaire le filtre des taxes et le
        calcul hors taxes pour chaque médicament et chaque pharmacie (le résultat ne dépend que des taxes et du prix
        quand elles sont en pourcentage)."""
        self.ensure_one()
        memoire = {} if memoire is None else memoire
        # Taxes et prix public : communs aux sociétés (les taxes sont filtrées ci-dessous), lus une fois par produit.
        if ("produit", self.id) not in memoire:
            memoire["produit", self.id] = (self.taxes_id, self.lst_price)
        toutes, prix = memoire["produit", self.id]
        cle_taxes = ("taxes", tuple(toutes.ids), societe.id)
        if cle_taxes not in memoire:
            memoire[cle_taxes] = toutes._filter_taxes_by_company(societe)
        taxes = memoire[cle_taxes]
        if not taxes or not any(taxes.mapped("price_include")):
            return prix  # taxes en sus du prix : il est déjà hors taxes
        if not all(t.amount_type in ("percent", "division") for t in taxes):
            return taxes.compute_all(prix, currency=societe.currency_id, product=self)["total_excluded"]
        cle = ("ht", tuple(taxes.ids), prix, societe.currency_id.id)
        if cle not in memoire:
            memoire[cle] = taxes.compute_all(prix, currency=societe.currency_id, product=self)["total_excluded"]
        return memoire[cle]

    def _chantrea_marge(self, prix_achat, societe, memoire=None):
        """D78 : (prix de vente hors taxes, marge en %, marge sous le seuil). Sans prix de vente : pas d'alerte."""
        self.ensure_one()
        vente = self._chantrea_prix_vente_ht(societe, memoire)
        if vente <= 0 or prix_achat <= 0:
            return vente, 0.0, False
        marge = (vente - prix_achat) / vente * 100.0
        return vente, marge, marge < societe.chantrea_achat_marge_min - 1e-9 or prix_achat >= vente


class ProductSupplierinfo(models.Model):
    _inherit = "product.supplierinfo"

    def _get_filtered_supplier(self, company_id, product_id, params=False):
        """Les pharmacies (branches) voient aussi les tarifs de la société mère : produits et fournisseurs sont
        communs aux pharmacies d'un client (D12, D77). Odoo ne garde que ceux de la société de la commande."""
        resultat = super()._get_filtered_supplier(company_id, product_id, params)
        if not company_id or not company_id.parent_id:
            return resultat
        meres = company_id.parent_ids - company_id
        return self.filtered(lambda s: s in resultat or (  # même ordre que les tarifs reçus
            s.company_id in meres and s.partner_id.sudo().active and (not s.product_id or s.product_id == product_id)))
