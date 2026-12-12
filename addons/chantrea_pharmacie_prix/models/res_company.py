from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # Prix de vente (lot 27) : réglages de la société mère, recopiés sur les branches (pharmacies).
    chantrea_prix_coefficient = fields.Float(
        string="Default price coefficient", default=0.0, digits=(6, 3),
        help="Sale price = reference cost × coefficient, when neither the medicine, its therapeutic class nor its "
             "product category has one. 0: no computed price for these products.")
    chantrea_prix_arrondi = fields.Float(
        string="Default price rounding", default=0.05, digits="Product Price",
        help="Computed prices are rounded up to a multiple of this amount (e.g. 0.05 $), unless the class or the "
             "category has its own rounding.")
    chantrea_prix_seuil = fields.Float(
        string="Price change to validate above (%)", default=3.0, digits=(5, 1),
        help="A new computed price is proposed to a pharmacies manager when it differs from the current sale "
             "price by more than this percentage.")

    _check_chantrea_prix = models.Constraint(
        "CHECK(chantrea_prix_coefficient >= 0 AND chantrea_prix_arrondi >= 0 AND chantrea_prix_seuil >= 0)",
        "Sale price settings cannot be negative.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + [
            "chantrea_prix_coefficient", "chantrea_prix_arrondi", "chantrea_prix_seuil",
        ]
