"""Lot 34 (D152) : compte du personnel lié au bot Telegram par un lien à usage unique de 15 minutes ; /stop délie ;
plus de numéro de chat saisi ni lu à la main."""
from datetime import timedelta
from unittest.mock import patch

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from odoo.addons.chantrea_pharmacie_alertes.models.lien_telegram import PARAM_NOM_BOT
from odoo.addons.chantrea_pharmacie_alertes.tests.test_alertes import SEND, AlertesCase
from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import PARAM_JETON, ClientTelegram


class LienTelegramCase(AlertesCase):
    """Bot Telegram simulé (repris par l'audit du lot 36)."""

    def setUp(self):
        super().setUp()
        self.envoyes, self.attente = [], []
        self.env["ir.config_parameter"].sudo().set_param(PARAM_JETON, "123:abc")

        def appel(client, methode, donnees=None, fichiers=None):
            if methode == "getMe":
                return {"username": "pharmacies_test_bot"}
            if methode == "getUpdates":
                return [u for u in self.attente if u["update_id"] >= int(donnees["offset"])]
            if methode == "sendMessage":
                self.envoyes.append((donnees["chat_id"], donnees["text"]))
                return {"message_id": 1}
            return True
        correctif = patch.object(ClientTelegram, "_appel", new=appel)
        correctif.start()
        self.addCleanup(correctif.stop)

    def ecrire(self, texte, chat=777):
        self.attente.append({"update_id": len(self.attente) + 1, "message": {
            "message_id": 1, "chat": {"id": chat, "type": "private"}, "from": {"id": chat, "first_name": "Sokha"},
            "text": texte}})
        self.env["chantrea.telegram.conversation"]._relever()

    def lien(self, utilisateur):
        action = self.env["res.users"].with_user(utilisateur).browse(utilisateur.id).action_chantrea_lier_telegram()
        return self.env["chantrea.telegram.lien"].browse(action["res_id"]).lien


@tagged("post_install", "-at_install", "chantrea")
class TestLienTelegram(LienTelegramCase):

    def test_lien_a_usage_unique(self):
        lien = self.lien(self.pharmacien_pp)
        self.assertTrue(lien.startswith("https://t.me/pharmacies_test_bot?start=lien_"))
        code = lien.split("start=")[1]
        self.assertFalse(self.pharmacien_pp.chantrea_telegram_lie)
        self.assertNotIn(code.split("lien_")[1], self.pharmacien_pp.sudo().chantrea_telegram_code, "gardé haché")
        self.ecrire(f"/start {code}")
        self.assertEqual(self.pharmacien_pp.sudo().chantrea_telegram_chat_id, "777")
        self.assertTrue(self.destinataire.telegram_lie)
        self.assertIn(self.pharmacien_pp.name, self.envoyes[-1][1])
        self.assertFalse(self.env["chantrea.telegram.conversation"].search([("chat_id", "=", "777")]),
                         "pas une conversation de patient")
        # Usage unique : le même lien sur un autre téléphone ne lie rien.
        self.ecrire(f"/start {code}", chat=888)
        self.assertEqual(self.pharmacien_pp.sudo().chantrea_telegram_chat_id, "777")
        self.assertIn("no longer valid", self.envoyes[-1][1])
        # Les alertes partent sur ce chat.
        self.destinataire.par_courriel = False
        self.Alerte._declarer(self.pp, "rappel", "R-34")
        with patch(SEND) as envoyer:
            self.Alerte._cron_chantrea_envoyer()
            self.env.cr.postcommit.run()  # envoyé après l'enregistrement (audit du lot 31)
        self.assertEqual(envoyer.call_args.args[0], "777")
        # La personne est avertie dans Odoo (lien préparé par un manager et ouvert sur un autre téléphone).
        self.assertTrue(self.env["mail.message"].search([
            ("partner_ids", "in", self.pharmacien_pp.partner_id.ids), ("body", "ilike", "linked to a Telegram chat")]))
        # /stop délie.
        self.ecrire("/stop")
        self.assertFalse(self.pharmacien_pp.sudo().chantrea_telegram_chat_id)
        self.assertFalse(self.destinataire.telegram_lie)
        # Délier depuis ses préférences.
        code = self.lien(self.pharmacien_pp).split("start=")[1]
        self.ecrire(f"/start {code}")
        self.assertTrue(self.destinataire.telegram_lie)
        moi = self.env["res.users"].with_user(self.pharmacien_pp).browse(self.pharmacien_pp.id)
        moi.action_chantrea_delier_telegram()
        self.assertFalse(self.destinataire.telegram_lie)

    def test_lien_expire(self):
        code = self.lien(self.pharmacien_pp).split("start=")[1]
        self.pharmacien_pp.sudo().chantrea_telegram_code_expire = fields.Datetime.now() - timedelta(seconds=1)
        self.ecrire(f"/start {code}")
        self.assertFalse(self.pharmacien_pp.sudo().chantrea_telegram_chat_id)
        # Codes faux en rafale : comptés comme les messages des patients (30 réponses par heure au plus).
        avant = len(self.envoyes)
        for numero in range(40):
            self.ecrire(f"/start lien_faux{numero}")
        self.assertLessEqual(len(self.envoyes) - avant, 31)
        # Un patient qui écrit /start n'est jamais lié au personnel.
        self.ecrire("/start", chat=999)
        self.assertFalse(self.env["res.users"].sudo().search([("chantrea_telegram_chat_id", "=", "999")]))

    def test_saisie_a_la_main_et_lien_pour_un_autre(self):
        manager = new_test_user(self.env, login="manager_lien_34", groups="chantrea_pharmacie.groupe_manager",
                                company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        ligne = self.destinataire.with_user(manager)
        with self.assertRaises(AccessError):
            ligne.write({"telegram_chat_id": "555"})
        with self.assertRaises(AccessError):
            ligne.read(["telegram_chat_id"])
        # Le manager prépare le lien de la pharmacienne ; un autre ne lie pas le Telegram d'autrui.
        action = ligne.action_lier_telegram()
        self.assertEqual(self.env["chantrea.telegram.lien"].browse(action["res_id"]).user_id, self.pharmacien_pp)
        with self.assertRaises(AccessError):
            self.env["res.users"].with_user(self.pharmacien_pp).browse(manager.id).action_chantrea_lier_telegram()
        with self.assertRaises(AccessError):
            self.destinataire.with_user(self.caissier_pp).action_lier_telegram()
        # Numéro saisi avant le lot 34 : utilisé jusqu'au premier lien, puis effacé.
        self.destinataire.telegram_chat_id = "12345"
        self.assertTrue(self.destinataire.telegram_lie)
        code = self.lien(self.pharmacien_pp).split("start=")[1]
        self.ecrire(f"/start {code}", chat=4242)
        self.assertFalse(self.destinataire.sudo().telegram_chat_id)
        self.assertEqual(self.destinataire._chat_telegram(), "4242")

    def test_sans_bot(self):
        self.env["ir.config_parameter"].sudo().set_param(PARAM_JETON, "")
        self.env["ir.config_parameter"].sudo().set_param(PARAM_NOM_BOT, "")
        with self.assertRaises(UserError):
            self.lien(self.pharmacien_pp)
