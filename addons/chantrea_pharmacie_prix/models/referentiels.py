"""Coefficient et pas d'arrondi par classe thérapeutique et par catégorie de produits (lot 27, D128, D129).
0 : repris de la classe ou de la catégorie parente, puis du réglage de la société."""
from odoo import api, fields, models
from odoo.exceptions import AccessError

MANAGERS = "chantrea_pharmacie.groupe_manager"
CHAMPS_POLITIQUE = ("chantrea_prix_coefficient", "chantrea_prix_arrondi")


def verifier_manager(enregistrements, valeurs):
    """La politique de prix (coefficients, arrondis, prix manuel) se règle par un manager des pharmacies, même sans
    droit d'écriture sur les produits ou les classes : renvoie les enregistrements à écrire (en sudo quand l'écriture
    ne touche que la politique de prix)."""
    env = enregistrements.env
    politique = set(CHAMPS_POLITIQUE + ("chantrea_prix_manuel",))
    if env.su or not (set(valeurs) & politique):
        return enregistrements
    if not env.user.has_group(MANAGERS):
        raise AccessError(env._("Only a pharmacies manager sets the price policy (coefficients, rounding)."))
    return enregistrements.sudo() if set(valeurs) <= politique else enregistrements


def verifier_manager_creation(modele, vals_list):
    """Un produit ou une catégorie créés avec un coefficient, un arrondi ou un prix manuel : par un manager seulement
    (audit du lot 31, R14). Les valeurs vides envoyées par un formulaire ne comptent pas."""
    politique = CHAMPS_POLITIQUE + ("chantrea_prix_manuel",)
    if not modele.env.su and any(vals.get(champ) for vals in vals_list for champ in politique) \
            and not modele.env.user.has_group(MANAGERS):
        raise AccessError(modele.env._("Only a pharmacies manager sets the price policy (coefficients, rounding)."))


class ChantreaPharmacieClasse(models.Model):
    _inherit = "chantrea.pharmacie.classe"

    chantrea_prix_coefficient = fields.Float(
        string="Price coefficient", digits=(6, 3),
        help="Sale price of the medicines of this class = reference cost × coefficient. 0: the parent class's.")
    chantrea_prix_arrondi = fields.Float(
        string="Price rounding", digits="Product Price",
        help="Computed prices rounded up to a multiple of this amount. 0: the parent class's.")

    _chantrea_prix_positifs = models.Constraint(
        "CHECK(chantrea_prix_coefficient >= 0 AND chantrea_prix_arrondi >= 0)",
        "A price coefficient or rounding cannot be negative.")

    def write(self, vals):
        return super(ChantreaPharmacieClasse, verifier_manager(self, vals)).write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            verifier_manager(self, vals)
        return super().create(vals_list)


class ProductCategory(models.Model):
    _inherit = "product.category"

    chantrea_prix_coefficient = fields.Float(
        string="Price coefficient", digits=(6, 3),
        help="Sale price of the products of this category (medicines without a class coefficient included) = "
             "reference cost × coefficient. 0: the parent category's.")
    chantrea_prix_arrondi = fields.Float(
        string="Price rounding", digits="Product Price",
        help="Computed prices rounded up to a multiple of this amount. 0: the parent category's.")

    _chantrea_prix_positifs = models.Constraint(
        "CHECK(chantrea_prix_coefficient >= 0 AND chantrea_prix_arrondi >= 0)",
        "A price coefficient or rounding cannot be negative.")

    def write(self, vals):
        return super(ProductCategory, verifier_manager(self, vals)).write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        verifier_manager_creation(self, vals_list)
        return super().create(vals_list)
