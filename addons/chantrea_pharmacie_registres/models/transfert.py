from odoo import api, fields, models


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    # Réapprovisionnement natif entre entrepôts (« Resupply From ») : une route par pharmacie
    # source, livraison chez elle puis réception ici, par le transit inter-sociétés.
    approvisionnee_par_ids = fields.Many2many(
        "chantrea.pharmacie", string="Resupplied by", compute="_compute_approvisionnee_par_ids",
        inverse="_inverse_approvisionnee_par_ids",
        help="Pharmacies that can send stock to this one (transfers, reordering rules).")

    @api.depends("warehouse_id.resupply_wh_ids")
    def _compute_approvisionnee_par_ids(self):
        for pharmacie in self:
            entrepots = pharmacie.sudo().warehouse_id.resupply_wh_ids
            pharmacie.approvisionnee_par_ids = self.sudo().search([("warehouse_id", "in", entrepots.ids)]).with_env(self.env)

    def _inverse_approvisionnee_par_ids(self):
        for pharmacie in self:
            sources = pharmacie.approvisionnee_par_ids - pharmacie
            societes = (pharmacie.company_id | sources.company_id).ids
            pharmacie.warehouse_id.sudo().with_context(allowed_company_ids=societes).resupply_wh_ids = sources.sudo().warehouse_id

    def _route_depuis(self, source):
        """Route de réapprovisionnement de cette pharmacie depuis la pharmacie source (créée au besoin)."""
        self.ensure_one()
        if source not in self.approvisionnee_par_ids:
            self.approvisionnee_par_ids |= source
        return self.sudo().warehouse_id.resupply_route_ids.filtered(
            lambda route: route.supplier_wh_id == source.sudo().warehouse_id)[:1]

    def action_demander_transfert(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Request stock from another pharmacy"),
            "res_model": "chantrea.transfert.pharmacie",
            "view_mode": "form",
            "target": "new",
            "context": {"default_destination_id": self.id},
        }
