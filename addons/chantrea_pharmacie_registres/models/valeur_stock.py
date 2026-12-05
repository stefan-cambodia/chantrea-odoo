"""Valeur du stock par pharmacie (écran « Stock value by pharmacy »), en une requête (lot 16).

Odoo calcule la valeur d'un quant en Python, quant par quant (champ non stocké) : 47 s pour 10 pharmacies de
1 500 médicaments (docs/pharmacy/PERFORMANCES.md). Les pharmacies sont au coût standard (ou moyen) : la valeur
vaut quantité × coût du produit dans la branche, lu dans la colonne JSON des coûts par société.
"""
from odoo import fields, models, tools


class ChantreaValeurStock(models.Model):
    _name = "chantrea.valeur.stock"
    _description = "Stock value by pharmacy"
    _auto = False
    _order = "pharmacie_id, product_id, lot_id"
    _depends = {
        "stock.quant": ["quantity", "location_id", "lot_id", "product_id", "company_id", "owner_id"],
        "product.product": ["standard_price"],
    }

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    company_id = fields.Many2one("res.company", string="Branch", readonly=True)
    currency_id = fields.Many2one(related="company_id.currency_id", string="Currency")
    product_id = fields.Many2one("product.product", string="Product", readonly=True)
    lot_id = fields.Many2one("stock.lot", string="Lot", readonly=True)
    location_id = fields.Many2one("stock.location", string="Location", readonly=True)
    quantite = fields.Float(string="Quantity", digits="Product Unit", readonly=True)
    cout = fields.Float(string="Unit cost", digits="Product Price", readonly=True, aggregator=None,
                        help="Cost of the product in the branch.")
    valeur = fields.Monetary(string="Value", readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
            SELECT q.id, q.chantrea_pharmacie_id AS pharmacie_id, q.company_id, q.product_id, q.lot_id, q.location_id,
                   q.quantity AS quantite,
                   COALESCE((pp.standard_price ->> q.company_id::text)::numeric, 0) AS cout,
                   q.quantity * COALESCE((pp.standard_price ->> q.company_id::text)::numeric, 0) AS valeur
              FROM stock_quant q
              JOIN stock_location l ON l.id = q.location_id
              JOIN product_product pp ON pp.id = q.product_id
             WHERE q.chantrea_pharmacie_id IS NOT NULL AND l.usage = 'internal' AND q.quantity <> 0
               AND q.owner_id IS NULL
            )""")
