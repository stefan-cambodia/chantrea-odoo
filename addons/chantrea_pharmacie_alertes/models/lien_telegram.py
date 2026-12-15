"""Compte du personnel lié au bot Telegram des pharmacies (lot 34, D152).

« Link Telegram » (préférences de l'utilisateur, ou ligne de destinataire pour un manager, qui envoie le lien à la
personne) : lien t.me vers le bot commun avec un code aléatoire, valable 15 minutes et à usage unique, gardé haché.
Le bot (relevé chaque minute, D96) reçoit « /start lien_<code> », enregistre le chat sur l'utilisateur et répond
dans sa langue ; « /stop » délie. Le numéro de chat n'est plus saisi ni lu à la main ; un numéro saisi avant reste
utilisé jusqu'au premier lien. Un patient qui écrit au bot n'est jamais lié à un compte du personnel : seul un code
valable lie un chat."""
import hashlib
import secrets
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import ClientTelegram, ErreurTelegram

DUREE_LIEN = timedelta(minutes=15)
PREFIXE = "lien_"
PARAM_NOM_BOT = "chantrea_pharmacie_alertes.nom_bot"
MANAGERS = "chantrea_pharmacie.groupe_manager"
PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


def empreinte(code):
    return hashlib.sha256(code.encode()).hexdigest()


def textes_lien(env):
    _ = env._
    return {
        "lie": _("Linked to %(user)s: the pharmacy alerts will come here. Send /stop to stop them."),
        "expire": _("This link is no longer valid: ask for a new one in Odoo (Preferences › Link Telegram)."),
        "delie": _("Unlinked: the pharmacy alerts will no longer come here."),
    }


class ResUsers(models.Model):
    _inherit = "res.users"

    chantrea_telegram_chat_id = fields.Char(string="Telegram chat (alerts)", copy=False, groups="base.group_system")
    chantrea_telegram_code = fields.Char(string="Telegram link code (hashed)", copy=False, groups="base.group_system")
    chantrea_telegram_code_expire = fields.Datetime(string="Telegram link valid until", copy=False,
                                                    groups="base.group_system")
    chantrea_telegram_lie = fields.Boolean(string="Telegram linked", compute="_compute_chantrea_telegram_lie",
                                           help="The pharmacy bot sends this user's alerts on Telegram.")

    @property
    def SELF_READABLE_FIELDS(self):
        return super().SELF_READABLE_FIELDS + ["chantrea_telegram_lie"]

    @api.depends("chantrea_telegram_chat_id")
    def _compute_chantrea_telegram_lie(self):
        for utilisateur in self:
            utilisateur.chantrea_telegram_lie = bool(utilisateur.sudo().chantrea_telegram_chat_id)

    def action_chantrea_lier_telegram(self):
        """Lien à usage unique : pour soi-même (préférences), ou par un manager pour un destinataire de ses
        pharmacies (lignes de destinataires)."""
        self.ensure_one()
        if self != self.env.user:
            raise AccessError(self.env._("Link your own Telegram from your preferences."))
        if not self.env.user.has_group(PHARMACIENS):
            raise AccessError(self.env._("Only pharmacists and managers receive the pharmacy alerts."))
        return self._chantrea_lien_telegram()

    def _chantrea_lien_telegram(self):
        self.ensure_one()
        client = ClientTelegram(self.env)
        if not client.actif:
            raise UserError(self.env._("Set up the pharmacy bot first (Settings › Remote orders › Telegram)."))
        parametres = self.env["ir.config_parameter"].sudo()
        nom_bot = parametres.get_param(PARAM_NOM_BOT)
        if not nom_bot:
            try:
                nom_bot = (client._appel("getMe") or {}).get("username")
            except ErreurTelegram as erreur:
                raise UserError(self.env._("Telegram cannot be reached: try again later. (%s)", erreur)) from None
            if not nom_bot:
                raise UserError(self.env._("Telegram did not give the bot's name: try again later."))
            parametres.set_param(PARAM_NOM_BOT, nom_bot)
        code = secrets.token_urlsafe(24)
        self.sudo().write({"chantrea_telegram_code": empreinte(code),
                           "chantrea_telegram_code_expire": fields.Datetime.now() + DUREE_LIEN})
        # Créé par le serveur (sudo garde l'utilisateur comme auteur) : lu par lui seul (audit du lot 36, S117).
        assistant = self.env["chantrea.telegram.lien"].sudo().create({
            "user_id": self.id, "lien": f"https://t.me/{nom_bot}?start={PREFIXE}{code}"})
        return {
            "type": "ir.actions.act_window", "res_model": "chantrea.telegram.lien", "res_id": assistant.id,
            "view_mode": "form", "target": "new", "name": self.env._("Link Telegram"),
        }

    @api.model
    def _chantrea_lier_chat(self, code, chat_id):
        """Appelé par le bot : rend l'utilisateur lié, ou un utilisateur vide si le code n'est pas (ou plus) valable."""
        utilisateurs = self.sudo().with_context(active_test=False)
        utilisateur = utilisateurs.search([("chantrea_telegram_code", "=", empreinte(code)),
                                           ("chantrea_telegram_code_expire", ">", fields.Datetime.now())], limit=1)
        if not utilisateur or not utilisateur.active:
            return utilisateurs.browse()
        # Un chat pour un seul compte : lié ailleurs avant, il ne l'est plus.
        utilisateurs.search([("chantrea_telegram_chat_id", "=", chat_id), ("id", "!=", utilisateur.id)]).write(
            {"chantrea_telegram_chat_id": False})
        utilisateur.write({"chantrea_telegram_chat_id": chat_id, "chantrea_telegram_code": False,
                           "chantrea_telegram_code_expire": False})
        # Le numéro saisi à la main avant le lot 34 ne sert plus.
        self.env["chantrea.alerte.destinataire"].sudo().search(
            [("user_id", "=", utilisateur.id), ("telegram_chat_id", "!=", False)]).write({"telegram_chat_id": False})
        # Avis à la personne : un lien préparé par un manager et ouvert sur un autre téléphone ne passe pas inaperçu.
        avis = utilisateur.with_context(lang=utilisateur.lang or "en_US").env._(
            "Your Odoo account was linked to a Telegram chat: the pharmacy alerts go there. If it was not you, press "
            "« Unlink Telegram » in your preferences.")
        self.env["mail.thread"].sudo().message_notify(
            partner_ids=utilisateur.partner_id.ids, body=avis, subject=avis.split(":")[0])
        return utilisateur

    def action_chantrea_delier_telegram(self):
        self.ensure_one()
        if self != self.env.user:
            raise AccessError(self.env._("Link your own Telegram from your preferences."))
        self.sudo().write({"chantrea_telegram_chat_id": False, "chantrea_telegram_code": False,
                           "chantrea_telegram_code_expire": False})
        return True


