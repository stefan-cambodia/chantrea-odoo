from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie.models.posologie import CHAMPS_POSOLOGIE


class ProductTemplate(models.Model):
    _inherit = "product.template"

    # Clés comparées aux allergies du patient par la caisse : classe thérapeutique et ses parentes, DCI.
    chantrea_cles_allergie = fields.Json(string="Allergy keys (till)", compute="_compute_chantrea_cles_allergie")

    @api.depends("chantrea_classe_id", "chantrea_dci")
    def _compute_chantrea_cles_allergie(self):
        for produit in self:
            classes, classe = [], produit.chantrea_classe_id
            while classe:
                classes.append(classe.id)
                classe = classe.parent_id
            dci = (produit.chantrea_dci or "").casefold().strip()
            produit.chantrea_cles_allergie = {"classes": classes, "dci": dci} if (classes or dci) else False

    @api.model
    def _load_pos_data_fields(self, config_id):
        return super()._load_pos_data_fields(config_id) + [
            "chantrea_medicament", "chantrea_delivrance", "chantrea_etat_visa", "chantrea_dci", "chantrea_dosage",
            "uom_ids", "chantrea_cles_allergie", "chantrea_cle_generique", "chantrea_age_min", "chantrea_grossesse",
            "chantrea_allaitement", *CHAMPS_POSOLOGIE,
        ]
