from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError

from odoo.addons.chantrea_pharmacie.models.outils import verifier_pharmacie_accessible

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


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
    # Saisi à la main avant le lot 34 ; depuis, le chat est lié au compte de l'utilisateur par le bot (D152). Gardé
    # jusqu'au premier lien, jamais saisi ni lu à la main.
    telegram_chat_id = fields.Char(
        string="Telegram chat (entered by hand)", copy=False, groups="base.group_system",
        help="Number of the user's chat with the pharmacy bot, entered before the « Link Telegram » button.")
    telegram_lie = fields.Boolean(string="Telegram", compute="_compute_telegram_lie",
                                  help="The user linked their Telegram to the pharmacy bot: alerts also go there.")
    resume = fields.Boolean(string="Daily summary", default=True)
    immediat = fields.Boolean(string="Instant alerts", default=True)

    _unique = models.Constraint("UNIQUE(pharmacie_id, user_id)", "This user is already a recipient for this pharmacy.")

    @api.depends("user_id.chantrea_telegram_chat_id", "telegram_chat_id")
    def _compute_telegram_lie(self):
        for ligne in self:
            ligne.telegram_lie = bool(ligne._chat_telegram())

    def _chat_telegram(self):
        """Chat lié au compte par le bot (D152), sinon celui saisi avant le lot 34."""
        self.ensure_one()
        ligne = self.sudo()
        return ligne.user_id.chantrea_telegram_chat_id or ligne.telegram_chat_id or False

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            verifier_pharmacie_accessible(self, vals)
            if vals.get("telegram_chat_id") and not self.env.su:
                raise AccessError(self.env._("Use « Link Telegram »: a Telegram chat is no longer entered by hand."))
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("telegram_chat_id") and not self.env.su:
            raise AccessError(self.env._("Use « Link Telegram »: a Telegram chat is no longer entered by hand."))
        # Odoo ne revérifie pas les règles après une écriture : une ligne « déplacée » vers une autre pharmacie
        # envoyait son résumé à l'auteur (audit du lot 31).
        verifier_pharmacie_accessible(self, vals)
        return super().write(vals)

    def _peut_recevoir(self):
        """Le destinataire reçoit encore : utilisateur actif, interne, pharmacien ou manager, qui a la pharmacie. Revu
        à chaque envoi (audit du lot 31 : un employé archivé ou parti gardait le résumé sur son Telegram)."""
        self.ensure_one()
        utilisateur = self.sudo().user_id
        return bool(utilisateur.active and not utilisateur.share and utilisateur.has_group(PHARMACIENS)
                    and self.sudo().pharmacie_id.company_id in utilisateur.company_ids)

    @api.constrains("user_id", "pharmacie_id")
    def _controler_utilisateur(self):
        for ligne in self:
            if not ligne._peut_recevoir():
                raise ValidationError(self.env._(
                    "%(user)s cannot receive the alerts of %(pharmacy)s: only an active pharmacist or manager of this "
                    "pharmacy can.", user=ligne.sudo().user_id.name, pharmacy=ligne.sudo().pharmacie_id.name))

    @api.constrains("telegram_chat_id")
    def _controler_chat(self):
        for ligne in self:
            if ligne.telegram_chat_id and not ligne.telegram_chat_id.strip().lstrip("-").isdigit():
                raise ValidationError(self.env._("A Telegram chat is a number."))
