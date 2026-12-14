"""Résumé quotidien et envoi (D116 à D118)."""
import logging
from datetime import datetime, timedelta

import pytz
from markupsafe import Markup

from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import ClientTelegram, ErreurTelegram
from odoo.addons.chantrea_pharmacie_distance.models.commande import OUVERTES

_logger = logging.getLogger(__name__)


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    chantrea_resume_envoye = fields.Date(string="Last daily summary", readonly=True, copy=False)
    chantrea_alerte_envoyee = fields.Datetime(string="Last instant alert", readonly=True, copy=False)

    # ------------------------------------------------------------------
    # Envoi : courriel et Telegram, dans la langue de chaque destinataire
    # ------------------------------------------------------------------
    def _alertes_envoyer(self, destinataires, fabrique):
        """`fabrique(env)` rend (sujet, lignes) dans la langue de `env`. Rien n'est envoyé sans destinataire."""
        destinataires = destinataires.filtered(lambda d: d._peut_recevoir())
        if not destinataires:
            return 0
        societe = self.env.company.sudo().root_id
        telegram = ClientTelegram(self.env)
        envoyes = 0
        messages = []
        for destinataire in destinataires:
            # Avec les droits du destinataire (audit du lot 33) : construit avec l'utilisateur de la tâche planifiée,
            # le résumé ne suivait pas son rôle (points réservés aux managers : prix et déstockage à valider).
            utilisateur = destinataire.sudo().user_id
            moi = self.with_user(utilisateur).with_context(
                lang=utilisateur.lang or "en_US",
                allowed_company_ids=(self.company_id | utilisateur.company_ids).filtered(
                    lambda s: s in utilisateur.company_ids).ids)
            sujet, lignes = fabrique(moi)
            if destinataire.par_courriel and destinataire.user_id.email:
                corps = Markup("<p>%s</p><ul>%s</ul>") % (
                    moi.env._("Pharmacy: %s", self.name),
                    Markup("").join(Markup("<li>%s</li>") % ligne for ligne in lignes))
                self.env["mail.mail"].sudo().create({
                    "subject": sujet, "body_html": corps, "auto_delete": True,
                    "email_from": societe.email_formatted or self.env.user.email_formatted,
                    "recipient_ids": [(4, destinataire.user_id.partner_id.id)]})
                envoyes += 1
            if destinataire.telegram_chat_id and telegram.actif:
                messages.append((destinataire.telegram_chat_id,
                                 "%s – %s\n%s" % (sujet, self.name, "\n".join("• " + l for l in lignes))))
                envoyes += 1
        if messages:
            # Après l'enregistrement seulement (audit du lot 31) : un message Telegram ne s'annule pas ; envoyé avant
            # un échec de la tâche, il repartait à chaque passage.
            nom = self.name

            def envoyer_telegram():
                for chat, texte in messages:
                    try:
                        telegram.envoyer(chat, texte)
                    except ErreurTelegram as erreur:
                        _logger.warning("Alerte Telegram non envoyée (%s) : %s", nom, erreur)

            self.env.cr.postcommit.add(envoyer_telegram)
        return envoyes

    # ------------------------------------------------------------------
    # Résumé quotidien (D117)
    # ------------------------------------------------------------------
    def _alertes_maintenant(self):
        fuseau = pytz.timezone(self.env.company.sudo().root_id.partner_id.tz or "Asia/Phnom_Penh")
        return datetime.now(fuseau)

    def _alertes_lignes_resume(self):
        """Ce qui est à signaler aujourd'hui : points d'attention du tableau de bord (péremptions, ruptures,
        écarts de caisse, périodes sans pharmacien…) et commandes à distance en attente."""
        self.ensure_one()
        env = self.env
        jour = self._aujourd_hui_du_tableau()
        hier = jour - timedelta(days=1)
        instantanes = self._indicateurs_du_jour(self)
        courant = self._indicateurs_periode(self, hier, jour)
        points = self._points_attention(self, instantanes, courant)
        lignes = [p["texte"] for p in points]
        attente = env["chantrea.commande.distance"].sudo().search_count(
            [("pharmacie_id", "=", self.id), ("state", "in", OUVERTES)])
        if attente:
            lignes.append(env._("%s remote order(s) not handed over yet", attente))
        return lignes

    @api.model
    def _cron_chantrea_resume_quotidien(self):
        """Toutes les 15 minutes : une fois par jour et par pharmacie, à partir de l'heure réglée (D117)."""
        maintenant = self._alertes_maintenant()
        heure = self.env.company.sudo().root_id.chantrea_alertes_resume_heure
        if maintenant.hour + maintenant.minute / 60 < heure:
            return
        aujourd_hui = maintenant.date()
        for pharmacie in self.sudo().search([]):
            if pharmacie.chantrea_resume_envoye == aujourd_hui:
                continue
            destinataires = self.env["chantrea.alerte.destinataire"].sudo().search(
                [("pharmacie_id", "=", pharmacie.id), ("resume", "=", True)])
            if not destinataires:
                continue
            try:  # une pharmacie en échec n'empêche pas les autres (audit du lot 31)
                with self.env.cr.savepoint():
                    pharmacie.chantrea_resume_envoye = aujourd_hui
                    pharmacie.sudo()._alertes_envoyer(destinataires, pharmacie._alertes_fabrique_resume)
            except Exception:  # noqa: BLE001
                _logger.exception("Résumé quotidien de %s non envoyé.", pharmacie.name)

    def _alertes_fabrique_resume(self, moi):
        lignes = moi._alertes_lignes_resume() or [moi.env._("Nothing to report today.")]
        return moi.env._("Daily summary"), lignes
