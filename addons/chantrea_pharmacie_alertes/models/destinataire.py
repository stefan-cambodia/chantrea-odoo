from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ChantreaAlerteDestinataire(models.Model):
    """Qui reçoit quoi pour une pharmacie (D116). Rien n'est envoyé à qui n'est pas listé ici."""
    _name = "chantrea.alerte.destinataire"
    _description = "Alert recipient"
    _order = "pharmacie_id, id"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    user_id = fields.Many2one("res.users", string="User", required=True, ondelete="cascade",
                              domain="[('share', '=', False)]")
    par_courriel = fields.Boolean(string="By email", default=True)
    telegram_chat_id = fields.Char(
        string="Telegram chat", copy=False,
        help="Number of the user's chat with the pharmacy bot (the bot of remote orders). Empty: no Telegram.")
    resume = fields.Boolean(string="Daily summary", default=True)
    immediat = fields.Boolean(string="Instant alerts", default=True)

    _unique = models.Constraint("UNIQUE(pharmacie_id, user_id)", "This user is already a recipient for this pharmacy.")

    @api.constrains("telegram_chat_id")
    def _controler_chat(self):
        for ligne in self:
            if ligne.telegram_chat_id and not ligne.telegram_chat_id.strip().lstrip("-").isdigit():
                raise ValidationError(self.env._("A Telegram chat is a number."))
