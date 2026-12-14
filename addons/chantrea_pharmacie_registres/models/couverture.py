"""Couverture du stock de chaque pharmacie, d'après ses ventes (lot 7)."""
from odoo import fields, models, tools

JOURS_MOYENNE = 30
# Saisons (D45) : l'an dernier, ventes des 30 jours qui viennent rapportées aux 30 jours passés. Ce rapport
# brut est surtout du bruit (une boîte de 100 au lieu de quelques comprimés double un mois) : il est
# compté d'autant moins que les ventes étaient rares ou irrégulières (« ventes équivalentes » de Kish,
# (Σq)² / Σq², poids τ² / (τ² + 1/n₁ + 1/n₂) sur son logarithme), puis borné.
FACTEUR_MIN, FACTEUR_MAX = 0.5, 3.0
TAU_SAISON = 0.25  # écart de saison attendu (logarithme) ; choisi sur les 18 mois de démo


def _log_saison(avant, apres, avant_carres, apres_carres, reference="0"):
    """Expression SQL : logarithme du rapport de saison, moins « reference », pondéré par la quantité
    d'historique ; 0 sans vente dans l'une des deux fenêtres."""
    tau2 = TAU_SAISON ** 2
    return f"""(CASE WHEN {avant} > 0 AND {apres} > 0 AND {avant_carres} > 0 AND {apres_carres} > 0
                     THEN (LN({apres} / {avant}) - {reference})
                          * {tau2} / ({tau2} + {avant_carres} / ({avant} * {avant}) + {apres_carres} / ({apres} * {apres}))
                     ELSE 0 END)"""