class ChantreaTelegramLien(models.TransientModel):
    _name = "chantrea.telegram.lien"
    _description = "Link Telegram"

    user_id = fields.Many2one("res.users", string="User", readonly=True)
    lien = fields.Char(string="Link", readonly=True)


class ChantreaAlerteDestinataire(models.Model):
    _inherit = "chantrea.alerte.destinataire"

    def action_lier_telegram(self):
        """Lien pour la personne de cette ligne, préparé par un manager qui peut modifier la ligne."""
        self.ensure_one()
        self.check_access("write")
        if self.user_id != self.env.user:
            if not self.env.user.has_group(MANAGERS):
                raise AccessError(self.env._("Only a manager prepares the Telegram link of someone else."))
            # Le chat est celui du compte : il reçoit les alertes de toutes ses lignes. Un manager qui ouvrait le
            # lien sur son téléphone recevait celles des pharmacies qu'il ne gère pas (audit du lot 36, S118).
            lignes = self.sudo().with_context(active_test=False).search([("user_id", "=", self.user_id.id)])
            if lignes - lignes.with_env(self.env)._filtered_access("write"):
                raise AccessError(self.env._(
                    "%s also receives the alerts of pharmacies you do not manage: they link their Telegram from "
                    "their own preferences.", self.sudo().user_id.name))
        return self.sudo().user_id._chantrea_lien_telegram()


class ChantreaTelegramConversation(models.Model):
    _inherit = "chantrea.telegram.conversation"

    @api.model
    def _traiter(self, client, nouvelle):
        message = nouvelle.get("message") or {}
        chat = message.get("chat") or {}
        texte = (message.get("text") or "").strip()
        if chat.get("type") == "private" and texte:
            chat_id = str(chat.get("id"))
            Utilisateurs = self.env["res.users"].sudo()
            if texte.startswith(f"/start {PREFIXE}"):
                utilisateur = Utilisateurs._chantrea_lier_chat(texte.split(PREFIXE, 1)[1].strip(), chat_id)
                if utilisateur:
                    t = textes_lien(self.with_context(lang=utilisateur.lang or "en_US").env)
                    client.envoyer(chat_id, t["lie"] % {"user": utilisateur.name})
                    return
                # Code faux ou expiré : compté comme les messages des patients (30 par heure), réponse en anglais.
                conversation = self.search([("chat_id", "=", chat_id)], limit=1) or self.create(
                    {"chat_id": chat_id, "nom_telegram": "Telegram"})
                if not conversation.bloquee and conversation._compter():
                    client.envoyer(chat_id, textes_lien(self.with_context(lang="en_US").env)["expire"])
                return
            if texte == "/stop":
                lies = Utilisateurs.with_context(active_test=False).search([("chantrea_telegram_chat_id", "=", chat_id)])
                # Chat saisi à la main avant le lot 34 : arrêté aussi, seul l'administrateur pouvait l'effacer
                # (audit du lot 36, S124).
                saisis = self.env["chantrea.alerte.destinataire"].sudo().search([("telegram_chat_id", "=", chat_id)])
                if lies or saisis:
                    lies.write({"chantrea_telegram_chat_id": False})
                    saisis.write({"telegram_chat_id": False})
                    langue = (lies[:1] or saisis[:1].user_id).lang or "en_US"
                    client.envoyer(chat_id, textes_lien(self.with_context(lang=langue).env)["delie"])
                    return
        return super()._traiter(client, nouvelle)
