"""Acceptation des prix d'achat qui laissent une marge trop faible, à la confirmation (D78)."""
import logging

from odoo import fields, models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class ChantreaConfirmationPrix(models.TransientModel):
    _name = "chantrea.confirmation.prix"
    _description = "Accept the purchase prices"

    order_id = fields.Many2one("purchase.order", string="Purchase order", required=True, readonly=True)
    ligne_ids = fields.Many2many("purchase.order.line", string="Lines with a low margin", readonly=True)
    accepte = fields.Boolean(string="I accept these purchase prices")

    def action_confirmer(self):
        self.ensure_one()
        if not self.accepte:
            raise UserError(self.env._("Tick the box to accept these purchase prices, or change them."))
        commande = self.order_id
        commande._chantrea_verifier_manager()
        lignes = commande.order_line.filtered("chantrea_alerte_marge")
        commande.write({"chantrea_prix_acceptes_par": self.env.user.id,
                        "chantrea_prix_acceptes_le": fields.Datetime.now()})
        commande.message_post(body=self.env._(
            "Purchase prices accepted by %(user)s despite a low margin: %(lines)s", user=self.env.user.name,
            lines="; ".join(f"{l.product_id.display_name} ({l.chantrea_marge:.1f} %)" for l in lignes)))
        _logger.info("Commande %s : prix acceptés par %s malgré une marge faible (%d lignes).", commande.name,
                     self.env.user.login, len(lignes))
        return commande.with_context(chantrea_prix_acceptes=True).button_confirm()
