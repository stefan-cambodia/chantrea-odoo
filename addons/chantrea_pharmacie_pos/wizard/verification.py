"""« Mark as checked » : une ou plusieurs ventes à vérifier, une conclusion et un commentaire (lot 25, D120)."""
from odoo import fields, models

from ..models.pos_order import CONCLUSIONS


class ChantreaVerificationVente(models.TransientModel):
    _name = "chantrea.verification.vente"
    _description = "Mark sales as checked"

    order_ids = fields.Many2many("pos.order", string="Sales", required=True)
    nombre = fields.Integer(string="Number of sales", compute="_compute_nombre")
    conclusion = fields.Selection(CONCLUSIONS, string="Conclusion", required=True, default="justifiee",
                                  help="Justified: the sale was right (emergency, known patient…). Corrected: the "
                                       "error was put right (stock, refund, prescription added…). Reported: "
                                       "passed on to the manager or the authorities.")
    note = fields.Text(string="Comment")

    def _compute_nombre(self):
        for assistant in self:
            assistant.nombre = len(assistant.order_ids)

    def action_valider(self):
        self.ensure_one()
        self.order_ids._chantrea_marquer_verifiees(self.conclusion, self.note)
        return {"type": "ir.actions.act_window_close"}
