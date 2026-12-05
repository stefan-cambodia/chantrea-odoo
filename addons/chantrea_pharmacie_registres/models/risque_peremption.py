"""Risque de péremption (lot 7, D44) : ce qui périmera avant d'être vendu au rythme actuel."""
import logging
from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)


def quantites_a_risque(lots, moyenne_jour):
    """Vente au rythme moyen, le premier à périmer d'abord (FEFO) : quantité de chaque lot encore en
    stock à sa péremption. Une quantité perdue ne sert aucune vente : les lots suivants servent la
    demande restante. ``lots`` : [(lot, quantité, jours avant péremption)] triés par péremption."""
    cumul = perdu = 0.0
    resultat = []
    for lot, quantite, jours in lots:
        cumul += quantite
        reste = cumul - perdu - moyenne_jour * max(jours, 0)
        risque = min(max(reste, 0.0), quantite)
        perdu += risque
        resultat.append((lot, risque))
    return resultat


class ChantreaRisquePeremption(models.Model):
    """Recalculé chaque jour (après les rappels de péremption) et à la demande ; une ligne par lot à risque."""
    _name = "chantrea.risque.peremption"
    _description = "Expiry risk"
    _order = "valeur_a_risque desc, expiration_date"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    product_id = fields.Many2one("product.product", string="Product", required=True, ondelete="cascade")
    lot_id = fields.Many2one("stock.lot", string="Lot", required=True, ondelete="cascade")
    expiration_date = fields.Datetime(string="Expiry date")
    jours_restants = fields.Integer(string="Days left", aggregator="min")
    quantite = fields.Float(string="In stock", digits="Product Unit")
    moyenne_jour = fields.Float(string="Sold per day", digits=(16, 2), aggregator=None)
    quantite_a_risque = fields.Float(string="Will expire unsold", digits="Product Unit",
                                     help="Quantity still in stock at the expiry date if sales go on at the "
                                          "current pace, first-expiring lots sold first.")
    currency_id = fields.Many2one(related="company_id.currency_id")
    valeur_a_risque = fields.Monetary(string="Value at risk", help="At the cost of the product in the pharmacy.")
    pharmacie_suggeree_id = fields.Many2one(
        "chantrea.pharmacie", string="Sells faster",
        help="Another pharmacy that sells this product faster: a transfer could save the lot.")
    moyenne_suggeree = fields.Float(string="Sold per day there", digits=(16, 2), aggregator=None)

    @api.model
    def _chantrea_recalculer(self, pharmacies=None):
        """Lots vendables (non périmés, hors quarantaine) d'après la couverture : toutes les pharmacies, ou
        celles données (bouton : celles de l'utilisateur, audit du lot 16)."""
        maintenant = fields.Datetime.now()
        Couverture = self.env["chantrea.couverture.stock"].sudo()
        moyennes = {(ligne.pharmacie_id, ligne.product_id): ligne.moyenne_jour
                    for ligne in Couverture.search([("moyenne_jour", ">", 0)])}
        meilleures = {}
        for (pharmacie, produit), moyenne in moyennes.items():
            meilleures.setdefault(produit, []).append((moyenne, pharmacie))
        lignes = []
        if pharmacies is None:
            pharmacies = self.env["chantrea.pharmacie"].sudo().search([])
        for pharmacie in pharmacies.sudo():
            stock = pharmacie.warehouse_id.lot_stock_id
            quants = self.env["stock.quant"].sudo().search([
                ("location_id", "child_of", stock.id), ("quantity", ">", 0), ("lot_id.expiration_date", ">", maintenant)])
            par_produit = defaultdict(lambda: defaultdict(float))
            for quant in quants:
                par_produit[quant.product_id][quant.lot_id] += quant.quantity
            for produit, lots in par_produit.items():
                moyenne = moyennes.get((pharmacie, produit), 0.0)
                tries = sorted(((lot, quantite, (lot.expiration_date - maintenant).total_seconds() / 86400)
                                for lot, quantite in lots.items()), key=lambda l: l[2])
                autres = sorted((m, p) for m, p in meilleures.get(produit, []) if p != pharmacie and m > moyenne)
                cout = produit.with_company(pharmacie.company_id).standard_price
                for lot, risque in quantites_a_risque(tries, moyenne):
                    if risque <= 0:
                        continue
                    jours = (lot.expiration_date - maintenant).days
                    lignes.append({
                        "pharmacie_id": pharmacie.id, "product_id": produit.id, "lot_id": lot.id,
                        "expiration_date": lot.expiration_date, "jours_restants": jours, "quantite": lots[lot],
                        "moyenne_jour": moyenne, "quantite_a_risque": risque, "valeur_a_risque": risque * cout,
                        "pharmacie_suggeree_id": autres[-1][1].id if autres else False,
                        "moyenne_suggeree": autres[-1][0] if autres else 0.0,
                    })
        self.sudo().search([("pharmacie_id", "in", pharmacies.ids)]).unlink()
        self.sudo().create(lignes)
        _logger.info("Risque de péremption recalculé : %d lot(s) à risque.", len(lignes))

    def action_recalculer(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can recompute the expiry risk."))
        self._chantrea_recalculer(self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)]))
        return {"type": "ir.actions.client", "tag": "soft_reload"}
