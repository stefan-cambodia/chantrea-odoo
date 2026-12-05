"""Comparaison des prix fournisseurs (lot 15, D77).

Une ligne par médicament et fournisseur : prix ramenés à l'unité du médicament (comprimé, gélule…) et
à la devise de la société, remises déduites, hors taxes. Achats = commandes confirmées des 12 derniers
mois de toutes les pharmacies ; tarif = prix de base du fournisseur (quantité minimale de 1 au plus,
en cours de validité). Prix de référence = le plus bas du dernier achat et du tarif.
"""
from odoo import api, fields, models, tools
from odoo.fields import Domain


class ChantreaPrixFournisseur(models.Model):
    _name = "chantrea.prix.fournisseur"
    _description = "Supplier prices of a medicine"
    _auto = False
    _order = "product_id, prix_reference, partner_id"
    _rec_name = "product_id"
    _depends = {
        "purchase.order": ["state", "date_approve", "currency_rate", "partner_id"],
        "purchase.order.line": ["price_subtotal", "product_uom_qty", "product_id", "display_type"],
        "product.supplierinfo": ["price", "discount", "min_qty", "product_uom_id", "currency_id", "date_start",
                                 "date_end", "partner_id", "product_id", "product_tmpl_id"],
    }

    product_id = fields.Many2one("product.product", string="Medicine", readonly=True)
    product_tmpl_id = fields.Many2one("product.template", string="Product", readonly=True)
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    partner_id = fields.Many2one("res.partner", string="Supplier", readonly=True)
    medicament = fields.Boolean(string="Is a medicine", readonly=True)
    dernier_achat = fields.Datetime(string="Last purchase", readonly=True)
    dernier_prix = fields.Float(string="Last price", digits="Product Price", readonly=True, aggregator=None,
                                help="Price per unit of the last confirmed order (12 months).")
    prix_moyen = fields.Float(string="Average price (12 months)", digits="Product Price", readonly=True,
                              aggregator=None)
    quantite = fields.Float(string="Bought (12 months)", digits="Product Unit", readonly=True)
    nb_commandes = fields.Integer(string="Orders (12 months)", readonly=True)
    tarif = fields.Float(string="Price list", digits="Product Price", readonly=True, aggregator=None,
                         help="Base price of the supplier's price list, per unit.")
    prix_reference = fields.Float(string="Best price of this supplier", digits="Product Price", readonly=True,
                                  aggregator=None, help="The lower of the last price and the price list.")
    meilleur_prix = fields.Float(string="Best price", digits="Product Price", readonly=True, aggregator=None,
                                 help="Lowest price per unit among all the suppliers of this medicine.")
    meilleur = fields.Boolean(string="Cheapest", readonly=True)
    ecart = fields.Float(string="Above the best (%)", digits=(16, 1), readonly=True, aggregator=None)
    prix_vente = fields.Float(string="Sale price per unit", compute="_compute_marge", digits="Product Price",
                              help="Public sale price, excluding taxes.")
    marge = fields.Float(string="Margin (%)", compute="_compute_marge", digits=(16, 1),
                         help="Margin of the sale price over the last price of this supplier (price list without "
                              "purchase).")
    marge_faible = fields.Boolean(string="Margin too low", compute="_compute_marge", search="_search_marge_faible")

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
            WITH devise AS (
                SELECT currency_id FROM res_company WHERE parent_id IS NULL ORDER BY id LIMIT 1
            ), achats AS (
                SELECT l.id AS ligne_id, l.product_id, COALESCE(p.commercial_partner_id, p.id) AS partner_id,
                       o.date_approve AS date, l.product_uom_qty AS quantite,
                       l.price_subtotal / NULLIF(o.currency_rate, 0) / l.product_uom_qty AS prix
                  FROM purchase_order_line l
                  JOIN purchase_order o ON o.id = l.order_id
                  JOIN res_partner p ON p.id = o.partner_id
                 WHERE o.state = 'purchase' AND l.display_type IS NULL AND l.product_uom_qty > 0
                   AND o.date_approve >= (now() AT TIME ZONE 'UTC') - interval '365 days'
            ), derniers AS (
                SELECT DISTINCT ON (product_id, partner_id) product_id, partner_id, date, prix
                  FROM achats ORDER BY product_id, partner_id, date DESC, ligne_id DESC
            ), cumuls AS (
                SELECT product_id, partner_id, SUM(quantite) AS quantite, COUNT(*) AS nb,
                       SUM(quantite * prix) / NULLIF(SUM(quantite), 0) AS prix_moyen
                  FROM achats GROUP BY product_id, partner_id
            ), tarifs AS (
                SELECT DISTINCT ON (pp.id, COALESCE(p.commercial_partner_id, p.id))
                       pp.id AS product_id, COALESCE(p.commercial_partner_id, p.id) AS partner_id,
                       si.price * (1 - COALESCE(si.discount, 0) / 100.0) * u_produit.factor / NULLIF(u_tarif.factor, 0)
                         / CASE WHEN si.currency_id = (SELECT currency_id FROM devise) THEN 1 ELSE COALESCE((
                               SELECT r.rate FROM res_currency_rate r
                                WHERE r.currency_id = si.currency_id AND r.name <= CURRENT_DATE AND r.rate > 0
                                ORDER BY r.name DESC, r.company_id NULLS LAST LIMIT 1), 1) END AS prix
                  FROM product_supplierinfo si
                  JOIN res_partner p ON p.id = si.partner_id
                  JOIN product_product pp ON pp.product_tmpl_id = si.product_tmpl_id
                                         AND (si.product_id IS NULL OR si.product_id = pp.id)
                  JOIN product_template pt ON pt.id = pp.product_tmpl_id
                  JOIN uom_uom u_produit ON u_produit.id = pt.uom_id
                  JOIN uom_uom u_tarif ON u_tarif.id = COALESCE(si.product_uom_id, pt.uom_id)
                 WHERE si.min_qty <= 1 AND si.price > 0
                   AND (si.date_start IS NULL OR si.date_start <= CURRENT_DATE)
                   AND (si.date_end IS NULL OR si.date_end >= CURRENT_DATE)
                 ORDER BY pp.id, COALESCE(p.commercial_partner_id, p.id), si.min_qty, si.product_id IS NULL,
                          si.sequence, si.id
            ), paires AS (
                SELECT product_id, partner_id FROM derniers
                 UNION
                SELECT product_id, partner_id FROM tarifs
            ), lignes AS (
                SELECT k.product_id, pp.product_tmpl_id, k.partner_id,
                       COALESCE(pt.chantrea_medicament, FALSE) AS medicament,
                       d.date AS dernier_achat, d.prix AS dernier_prix, c.prix_moyen, COALESCE(c.quantite, 0) AS quantite,
                       COALESCE(c.nb, 0) AS nb_commandes, t.prix AS tarif, LEAST(d.prix, t.prix) AS prix_reference
                  FROM paires k
                  JOIN product_product pp ON pp.id = k.product_id AND pp.active
                  JOIN product_template pt ON pt.id = pp.product_tmpl_id AND pt.active
                  LEFT JOIN derniers d ON d.product_id = k.product_id AND d.partner_id = k.partner_id
                  LEFT JOIN cumuls c ON c.product_id = k.product_id AND c.partner_id = k.partner_id
                  LEFT JOIN tarifs t ON t.product_id = k.product_id AND t.partner_id = k.partner_id
            )
            SELECT ROW_NUMBER() OVER (ORDER BY product_id, partner_id) AS id, lignes.*,
                   MIN(prix_reference) OVER w AS meilleur_prix,
                   prix_reference <= MIN(prix_reference) OVER w + 0.000001 AS meilleur,
                   CASE WHEN MIN(prix_reference) OVER w > 0
                        THEN (prix_reference / MIN(prix_reference) OVER w - 1) * 100 ELSE 0 END AS ecart
              FROM lignes
            WINDOW w AS (PARTITION BY product_id)
            )""")

    @api.depends("prix_reference", "dernier_prix", "tarif")
    def _compute_marge(self):
        societe = self.env.company
        seuil = societe.chantrea_achat_marge_min
        ventes = {}  # prix de vente hors taxes, une fois par médicament (plusieurs fournisseurs par médicament)
        for ligne in self:
            produit = ligne.product_id
            prix = ligne.dernier_prix or ligne.tarif
            if produit not in ventes:
                ventes[produit] = produit._chantrea_prix_vente_ht(societe) if produit else 0.0
            vente = ventes[produit]
            if vente <= 0 or prix <= 0:
                ligne.prix_vente, ligne.marge, ligne.marge_faible = vente, 0.0, False
                continue
            marge = (vente - prix) / vente * 100.0  # même calcul que product._chantrea_marge (D78)
            ligne.prix_vente, ligne.marge, ligne.marge_faible = vente, marge, marge < seuil - 1e-9 or prix >= vente

    def _search_marge_faible(self, operator, value):
        """D78 : médicaments dont le dernier prix d'achat d'un fournisseur laisse une marge sous le seuil."""
        if operator not in ("=", "!=") or not isinstance(value, bool):
            return NotImplemented
        self.invalidate_model(["prix_vente", "marge", "marge_faible"])  # le seuil a pu changer
        faibles = self.search([]).filtered("marge_faible").ids
        return Domain("id", "in" if (operator == "=") == value else "not in", faibles)
