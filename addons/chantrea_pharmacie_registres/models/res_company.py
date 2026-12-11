from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # Péremptions : réglages de la société mère, recopiés sur les branches (pharmacies).
    chantrea_peremption_seuil_1 = fields.Integer(
        string="First expiry alert (days)", default=90,
        help="The responsible pharmacist is reminded when a lot in stock expires within this many days. 0: no alert.")
    chantrea_peremption_seuil_2 = fields.Integer(
        string="Second expiry alert (days)", default=30,
        help="Second reminder, closer to the expiry date. 0: no second alert.")
    chantrea_quarantaine_auto = fields.Boolean(
        string="Expired lots to quarantine automatically",
        help="Every day, expired lots are moved from the stock of the pharmacy to its quarantine location.")

    # Réapprovisionnement d'après les ventes (lot 7).
    chantrea_reappro_delai = fields.Integer(
        string="Supplier lead time (days)", default=7,
        help="Days between an order and its reception: the minimum stock covers sales during this time.")
    chantrea_reappro_couverture = fields.Integer(
        string="Stock to keep (days of sales)", default=30,
        help="Above the minimum, an order brings the stock up to this many days of sales.")

    # Réception fournisseur (lot 8, D46).
    chantrea_reception_duree_min = fields.Integer(
        string="Minimum shelf life at reception (days)", default=180,
        help="A lot received from a supplier that expires within this many days needs a pharmacist's approval. "
             "0: no check.")

    # Comptages du stock (lot 9, D51).
    chantrea_inventaire_seuil = fields.Float(
        string="Stock count: variance value to approve", default=20.0, digits="Product Price",
        help="A stock count whose variances (shortages and surpluses added up, at cost) are worth more than "
             "this needs the approval of a pharmacies manager. A variance on a narcotic always needs it. "
             "0: no threshold.")

    # Comptage tournant (D53) : jours entre deux comptages d'un produit selon sa classe ABC.
    chantrea_inventaire_frequence_a = fields.Integer(
        string="Stock count: class A every (days)", default=30,
        help="Products that make 80 % of the value sold in 90 days. 0: not counted by the rolling count.")
    chantrea_inventaire_frequence_b = fields.Integer(
        string="Stock count: class B every (days)", default=90,
        help="Products that make the next 15 % of the value sold. 0: not counted by the rolling count.")
    chantrea_inventaire_frequence_c = fields.Integer(
        string="Stock count: class C every (days)", default=180,
        help="The other products, sold or not. 0: not counted by the rolling count.")
    # Dépôts en banque (D62).
    chantrea_depots_depuis = fields.Date(
        string="Cash to deposit counted from", default=fields.Date.context_today,
        help="Closings and bank deposits before this date are ignored (start of the follow-up).")
    chantrea_depot_seuil = fields.Float(
        string="Remind to deposit above", default=500.0, digits=(12, 2),
        help="Each day, the responsible pharmacist is reminded to deposit the cash above this value (in dollars). "
             "0: no reminder.")
    chantrea_inventaire_produits_par_feuille = fields.Integer(
        string="Stock count: products per sheet", default=30,
        help="A count of the products due for counting takes this many products, the most overdue first. "
             "0: all the products due.")

    # Équilibrage du stock entre pharmacies (lot 26, D126).
    chantrea_equilibrage_garde = fields.Integer(
        string="Stock balancing: days of sales kept", default=30,
        help="A pharmacy sends only the stock above this many days of its expected sales (dormant stock: all).")
    chantrea_equilibrage_seuil = fields.Float(
        string="Stock balancing: minimum value", default=20.0, digits=(12, 2),
        help="A transfer between two pharmacies is proposed only if it is worth at least this, at cost.")

    _check_chantrea_seuils = models.Constraint(
        "CHECK(chantrea_peremption_seuil_1 >= 0 AND chantrea_peremption_seuil_2 >= 0)",
        "Expiry alerts cannot be negative.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_peremption_seuil_1", "chantrea_peremption_seuil_2", "chantrea_quarantaine_auto",
            "chantrea_reappro_delai", "chantrea_reappro_couverture", "chantrea_reception_duree_min",
            "chantrea_inventaire_seuil", "chantrea_inventaire_frequence_a", "chantrea_inventaire_frequence_b",
            "chantrea_inventaire_frequence_c", "chantrea_inventaire_produits_par_feuille",
            "chantrea_depots_depuis", "chantrea_depot_seuil",
            "chantrea_equilibrage_garde", "chantrea_equilibrage_seuil",
        ]
