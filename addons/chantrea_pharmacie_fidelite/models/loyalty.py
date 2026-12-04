"""Fidélité hors médicaments (D70), quel que soit le programme : un médicament ne rapporte pas de points,
n'est pas remisé par une récompense et n'est jamais offert."""
from odoo import api, models
from odoo.exceptions import ValidationError
from odoo.fields import Domain

HORS_MEDICAMENTS = Domain("product_tmpl_id.chantrea_medicament", "=", False)


class LoyaltyRule(models.Model):
    _inherit = "loyalty.rule"

    def _get_valid_product_domain(self):
        return super()._get_valid_product_domain() & HORS_MEDICAMENTS

    def _compute_valid_product_ids(self):
        super()._compute_valid_product_ids()
        # « Tous les produits » : la caisse compterait aussi les médicaments ; liste explicite hors médicaments.
        tous = self.filtered("any_product")
        if tous:
            tous.valid_product_ids = self.env["product.product"].search(
                Domain("available_in_pos", "=", True) & HORS_MEDICAMENTS, order="id")
            tous.any_product = False


class LoyaltyReward(models.Model):
    _inherit = "loyalty.reward"

    def _get_discount_product_domain(self):
        domaine = super()._get_discount_product_domain()
        # Domaine envoyé à la caisse : elle l'évalue sur les données brutes du produit, sans chemin vers le
        # modèle de produit ; elle écarte elle-même les lignes de médicaments (isDiscountable).
        return domaine if self.env.context.get("chantrea_domaine_caisse") else domaine & HORS_MEDICAMENTS

    def _compute_reward_product_domain(self):
        super(LoyaltyReward, self.with_context(chantrea_domaine_caisse=True))._compute_reward_product_domain()

    @api.constrains("reward_product_id", "reward_product_tag_id", "reward_type")
    def _check_chantrea_pas_de_medicament(self):
        for recompense in self.filtered(lambda r: r.reward_type == "product"):
            produits = recompense.reward_product_id | recompense.reward_product_tag_id.product_ids
            if produits.filtered("chantrea_medicament"):
                raise ValidationError(self.env._("A medicine cannot be given as a loyalty reward (%s).",
                                                 ", ".join(produits.filtered("chantrea_medicament").mapped("name"))))
