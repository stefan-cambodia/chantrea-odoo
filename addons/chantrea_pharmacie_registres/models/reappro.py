"""Règles de réapprovisionnement min/max calculées d'après les ventes de chaque pharmacie (lot 7),
corrigées de la saison d'après l'an dernier (D45).

Odoo fait le reste : l'écran natif *Replenishment* propose les quantités à commander, et le bouton
« Order » crée la demande de prix au fournisseur ou le transfert depuis une autre pharmacie (route de
réapprovisionnement, D36)."""
import logging
import math

from odoo import api, fields, models
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)


class StockWarehouseOrderpoint(models.Model):
    _inherit = "stock.warehouse.orderpoint"

    chantrea_auto = fields.Boolean(
        string="From sales", readonly=True, copy=False,
        help="Minimum and maximum computed from the sales of the pharmacy, updated every week. Rules made "
             "by hand are never changed.")


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _chantrea_calculer_regles_reappro(self):
        """Crée ou met à jour les règles « d'après les ventes » des médicaments vendus ; celles des
        médicaments qui ne se vendent plus repassent à zéro. Renvoie le nombre de règles écrites."""
        Regle = self.env["stock.warehouse.orderpoint"].sudo().with_context(active_test=False)
        Couverture = self.env["chantrea.couverture.stock"].sudo()
        ecrites = 0
        for pharmacie in self.sudo():
            societe = pharmacie.company_id
            delai = societe.chantrea_reappro_delai
            garde = societe.chantrea_reappro_couverture
            stock = pharmacie.warehouse_id.lot_stock_id
            moyennes = {ligne.product_id: ligne.moyenne_prevue
                        for ligne in Couverture.search([("pharmacie_id", "=", pharmacie.id), ("medicament", "=", True)])}
            existantes = {regle.product_id: regle for regle in Regle.search([("location_id", "=", stock.id)])}
            for produit, moyenne in moyennes.items():
                if moyenne <= 0 and produit not in existantes:
                    continue
                mini = math.ceil(moyenne * delai) if moyenne > 0 else 0
                maxi = max(mini, math.ceil(moyenne * (delai + garde))) if moyenne > 0 else 0
                regle = existantes.get(produit)
                valeurs = {"product_min_qty": mini, "product_max_qty": maxi, "trigger": "manual", "active": True}
                if regle and not regle.chantrea_auto:
                    continue  # règle faite à la main : jamais touchée
                if regle:
                    if (regle.product_min_qty, regle.product_max_qty, regle.active) != (mini, maxi, True):
                        regle.write(valeurs)
                        ecrites += 1
                elif mini > 0:
                    Regle.with_company(societe).create({
                        **valeurs, "product_id": produit.id, "location_id": stock.id,
                        "warehouse_id": pharmacie.warehouse_id.id, "company_id": societe.id, "chantrea_auto": True})
                    ecrites += 1
            _logger.info("Pharmacie %s : règles de réapprovisionnement d'après les ventes mises à jour.", pharmacie.name)
        return ecrites

    def action_regles_reappro(self):
        """Bouton de la fiche (managers) : règles mises à jour, puis l'écran natif de réapprovisionnement."""
        self.ensure_one()
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can update the reordering rules."))
        self.check_access("read")
        self._chantrea_calculer_regles_reappro()
        action = self.env["stock.warehouse.orderpoint"].with_company(self.company_id)._get_orderpoint_action()
        action["context"] = {**action.get("context", {}), "search_default_warehouse_id": self.warehouse_id.id,
                             "search_default_filter_to_reorder": True}
        action["name"] = self.env._("Replenishment of %s", self.name)
        return action

    @api.model
    def _cron_regles_reappro(self):
        self.search([])._chantrea_calculer_regles_reappro()
