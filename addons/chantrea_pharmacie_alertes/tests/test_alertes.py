"""Lot 23, partie B : résumé quotidien (D117) et alertes immédiates (D118) aux destinataires (D116)."""
from datetime import timedelta
from unittest.mock import patch

from odoo import fields
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase

SEND = "odoo.addons.chantrea_pharmacie_distance.models.client_telegram.ClientTelegram.envoyer"


@tagged("post_install", "-at_install", "chantrea")
class TestAlertes(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pharmacien_pp.email = "pharmacien.pp@example.com"
        cls.destinataire = cls.env["chantrea.alerte.destinataire"].create({
            "pharmacie_id": cls.pp.id, "user_id": cls.pharmacien_pp.id})
        cls.Alerte = cls.env["chantrea.alerte"]

    def courriels(self):
        return self.env["mail.mail"].sudo().search([("recipient_ids", "in", self.pharmacien_pp.partner_id.ids)])

    def vente_derogation(self):
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        return self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], 1,
                                         delivrance["uuid"])], [delivrance])

    # ------------------------------------------------------------------
    def test_derogation_declare_une_alerte_sans_doublon(self):
        commande = self.vente_derogation()
        alerte = self.Alerte.search([("pharmacie_id", "=", self.pp.id), ("type", "=", "derogation")])
        self.assertEqual(alerte.reference, commande.name)
        self.Alerte._declarer(self.pp, "derogation", commande.name)  # la caisse rejoue la vente
        self.assertEqual(self.Alerte.search_count([("type", "=", "derogation")]), 1)

    def test_stupefiant_et_anomalie(self):
        delivrance = self.delivrance(verifiee=False)
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")], 1,
                                             delivrance["uuid"])], [delivrance])
        types = set(self.Alerte.search([("reference", "=", commande.name)]).mapped("type"))
        self.assertEqual(types, {"stupefiant", "anomalie"})

    def test_vente_propre_sans_alerte(self):
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        self.assertFalse(self.Alerte.search([("pharmacie_id", "=", self.pp.id)]))

    def test_message_sans_donnee_de_sante(self):
        self.vente_derogation()
        self.env["chantrea.alerte"]._cron_chantrea_envoyer()
        corps = " ".join(self.courriels().mapped("body_html"))
        self.assertIn("exception", corps)
        for interdit in ("Sok (test)", "Amoxicillin", "Dr Chan", "Patient connu", "RX-1"):
            self.assertNotIn(interdit, corps)

    def test_alertes_regroupees_par_fenetre(self):
        self.Alerte._declarer(self.pp, "rappel", "R-1")
        self.Alerte._declarer(self.pp, "anomalie", "S-1")
        self.Alerte._cron_chantrea_envoyer()
        self.assertEqual(len(self.courriels()), 1, "un seul message pour les deux")
        self.Alerte._declarer(self.pp, "anomalie", "S-2")
        self.Alerte._cron_chantrea_envoyer()
        self.assertEqual(len(self.courriels()), 1, "dans la fenêtre : on attend")
        self.pp.chantrea_alerte_envoyee = fields.Datetime.now() - timedelta(minutes=6)
        self.Alerte._cron_chantrea_envoyer()
        self.assertEqual(len(self.courriels()), 2)
        self.assertFalse(self.Alerte.search([("envoyee_le", "=", False)]))

    def test_sans_destinataire_rien_ne_part(self):
        self.destinataire.unlink()
        self.Alerte._declarer(self.pp, "rappel", "R-2")
        self.Alerte._cron_chantrea_envoyer()
        self.assertFalse(self.courriels())

    def test_destinataire_qui_ne_veut_que_le_resume(self):
        self.destinataire.immediat = False
        self.Alerte._declarer(self.pp, "rappel", "R-3")
        self.Alerte._cron_chantrea_envoyer()
        self.assertFalse(self.courriels())

    def test_telegram_si_chat_renseigne(self):
        self.destinataire.write({"telegram_chat_id": "12345", "par_courriel": False})
        self.Alerte._declarer(self.pp, "rappel", "R-4")
        with patch(SEND) as envoyer, patch(
                "odoo.addons.chantrea_pharmacie_distance.models.client_telegram.ClientTelegram.actif",
                new=True):
            self.Alerte._cron_chantrea_envoyer()
        envoyer.assert_called_once()
        self.assertEqual(envoyer.call_args.args[0], "12345")
        self.assertIn("R-4", envoyer.call_args.args[1])
        self.assertFalse(self.courriels())

    def test_resume_quotidien_une_fois_par_jour(self):
        self.pp.company_id.root_id.chantrea_alertes_resume_heure = 0.0
        self.env["chantrea.pharmacie"]._cron_chantrea_resume_quotidien()
        premiers = len(self.courriels())
        self.assertEqual(premiers, 1)
        self.env["chantrea.pharmacie"]._cron_chantrea_resume_quotidien()
        self.assertEqual(len(self.courriels()), premiers)

    def test_resume_pas_avant_l_heure(self):
        self.pp.company_id.root_id.chantrea_alertes_resume_heure = 23.99
        with patch.object(type(self.env["chantrea.pharmacie"]), "_alertes_maintenant",
                          lambda self: fields.Datetime.now().replace(hour=1, minute=0)):
            self.env["chantrea.pharmacie"]._cron_chantrea_resume_quotidien()
        self.assertFalse(self.courriels())

    def test_chat_telegram_numerique(self):
        from odoo.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            self.destinataire.telegram_chat_id = "abc"
