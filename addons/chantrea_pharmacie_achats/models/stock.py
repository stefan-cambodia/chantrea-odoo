"""Réceptions des achats groupés (D76) : répartition entre pharmacies, valorisation au prix d'achat.
Retours au fournisseur (D79) : avoir attendu à la validation."""
from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur


class StockMove(models.Model):
    _inherit = "stock.move"

    chantrea_prix_achat = fields.Float(
        string="Grouped purchase price", digits="Product Price", copy=False,
        help="Arrival in a pharmacy of its share of a grouped purchase: valued at this purchase price per unit "
             "(currency of the company), not at the cost of the pharmacy.")

    # Posé par la répartition d'un achat groupé (sudo) ; jamais à la main : il fixe la valeur du stock.
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, ("chantrea_prix_achat",))
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, ("chantrea_prix_achat",))
        return super().write(vals)

    def _get_value_from_quotation(self, quantity, at_date=None):
        if self.purchase_line_id or not self.chantrea_prix_achat:
            return super()._get_value_from_quotation(quantity, at_date)
        quantite = min(quantity, self.product_uom._compute_quantity(self.quantity, self.product_id.uom_id))
        valeur = self.chantrea_prix_achat * quantite
        return {
            "value": valeur,
            "quantity": quantite,
            "description": self.env._("%(value)s for %(quantity)s %(unit)s at the price of the grouped purchase",
                                      value=self.company_currency_id.format(valeur), quantity=quantite,
                                      unit=self.product_id.uom_id.name),
        }


class StockPicking(models.Model):
    _inherit = "stock.picking"

    def _action_done(self):
        resultat = super()._action_done()
        for reception in self.filtered(lambda p: p.state == "done" and p.picking_type_code == "incoming"):
            achat = reception.sudo().purchase_id.chantrea_achat_groupe_id
            if achat:
                achat._chantrea_apres_reception(reception.sudo())
        Avoir = self.env["chantrea.avoir.fournisseur"]
        for retour in self.filtered(lambda p: p.state == "done" and p.picking_type_code == "outgoing"
                                    and p.location_dest_id.usage == "supplier"):
            Avoir._creer_depuis_retour(retour.sudo())
        return resultat
