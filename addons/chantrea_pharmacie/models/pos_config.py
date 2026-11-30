from odoo import api, fields, models
from odoo.exceptions import ValidationError


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Une branche = une pharmacie : la pharmacie d'une caisse découle de sa société, sans saisie
    # possible d'une mauvaise pharmacie (docs/pharmacy/DECISIONS.md, D23).
    chantrea_pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", compute="_compute_chantrea_pharmacie_id", store=True,
        index=True, help="Pharmacy of the branch this till belongs to.")

    @api.depends("company_id")
    def _compute_chantrea_pharmacie_id(self):
        pharmacies = self.env["chantrea.pharmacie"].sudo().with_context(active_test=False).search(
            [("company_id", "in", self.company_id.ids)])
        par_societe = {pharmacie.company_id.id: pharmacie.id for pharmacie in pharmacies}
        for config in self:
            config.chantrea_pharmacie_id = par_societe.get(config.company_id.id, False)

    @api.constrains("chantrea_pharmacie_id", "picking_type_id")
    def _check_chantrea_entrepot(self):
        for config in self.filtered("chantrea_pharmacie_id"):
            entrepot = config.chantrea_pharmacie_id.sudo().warehouse_id
            if config.picking_type_id.warehouse_id != entrepot:
                raise ValidationError(self.env._(
                    "The till %(till)s must sell from the warehouse of %(pharmacy)s (%(warehouse)s).",
                    till=config.name, pharmacy=config.chantrea_pharmacie_id.name, warehouse=entrepot.name))
