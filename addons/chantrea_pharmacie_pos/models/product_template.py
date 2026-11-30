from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def _load_pos_data_fields(self, config_id):
        return super()._load_pos_data_fields(config_id) + [
            "chantrea_medicament", "chantrea_delivrance", "chantrea_etat_visa", "chantrea_dci", "chantrea_dosage",
            "uom_ids",
        ]
