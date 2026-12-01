"""Couverture du stock de chaque pharmacie, d'après ses ventes (lot 7)."""
from odoo import api, fields, models, tools
from odoo.fields import Domain

JOURS_MOYENNE = 30


class ChantreaCouvertureStock(models.Model):
    """Par pharmacie et produit : stock vendable (non périmé, hors quarantaine), périmé encore en
    stock, en commande, ventes nettes des retours sur 30 et 90 jours, moyenne par jour et jours de
    couverture. Vue SQL : calculée à chaque lecture, sans saisie."""
    _name = "chantrea.couverture.stock"
    _description = "Stock cover of a pharmacy"
    _auto = False
    _order = "couverture_jours, pharmacie_id, product_id"
    _depends = {
        "stock.quant": ["quantity", "location_id", "lot_id", "product_id"],
        "stock.move": ["state", "product_qty", "date", "location_id", "location_dest_id", "product_id"],
        "stock.lot": ["expiration_date"],
        "chantrea.pharmacie": ["warehouse_id", "company_id", "active"],
    }

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    company_id = fields.Many2one("res.company", string="Branch", readonly=True)
    product_id = fields.Many2one("product.product", string="Product", readonly=True)
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    medicament = fields.Boolean(string="Medicine", readonly=True)
    stock_vendable = fields.Float(string="Sellable stock", digits="Product Unit", readonly=True,
                                  help="In the stock of the pharmacy, not expired (quarantine excluded).")
    stock_perime = fields.Float(string="Expired in stock", digits="Product Unit", readonly=True)
    en_commande = fields.Float(string="Incoming", digits="Product Unit", readonly=True,
                               help="Receptions and transfers to come.")
    vendu_30 = fields.Float(string="Sold (30 days)", digits="Product Unit", readonly=True)
    vendu_90 = fields.Float(string="Sold (90 days)", digits="Product Unit", readonly=True)
    moyenne_jour = fields.Float(string="Sold per day", digits=(16, 2), readonly=True, aggregator=None,
                                help="Average of the last 30 days, returns deducted.")
    couverture_jours = fields.Float(string="Days of cover", digits=(16, 1), readonly=True, aggregator=None,
                                    help="Sellable stock divided by the sales per day. Empty: no sale in 30 days.")
    derniere_vente = fields.Datetime(string="Last sale", readonly=True)
    a_commander = fields.Boolean(string="To order", compute="_compute_a_commander", search="_search_a_commander",
                                 help="Sold, and the stock (with what is incoming) lasts less than the supplier lead time.")
    dormant = fields.Boolean(string="Dormant", readonly=True, help="In stock, no sale in 90 days.")

    @api.depends("company_id.chantrea_reappro_delai")
    def _compute_a_commander(self):
        """Délai fournisseur de la pharmacie (réglage recopié sur sa branche)."""
        for ligne in self:
            ligne.a_commander = ligne.moyenne_jour > 0 and (
                ligne.stock_vendable + ligne.en_commande) < ligne.moyenne_jour * ligne.company_id.chantrea_reappro_delai

    def _search_a_commander(self, operator, value):
        if operator not in ("=", "!=") or not isinstance(value, bool):
            return NotImplemented
        self.env.flush_all()  # ventes et stock encore en mémoire
        self.env.cr.execute(f"""
            SELECT c.id FROM {self._table} c JOIN res_company co ON co.id = c.company_id
             WHERE c.moyenne_jour > 0
               AND c.stock_vendable + c.en_commande < c.moyenne_jour * COALESCE(co.chantrea_reappro_delai, 0)""")
        ids = [ligne[0] for ligne in self.env.cr.fetchall()]
        positif = (operator == "=") == value
        return Domain("id", "in" if positif else "not in", ids)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
            WITH pharmacies AS (
                SELECT ph.id AS pharmacie_id, ph.company_id, stock.parent_path AS chemin
                  FROM chantrea_pharmacie ph
                  JOIN stock_warehouse wh ON wh.id = ph.warehouse_id
                  JOIN stock_location stock ON stock.id = wh.lot_stock_id
                 WHERE ph.active
            ), maintenant AS (
                SELECT (now() AT TIME ZONE 'UTC') AS t
            ), stock AS (
                SELECT ph.pharmacie_id, q.product_id,
                       SUM(q.quantity) FILTER (WHERE lot.expiration_date IS NULL
                                                  OR lot.expiration_date > (SELECT t FROM maintenant)) AS vendable,
                       SUM(q.quantity) FILTER (WHERE lot.expiration_date <= (SELECT t FROM maintenant)) AS perime
                  FROM stock_quant q
                  JOIN stock_location l ON l.id = q.location_id
                  JOIN pharmacies ph ON l.parent_path LIKE ph.chemin || '%%'
             LEFT JOIN stock_lot lot ON lot.id = q.lot_id
                 GROUP BY ph.pharmacie_id, q.product_id
            ), ventes AS (
                SELECT ph.pharmacie_id, m.product_id,
                       SUM(CASE WHEN dst.usage = 'customer' THEN m.product_qty ELSE -m.product_qty END)
                           FILTER (WHERE m.date >= (SELECT t FROM maintenant) - interval '{JOURS_MOYENNE} days') AS vendu_30,
                       SUM(CASE WHEN dst.usage = 'customer' THEN m.product_qty ELSE -m.product_qty END) AS vendu_90,
                       MAX(m.date) FILTER (WHERE dst.usage = 'customer') AS derniere_vente
                  FROM stock_move m
                  JOIN stock_location src ON src.id = m.location_id
                  JOIN stock_location dst ON dst.id = m.location_dest_id
                  JOIN pharmacies ph ON (dst.usage = 'customer' AND src.parent_path LIKE ph.chemin || '%%')
                                     OR (src.usage = 'customer' AND dst.parent_path LIKE ph.chemin || '%%')
                 WHERE m.state = 'done' AND m.date >= (SELECT t FROM maintenant) - interval '90 days'
                 GROUP BY ph.pharmacie_id, m.product_id
            ), entrees AS (
                SELECT ph.pharmacie_id, m.product_id, SUM(m.product_qty) AS en_commande
                  FROM stock_move m
                  JOIN stock_location src ON src.id = m.location_id
                  JOIN stock_location dst ON dst.id = m.location_dest_id
                  JOIN pharmacies ph ON dst.parent_path LIKE ph.chemin || '%%'
                                    AND src.parent_path NOT LIKE ph.chemin || '%%'
                 WHERE m.state NOT IN ('draft', 'done', 'cancel')
                 GROUP BY ph.pharmacie_id, m.product_id
            ), cles AS (
                SELECT pharmacie_id, product_id FROM stock WHERE vendable > 0 OR perime > 0
                UNION SELECT pharmacie_id, product_id FROM ventes
                UNION SELECT pharmacie_id, product_id FROM entrees
            )
            SELECT c.pharmacie_id::bigint * 1000000 + c.product_id AS id,
                   c.pharmacie_id, ph.company_id, c.product_id,
                   COALESCE(pt.chantrea_medicament, FALSE) AS medicament,
                   COALESCE(s.vendable, 0) AS stock_vendable,
                   COALESCE(s.perime, 0) AS stock_perime,
                   COALESCE(e.en_commande, 0) AS en_commande,
                   COALESCE(v.vendu_30, 0) AS vendu_30,
                   COALESCE(v.vendu_90, 0) AS vendu_90,
                   GREATEST(COALESCE(v.vendu_30, 0), 0) / {JOURS_MOYENNE}.0 AS moyenne_jour,
                   CASE WHEN COALESCE(v.vendu_30, 0) > 0
                        THEN COALESCE(s.vendable, 0) / (v.vendu_30 / {JOURS_MOYENNE}.0) END AS couverture_jours,
                   v.derniere_vente,
                   (COALESCE(s.vendable, 0) > 0 AND COALESCE(v.vendu_90, 0) <= 0) AS dormant
              FROM cles c
              JOIN pharmacies ph ON ph.pharmacie_id = c.pharmacie_id
              JOIN product_product pp ON pp.id = c.product_id
              JOIN product_template pt ON pt.id = pp.product_tmpl_id
         LEFT JOIN stock s ON s.pharmacie_id = c.pharmacie_id AND s.product_id = c.product_id
         LEFT JOIN ventes v ON v.pharmacie_id = c.pharmacie_id AND v.product_id = c.product_id
         LEFT JOIN entrees e ON e.pharmacie_id = c.pharmacie_id AND e.product_id = c.product_id
            )""")
