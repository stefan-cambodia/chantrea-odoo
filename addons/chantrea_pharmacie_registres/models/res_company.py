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

    _check_chantrea_seuils = models.Constraint(
        "CHECK(chantrea_peremption_seuil_1 >= 0 AND chantrea_peremption_seuil_2 >= 0)",
        "Expiry alerts cannot be negative.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_peremption_seuil_1", "chantrea_peremption_seuil_2", "chantrea_quarantaine_auto",
            "chantrea_reappro_delai", "chantrea_reappro_couverture", "chantrea_reception_duree_min",
            "chantrea_inventaire_seuil",
        ]
