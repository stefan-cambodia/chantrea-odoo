from odoo import api, fields, models
from odoo.exceptions import UserError


class ChantreaTransfertPharmacie(models.TransientModel):
    """Demande de stock à une autre pharmacie : réapprovisionnement natif d'Odoo (bon de livraison
    chez la pharmacie source, qui choisit les lots en FEFO ; réception chez la destination)."""
    _name = "chantrea.transfert.pharmacie"
    _description = "Transfer between pharmacies"

    destination_id = fields.Many2one("chantrea.pharmacie", string="To pharmacy", required=True)
    source_id = fields.Many2one("chantrea.pharmacie", string="From pharmacy", required=True,
                                domain="[('id', '!=', destination_id)]")
    ligne_ids = fields.One2many("chantrea.transfert.pharmacie.ligne", "transfert_id", string="Medicines")

    @api.constrains("source_id", "destination_id")
    def _check_pharmacies(self):
        for transfert in self:
            if transfert.source_id == transfert.destination_id:
                raise UserError(self.env._("Choose two different pharmacies."))

    def action_demander(self):
        self.ensure_one()
        if not self.ligne_ids.filtered(lambda l: l.quantite > 0):
            raise UserError(self.env._("Add at least one medicine with a quantity."))
        # Le stock est demandé pour une pharmacie de l'utilisateur (la suite est faite par le système).
        self.destination_id.check_access("read")
        destination, source = self.destination_id.sudo(), self.source_id.sudo()
        route = destination._route_depuis(source)
        origine = f"{source.code} → {destination.code}"
        Regle = self.env["stock.rule"].sudo().with_context(
            allowed_company_ids=(destination.company_id | source.company_id).ids)
        Regle.run([
            Regle.Procurement(
                ligne.product_id, ligne.quantite, ligne.product_id.uom_id, destination.warehouse_id.lot_stock_id,
                origine, origine, destination.company_id,
                {"warehouse_id": destination.warehouse_id, "route_ids": route, "date_planned": fields.Datetime.now()},
            )
            for ligne in self.ligne_ids.filtered(lambda l: l.quantite > 0)
        ])
        transferts = self.env["stock.picking"].sudo().search([("origin", "=", origine), ("state", "not in", ("done", "cancel"))])
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Transfer %s", origine),
            "res_model": "stock.picking",
            "view_mode": "list,form",
            "domain": [("id", "in", transferts.ids)],
        }


class ChantreaTransfertPharmacieLigne(models.TransientModel):
    _name = "chantrea.transfert.pharmacie.ligne"
    _description = "Transfer between pharmacies: line"

    transfert_id = fields.Many2one("chantrea.transfert.pharmacie", string="Transfer", required=True,
                                   ondelete="cascade")
    product_id = fields.Many2one("product.product", string="Medicine", required=True,
                                 domain="[('is_storable', '=', True)]")
    quantite = fields.Float(string="Quantity", digits="Product Unit", default=1.0,
                            help="In the unit of the medicine (tablets, capsules…).")
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    disponible_source = fields.Float(string="Available at the source", compute="_compute_disponible_source",
                                     digits="Product Unit")

    @api.depends("product_id", "transfert_id.source_id")
    def _compute_disponible_source(self):
        for ligne in self:
            entrepot = ligne.transfert_id.source_id.sudo().warehouse_id
            ligne.disponible_source = ligne.product_id.sudo().with_context(
                warehouse_id=entrepot.id).free_qty if entrepot and ligne.product_id else 0.0
