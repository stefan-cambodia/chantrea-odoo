from odoo import fields, models, tools


class ChantreaRegistreStupefiant(models.Model):
    """Registre des stupéfiants et psychotropes, tiré des mouvements de stock validés (aucune
    saisie en double) : entrées et sorties de chaque pharmacie par produit et par lot, solde
    cumulé, n° d'ordonnance des ventes de caisse. Un transfert interne à la pharmacie (vers la
    quarantaine) ne change pas son solde ; un transfert entre pharmacies sort de l'une et entre
    dans l'autre."""
    _name = "chantrea.registre.stupefiant"
    _description = "Narcotics register"
    _auto = False
    _order = "date, id"
    # Écritures en attente sur ces champs envoyées à la base avant toute lecture de la vue.
    _depends = {
        "stock.move.line": ["date", "product_id", "lot_id", "quantity_product_uom", "location_id",
                            "location_dest_id", "state", "move_id", "picking_id"],
        "stock.move": ["reference"],
        "stock.location": ["warehouse_id"],
        "stock.picking": ["pos_order_id"],
        "product.template": ["chantrea_delivrance"],
        "chantrea.pharmacie": ["warehouse_id", "company_id"],
        "pos.order.line": ["order_id", "product_id", "chantrea_delivrance_id"],
        "chantrea.delivrance": ["numero_ordonnance"],
    }

    date = fields.Datetime(string="Date", readonly=True)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    company_id = fields.Many2one("res.company", string="Branch", readonly=True)
    product_id = fields.Many2one("product.product", string="Medicine", readonly=True)
    lot_id = fields.Many2one("stock.lot", string="Lot", readonly=True)
    entree = fields.Float(string="In", digits="Product Unit", readonly=True)
    sortie = fields.Float(string="Out", digits="Product Unit", readonly=True)
    solde = fields.Float(string="Balance", digits="Product Unit", readonly=True,
                         help="Stock of this lot in the pharmacy after the movement.")
    reference = fields.Char(string="Reference", readonly=True)
    location_id = fields.Many2one("stock.location", string="From", readonly=True)
    location_dest_id = fields.Many2one("stock.location", string="To", readonly=True)
    commande_id = fields.Many2one("pos.order", string="Sale", readonly=True)
    ordonnances = fields.Char(string="Prescription No.", readonly=True)
    move_line_id = fields.Many2one("stock.move.line", string="Stock movement", readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
            WITH mouvements AS (
                SELECT ml.id AS move_line_id, ml.date, ml.product_id, ml.lot_id,
                       ml.quantity_product_uom AS quantite, m.reference,
                       ml.location_id, ml.location_dest_id,
                       src.warehouse_id AS entrepot_source, dst.warehouse_id AS entrepot_destination,
                       p.pos_order_id AS commande_id
                  FROM stock_move_line ml
                  JOIN stock_move m ON m.id = ml.move_id
                  JOIN product_product pp ON pp.id = ml.product_id
                  JOIN product_template pt ON pt.id = pp.product_tmpl_id
                  JOIN stock_location src ON src.id = ml.location_id
                  JOIN stock_location dst ON dst.id = ml.location_dest_id
             LEFT JOIN stock_picking p ON p.id = ml.picking_id
                 WHERE ml.state = 'done' AND pt.chantrea_delivrance = 'stupefiant'
            ), sens AS (
                SELECT mv.move_line_id * 2 AS id, mv.*, mv.entrepot_destination AS entrepot_id,
                       mv.quantite AS entree, 0.0 AS sortie
                  FROM mouvements mv
                 WHERE mv.entrepot_destination IS NOT NULL
                   AND mv.entrepot_destination IS DISTINCT FROM mv.entrepot_source
                UNION ALL
                SELECT mv.move_line_id * 2 + 1 AS id, mv.*, mv.entrepot_source AS entrepot_id,
                       0.0 AS entree, mv.quantite AS sortie
                  FROM mouvements mv
                 WHERE mv.entrepot_source IS NOT NULL
                   AND mv.entrepot_source IS DISTINCT FROM mv.entrepot_destination
            )
            SELECT s.id, s.date, ph.id AS pharmacie_id, ph.company_id, s.product_id, s.lot_id,
                   s.entree, s.sortie,
                   SUM(s.entree - s.sortie) OVER (
                       PARTITION BY s.entrepot_id, s.product_id, s.lot_id ORDER BY s.date, s.id
                   ) AS solde,
                   s.reference, s.location_id, s.location_dest_id, s.commande_id, s.move_line_id,
                   (SELECT string_agg(DISTINCT d.numero_ordonnance, ', ')
                      FROM pos_order_line l
                      JOIN chantrea_delivrance d ON d.id = l.chantrea_delivrance_id
                     WHERE l.order_id = s.commande_id AND l.product_id = s.product_id) AS ordonnances
              FROM sens s
              JOIN chantrea_pharmacie ph ON ph.warehouse_id = s.entrepot_id
            )
        """)
