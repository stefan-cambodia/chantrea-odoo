"""Quatrième audit de sécurité (lot 31, D132) : alertes poussées (lot 23). Une attaque par test, jouée avec les droits
de l'attaquant (appel direct des méthodes publiques, comme par RPC)."""
from unittest.mock import patch

from odoo.exceptions import AccessError, ValidationError
from odoo.tests import new_test_user, tagged

from .test_alertes import SEND, AlertesCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Alertes(AlertesCase):

    def test_s92_destinataire_deplace_vers_une_autre_pharmacie(self):
        """Un manager de Phnom Penh seulement déplaçait sa ligne de destinataire vers Siem Reap (avec son Telegram) :
        il recevait le résumé et les alertes d'une pharmacie qu'il n'a pas."""
        manager_pp = new_test_user(self.env, login="manager_pp_alertes", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        ligne = self.env["chantrea.alerte.destinataire"].with_env(self.en_tant_que(manager_pp)).create(
            {"pharmacie_id": self.pp.id, "user_id": manager_pp.id})
        with self.assertRaises(AccessError):
            ligne.write({"pharmacie_id": self.sr.id, "telegram_chat_id": "777"})

    def test_s93_destinataire_revu_a_chaque_envoi(self):
        """Un employé archivé, parti de la pharmacie ou qui n'est pas pharmacien recevait encore tout (sur son
        Telegram personnel)."""
        caissier = self.env["chantrea.alerte.destinataire"].with_env(self.en_tant_que(self.manager))
        with self.assertRaises(ValidationError):
            caissier.create({"pharmacie_id": self.pp.id, "user_id": self.caissier_pp.id})
        self.destinataire.telegram_chat_id = "12345"
        self.pharmacien_pp.active = False
        self.vente_derogation()
        with patch(SEND) as envoyer, patch(
                "odoo.addons.chantrea_pharmacie_distance.models.client_telegram.ClientTelegram.actif", True):
            self.Alerte._cron_chantrea_envoyer()
            self.env.cr.postcommit.run()
        envoyer.assert_not_called()
        self.assertFalse(self.courriels())

    def test_s94_une_pharmacie_en_echec_n_arrete_pas_les_autres(self):
        """Le résumé d'une pharmacie qui échouait annulait tout le passage : les messages Telegram déjà partis
        repartaient toutes les 15 minutes, et aucun courriel ne partait."""
        self.env["chantrea.alerte.destinataire"].create({"pharmacie_id": self.sr.id, "user_id": self.manager.id})
        self.manager.email = "manager@example.com"
        self.pp.company_id.root_id.chantrea_alertes_resume_heure = 0.0
        Pharmacie = type(self.env["chantrea.pharmacie"])
        origine = Pharmacie._alertes_lignes_resume

        def en_panne(pharmacie):
            if pharmacie == self.pp:
                raise ValueError("panne")
            return origine(pharmacie)

        with patch.object(Pharmacie, "_alertes_lignes_resume", en_panne), \
                self.assertLogs("odoo.addons.chantrea_pharmacie_alertes.models.pharmacie", "ERROR"):
            self.env["chantrea.pharmacie"]._cron_chantrea_resume_quotidien()
        self.assertFalse(self.pp.chantrea_resume_envoye, "réessayé au passage suivant")
        self.assertTrue(self.sr.chantrea_resume_envoye)
        self.assertTrue(self.env["mail.mail"].sudo().search([("recipient_ids", "in", self.manager.partner_id.ids)]))

    def test_s95_en_tete_dans_la_langue_du_destinataire(self):
        """L'en-tête du courriel était dans la langue de la tâche planifiée, pas dans celle du destinataire."""
        self.env["res.lang"]._activate_lang("fr_FR")
        self.pharmacien_pp.lang = "fr_FR"
        self.vente_derogation()
        self.Alerte.with_context(lang="en_US")._cron_chantrea_envoyer()
        self.assertNotIn("Pharmacy:", " ".join(self.courriels().mapped("body_html")))
