"""Stock mis de côté (lot 34, D150) : quantités d'un lot réservées dans une pharmacie, par exemple la préparation d'une
commande à distance prête mais pas encore vendue. La caisse ne les propose plus aux autres ventes, et le stock
disponible (couverture, risque de péremption, équilibrage, déstockage) les déduit. Écrit par le serveur seulement
(le module qui réserve crée et supprime ses lignes) ; lu par le personnel des sociétés de la pharmacie."""
from collections import defaultdict

from odoo import api, fields, models


class ChantreaStockReserve(models.Model):
    _name = "chantrea.stock.reserve"
    _description = "Stock set aside"
    _order = "pharmacie_id, product_id, id"
    _rec_name = "origine"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True,
                                   ondelete="cascade", readonly=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    product_id = fields.Many2one("product.product", string="Product", required=True, index=True, readonly=True,
                                 ondelete="cascade")
    lot_id = fields.Many2one("stock.lot", string="Lot", index="btree_not_null", readonly=True, ondelete="cascade")
    quantite = fields.Float(string="Quantity", digits="Product Unit", readonly=True)
    origine = fields.Char(string="Set aside for", readonly=True)
    res_model = fields.Char(string="Document model", readonly=True)
    res_id = fields.Integer(string="Document", readonly=True, index=True)

    _quantite_positive = models.Constraint("CHECK(quantite > 0)", "A quantity set aside must be positive.")

    @api.model
    def _quantites(self, pharmacies=None, lots=None, sauf=None):
        """{(pharmacie, lot): quantité mise de côté} (lot 0 : produits sans lot, par produit dans `_par_produit`).
        `sauf` : (modèle, identifiant) d'un document dont la réserve ne compte pas (sa propre préparation)."""
        domaine = [("lot_id", "!=", False)]
        if pharmacies is not None:
            domaine.append(("pharmacie_id", "in", pharmacies.ids))
        if lots is not None:
            domaine.append(("lot_id", "in", lots.ids if hasattr(lots, "ids") else list(lots)))
        if sauf:
            domaine += ["!", "&", ("res_model", "=", sauf[0]), ("res_id", "=", sauf[1])]
        resultat = defaultdict(float)
        for pharmacie, lot, quantite in self.sudo()._read_group(domaine, ["pharmacie_id", "lot_id"], ["quantite:sum"]):
            resultat[(pharmacie.id, lot.id)] += quantite
        return resultat

    @api.model
    def _par_lot(self, pharmacie):
        """{lot_id: quantité mise de côté} dans une pharmacie."""
        if not pharmacie:
            return {}
        return {lot: quantite for (_p, lot), quantite in self._quantites(pharmacie).items()}

    @api.model
    def _reserver(self, document, pharmacie, lignes):
        """Remplace la réserve d'un document : lignes [(produit, lot ou vide, quantité)]."""
        self._liberer(document)
        valeurs = [{"pharmacie_id": pharmacie.id, "product_id": produit.id, "lot_id": lot.id or False,
                    "quantite": quantite, "origine": document.display_name, "res_model": document._name,
                    "res_id": document.id}
                   for produit, lot, quantite in lignes if quantite > 0]
        return self.sudo().create(valeurs)

    @api.model
    def _liberer(self, documents):
        if documents:
            self.sudo().search([("res_model", "=", documents._name), ("res_id", "in", documents.ids)]).unlink()
