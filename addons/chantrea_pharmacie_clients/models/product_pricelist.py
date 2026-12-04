from odoo import api, fields, models


class ProductPricelist(models.Model):
    _inherit = "product.pricelist"

    chantrea_tarif_pro = fields.Boolean(
        string="Professional pricelist",
        help="Loaded by the pharmacy tills and applied when a professional customer who has it (Sales & Purchase "
             "tab of the customer, Professional pricelist) is chosen. Not offered to other customers.")

    @api.model
    def _load_pos_data_fields(self, config):
        champs = super()._load_pos_data_fields(config)
        return champs + ["chantrea_tarif_pro"] if champs else champs
