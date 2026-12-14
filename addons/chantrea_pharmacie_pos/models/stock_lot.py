from odoo import api, fields, models


class StockLot(models.Model):
    """Lots disponibles dans la pharmacie de la caisse, chargés à l'ouverture : la caisse
    présélectionne le lot qui périme le premier et refuse un lot périmé ou rappelé, même hors ligne."""
    _name = "stock.lot"
    _inherit = ["stock.lot", "pos.load.mixin"]

    # Posé par le lancement d'un rappel (chantrea_pharmacie_registres, D54).
    chantrea_rappele = fields.Boolean(
        string="Recalled", readonly=True, copy=False, index=True,
        help="Recalled by the manufacturer, the Ministry or the supplier: never sold, kept in quarantine.")

    @api.model
    def _chantrea_quantites_caisse(self, config, produits=None):
        """{lot_id: quantité} dans le stock de la caisse (sous-emplacements compris)."""
        emplacement = config.picking_type_id.default_location_src_id
        domaine = [("location_id", "child_of", emplacement.id), ("quantity", ">", 0), ("lot_id", "!=", False)]
        if produits is not None:
            domaine.append(("product_id", "in", produits))
        groupes = self.env["stock.quant"].sudo()._read_group(domaine, ["lot_id"], ["quantity:sum"])
        return {lot.id: quantite for lot, quantite in groupes}

    @api.model
    def _load_pos_data_search_read(self, data, config):
        # Les caissiers n'ont pas accès au stock : lecture limitée au stock de leur caisse.
        return super(StockLot, self.sudo())._load_pos_data_search_read(data, config)

    @api.model
    def _load_pos_data_domain(self, data, config):
        # Lots des produits chargés par la caisse (tous, si seuls les lots sont rechargés).
        # Les lots rappelés de ces produits aussi (sans stock, en quarantaine) : la caisse reconnaît
        # une boîte restée sur l'étagère et la refuse en le disant (D54).
        produits = [produit["id"] for produit in data["product.product"]] if "product.product" in data else None
        en_stock = [("id", "in", list(self._chantrea_quantites_caisse(config, produits)))]
        # Lots communs ou de la pharmacie de la caisse : pas les lots propres aux autres pharmacies (audit du lot 16).
        rappeles = ["&", ("chantrea_rappele", "=", True), ("company_id", "in", [False, config.company_id.id])]
        if produits is not None:
            rappeles = ["&", ("product_id", "in", produits), *rappeles]
        return ["|", *en_stock, *rappeles]

    def _server_date_to_domain(self, domain):
        # Les quantités changent sans que le lot soit modifié : toujours tout recharger.
        return domain

    @api.model
    def _load_pos_data_fields(self, config):
        return ["id", "name", "product_id", "expiration_date", "chantrea_rappele"]

    @api.model
    def _load_pos_data_read(self, records, config):
        lus = super()._load_pos_data_read(records, config)
        quantites = self._chantrea_quantites_caisse(config, records.product_id.ids)
        # Stock mis de côté (commande à distance prête, lot 34, D150) : pas proposé aux autres ventes.
        reserve = self.env["chantrea.stock.reserve"]._par_lot(config.chantrea_pharmacie_id)
        for lot in lus:
            lot["_chantrea_quantite"] = max(quantites.get(lot["id"], 0.0) - reserve.get(lot["id"], 0.0), 0.0)
        return lus