class ChantreaCouvertureStock(models.Model):
    """Par pharmacie et produit : stock vendable (non périmé, hors quarantaine), périmé encore en
    stock, en commande, ventes nettes des retours sur 30 et 90 jours, moyenne par jour, facteur de
    saison (l'an dernier), moyenne prévue et jours de couverture. Vue SQL : calculée à chaque lecture.

    Saison = évolution de toute la pharmacie l'an dernier (tourisme, fêtes) × écart propre au produit,
    mesuré sur toutes les pharmacies de la base (le climat est le même) ; chacun pondéré par la quantité
    d'historique, le tout borné entre 0,5 et 3."""
    _name = "chantrea.couverture.stock"
    _description = "Stock cover of a pharmacy"
    _auto = False
    _order = "couverture_jours, pharmacie_id, product_id"
    _depends = {
        "stock.quant": ["quantity", "location_id", "lot_id", "product_id"],
        "stock.move": ["state", "product_qty", "date", "location_id", "location_dest_id", "product_id"],
        "stock.lot": ["expiration_date"],
        "chantrea.pharmacie": ["warehouse_id", "company_id", "active"],
        "res.company": ["chantrea_reappro_delai"],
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
    facteur_saison = fields.Float(
        string="Season", digits=(16, 2), readonly=True, aggregator=None,
        help="Last year, sales of the coming 30 days compared with the past 30 days: change of the whole pharmacy, "
             "times the change of this product in all pharmacies. Counts less when last year's sales were few or "
             "irregular; between 0.5 and 3; 1: no sale last year at that time.")
    moyenne_prevue = fields.Float(string="Expected per day", digits=(16, 2), readonly=True, aggregator=None,
                                  help="Sold per day, times the season factor: used for cover, orders and rules.")
    couverture_jours = fields.Float(string="Days of cover", digits=(16, 1), readonly=True, aggregator=None,
                                    help="Sellable stock divided by the expected sales per day. Empty: no sale in 30 days.")
    derniere_vente = fields.Datetime(string="Last sale", readonly=True)
    a_commander = fields.Boolean(string="To order", readonly=True,
                                 help="Sold, and the stock (with what is incoming) lasts less than the supplier lead time.")
    dormant = fields.Boolean(string="Dormant", readonly=True, help="In stock, no sale in 90 days.")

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
            ), lieux AS (
                -- emplacements du stock de chaque pharmacie (sous son stock : la quarantaine n'en est pas) ;
                -- précalculés une fois, puis joints par identifiant (lot 16 : performances)
                SELECT l.id AS location_id, ph.pharmacie_id
                  FROM stock_location l
                  JOIN pharmacies ph ON l.parent_path LIKE ph.chemin || '%%'
            ), stock AS (
                -- stock mis de côté (commande à distance prête, lot 34, D150) : déduit du vendable
                SELECT pharmacie_id, product_id, SUM(vendable) AS vendable, SUM(perime) AS perime
                  FROM (
                    SELECT li.pharmacie_id, q.product_id,
                           SUM(q.quantity) FILTER (WHERE lot.expiration_date IS NULL
                                                      OR lot.expiration_date > (now() AT TIME ZONE 'UTC')) AS vendable,
                           SUM(q.quantity) FILTER (WHERE lot.expiration_date <= (now() AT TIME ZONE 'UTC')) AS perime
                      FROM stock_quant q
                      JOIN lieux li ON li.location_id = q.location_id
                 LEFT JOIN stock_lot lot ON lot.id = q.lot_id
                     WHERE q.quantity <> 0
                     GROUP BY li.pharmacie_id, q.product_id
                     UNION ALL
                    SELECT r.pharmacie_id, r.product_id, -SUM(r.quantite) AS vendable, NULL AS perime
                      FROM chantrea_stock_reserve r
                 LEFT JOIN stock_lot lot ON lot.id = r.lot_id
                     WHERE lot.expiration_date IS NULL OR lot.expiration_date > (now() AT TIME ZONE 'UTC')
                     GROUP BY r.pharmacie_id, r.product_id
                  ) s
                 GROUP BY pharmacie_id, product_id
            ), mouvements AS (
                -- ventes (quantité positive) et retours (négative), sur 13 mois
                SELECT li.pharmacie_id, m.product_id, m.date, TRUE AS sortie, m.product_qty AS q
                  FROM stock_move m
                  JOIN lieux li ON li.location_id = m.location_id
                  JOIN stock_location dst ON dst.id = m.location_dest_id AND dst.usage = 'customer'
                 WHERE m.state = 'done' AND m.date >= (now() AT TIME ZONE 'UTC') - interval '{365 + JOURS_MOYENNE} days'
                UNION ALL
                SELECT li.pharmacie_id, m.product_id, m.date, FALSE AS sortie, -m.product_qty AS q
                  FROM stock_move m
                  JOIN lieux li ON li.location_id = m.location_dest_id
                  JOIN stock_location src ON src.id = m.location_id AND src.usage = 'customer'
                 WHERE m.state = 'done' AND m.date >= (now() AT TIME ZONE 'UTC') - interval '{365 + JOURS_MOYENNE} days'
            ), ventes AS (
                -- « avant » / « apres » : l'an dernier, les 30 jours avant et après la date d'aujourd'hui
                SELECT pharmacie_id, product_id,
                       SUM(q) FILTER (WHERE date >= (now() AT TIME ZONE 'UTC') - interval '{JOURS_MOYENNE} days') AS vendu_30,
                       SUM(q) FILTER (WHERE date >= (now() AT TIME ZONE 'UTC') - interval '90 days') AS vendu_90,
                       SUM(q) FILTER (WHERE date < (now() AT TIME ZONE 'UTC') - interval '365 days') AS av,
                       SUM(q * q) FILTER (WHERE date < (now() AT TIME ZONE 'UTC') - interval '365 days') AS av2,
                       SUM(q) FILTER (WHERE date >= (now() AT TIME ZONE 'UTC') - interval '365 days'
                                        AND date < (now() AT TIME ZONE 'UTC') - interval '{365 - JOURS_MOYENNE} days') AS ap,
                       SUM(q * q) FILTER (WHERE date >= (now() AT TIME ZONE 'UTC') - interval '365 days'
                                            AND date < (now() AT TIME ZONE 'UTC') - interval '{365 - JOURS_MOYENNE} days') AS ap2,
                       MAX(date) FILTER (WHERE sortie) AS derniere_vente
                  FROM mouvements
                 GROUP BY pharmacie_id, product_id
            ), saison_pharmacie AS MATERIALIZED (  -- calculées une fois, même filtrées (lot 16)
                SELECT pharmacie_id, {_log_saison("SUM(av)", "SUM(ap)", "SUM(av2)", "SUM(ap2)")} AS lg
                  FROM ventes GROUP BY pharmacie_id
            ), saison_ensemble AS (
                SELECT CASE WHEN SUM(av) > 0 AND SUM(ap) > 0 THEN LN(SUM(ap) / SUM(av)) ELSE 0 END AS lg
                  FROM ventes
            ), saison_produit AS MATERIALIZED (
                SELECT product_id, {_log_saison("SUM(av)", "SUM(ap)", "SUM(av2)", "SUM(ap2)",
                                                "(SELECT lg FROM saison_ensemble)")} AS lg
                  FROM ventes GROUP BY product_id
            ), saisons AS MATERIALIZED (
                SELECT v.pharmacie_id, v.product_id,
                       LEAST(GREATEST(EXP(sph.lg + spr.lg), {FACTEUR_MIN}), {FACTEUR_MAX}) AS facteur
                  FROM ventes v
                  JOIN saison_pharmacie sph ON sph.pharmacie_id = v.pharmacie_id
                  JOIN saison_produit spr ON spr.product_id = v.product_id
            ), entrees AS (
                SELECT li.pharmacie_id, m.product_id, SUM(m.product_qty) AS en_commande
                  FROM stock_move m
                  JOIN lieux li ON li.location_id = m.location_dest_id
             LEFT JOIN lieux depuis ON depuis.location_id = m.location_id AND depuis.pharmacie_id = li.pharmacie_id
                 WHERE m.state IN ('waiting', 'confirmed', 'partially_available', 'assigned') AND depuis.location_id IS NULL
                 GROUP BY li.pharmacie_id, m.product_id
            ), valeurs AS (
                -- Une ligne par source, regroupées ensuite : pas de jointure entre les CTE (dont PostgreSQL estime
                -- mal la taille : une pharmacie seule relisait ventes et saisons pour chaque produit, lot 31).
                SELECT pharmacie_id, product_id, vendable > 0 OR perime > 0 AS cle, vendable, perime,
                       NULL::numeric AS en_commande, NULL::numeric AS vendu_30, NULL::numeric AS vendu_90,
                       NULL::numeric AS facteur, NULL::timestamp AS derniere_vente
                  FROM stock
                UNION ALL
                SELECT pharmacie_id, product_id, vendu_90 IS NOT NULL, NULL, NULL, NULL, vendu_30, vendu_90, NULL,
                       derniere_vente
                  FROM ventes
                UNION ALL
                SELECT pharmacie_id, product_id, FALSE, NULL, NULL, NULL, NULL, NULL, facteur, NULL FROM saisons
                UNION ALL
                SELECT pharmacie_id, product_id, TRUE, NULL, NULL, en_commande, NULL, NULL, NULL, NULL FROM entrees
            ), cles AS (
                SELECT pharmacie_id, product_id, MAX(vendable) AS vendable, MAX(perime) AS perime,
                       MAX(en_commande) AS en_commande, MAX(vendu_30) AS vendu_30, MAX(vendu_90) AS vendu_90,
                       MAX(facteur) AS facteur, MAX(derniere_vente) AS derniere_vente
                  FROM valeurs
                 GROUP BY pharmacie_id, product_id
                HAVING BOOL_OR(cle)
            ), lignes AS (
                SELECT c.pharmacie_id::bigint * 1000000 + c.product_id AS id,
                       c.pharmacie_id, ph.company_id, c.product_id,
                       COALESCE(pt.chantrea_medicament, FALSE) AS medicament,
                       COALESCE(c.vendable, 0) AS stock_vendable,
                       COALESCE(c.perime, 0) AS stock_perime,
                       COALESCE(c.en_commande, 0) AS en_commande,
                       COALESCE(c.vendu_30, 0) AS vendu_30,
                       COALESCE(c.vendu_90, 0) AS vendu_90,
                       GREATEST(COALESCE(c.vendu_30, 0), 0) / {JOURS_MOYENNE}.0 AS moyenne_jour,
                       COALESCE(c.facteur, 1.0) AS facteur_saison,
                       GREATEST(COALESCE(c.vendu_30, 0), 0) / {JOURS_MOYENNE}.0 * COALESCE(c.facteur, 1.0) AS moyenne_prevue,
                       CASE WHEN COALESCE(c.vendu_30, 0) > 0
                            THEN COALESCE(c.vendable, 0) / (c.vendu_30 / {JOURS_MOYENNE}.0 * COALESCE(c.facteur, 1.0))
                       END AS couverture_jours,
                       c.derniere_vente,
                       (COALESCE(c.vendable, 0) > 0 AND COALESCE(c.vendu_90, 0) <= 0) AS dormant,
                       COALESCE(co.chantrea_reappro_delai, 0) AS delai
                  FROM cles c
                  JOIN pharmacies ph ON ph.pharmacie_id = c.pharmacie_id
                  JOIN res_company co ON co.id = ph.company_id
                  JOIN product_product pp ON pp.id = c.product_id
                  JOIN product_template pt ON pt.id = pp.product_tmpl_id
            )
            -- « à commander » : vendu, et le stock (avec ce qui arrive) dure moins que le délai du fournisseur
            SELECT id, pharmacie_id, company_id, product_id, medicament, stock_vendable, stock_perime, en_commande,
                   vendu_30, vendu_90, moyenne_jour, facteur_saison, moyenne_prevue, couverture_jours,
                   derniere_vente, dormant,
                   (moyenne_prevue > 0 AND stock_vendable + en_commande < moyenne_prevue * delai) AS a_commander
              FROM lignes
            )""")
