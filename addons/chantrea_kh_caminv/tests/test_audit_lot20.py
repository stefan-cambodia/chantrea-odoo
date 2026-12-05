"""Troisième audit de sécurité (lot 20, D101) : une attaque par test contre CamInv (constats F1 à F7 de
docs/pharmacy/AUDIT_SECURITE.md)."""
from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from odoo.addons.chantrea_kh_caminv.models import ubl

from .test_caminv import CamInvCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot20CamInv(CamInvCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.facturiere = new_test_user(cls.env, login="facturiere_caminv", groups="account.group_account_invoice")
        cls.contacts = new_test_user(cls.env, login="contacts_caminv", groups="base.group_partner_manager")

    def envoyee(self):
        self.connecter()
        facture = self.facture(self.clinique)
        facture.action_chantrea_caminv_envoyer()
        self.assertEqual(facture.chantrea_caminv_document_id, "doc-1")
        return facture

    def test_f1_champs_caminv_ecrits_par_l_envoi_seulement(self):
        """Une facture marquée « envoyée, acceptée » à la main, avec le lien du QR vers une fausse page."""
        facture = self.facture(self.clinique).with_user(self.facturiere)
        for valeurs in ({"chantrea_caminv_lien": "https://faux.example/ok"},
                        {"chantrea_caminv_etat": "envoye", "chantrea_caminv_statut": "ACCEPTED"},
                        {"chantrea_caminv_document_id": "X"}):
            with self.assertRaises(AccessError):
                facture.write(valeurs)
        with self.assertRaises(AccessError):
            self.env["account.move"].with_user(self.facturiere).create({
                "move_type": "out_invoice", "partner_id": self.clinique.id, "chantrea_caminv_etat": "envoye"})

    def test_f2_facture_envoyee_jamais_en_brouillon(self):
        """Une facture envoyée remise en brouillon par l'écriture de l'état, puis modifiée."""
        facture = self.envoyee().with_user(self.facturiere)
        self.assertTrue(facture.need_cancel_request, "le bouton « Reset to Draft » d'Odoo est masqué")
        for valeurs in ({"state": "draft"}, {"state": "cancel"}):
            with self.assertRaises(UserError):
                facture.write(valeurs)
        with self.assertRaises(UserError):
            facture.button_draft()
        self.assertEqual(facture.state, "posted")

    def test_f3_seules_les_factures_concernees_partent(self):
        """Une facture fournisseur, ou celle d'un patient sans TVA, envoyée à CamInv."""
        self.connecter()
        fournisseur = self.facture(self.clinique, type_="in_invoice")
        patient = self.facture(self.patient)
        for facture in (fournisseur, patient):
            with self.assertRaises(UserError):
                facture.action_chantrea_caminv_envoyer()
        (fournisseur | patient).sudo().write({"chantrea_caminv_etat": "a_envoyer"})  # état ancien ou forcé
        self.env["account.move"]._chantrea_caminv_cron()
        self.assertFalse(self.faux.documents)

    def test_f4_caractere_interdit_n_arrete_pas_les_envois(self):
        """Un nom de client avec un caractère de contrôle faisait échouer tout l'envoi, à chaque passage."""
        self.connecter()
        self.clinique.name = "Clinique\x0b(test CamInv)"
        bonne = self.facture(self.clinique)
        mauvaise = self.facture(self.clinique, prix=50.0)
        original = ubl.document

        def document(facture):
            if facture == mauvaise:
                raise ValueError("UBL impossible")
            return original(facture)

        with patch.object(ubl, "document", new=document):
            self.env["account.move"]._chantrea_caminv_cron()
        self.assertEqual(bonne.chantrea_caminv_etat, "envoye")
        self.assertIn("Clinique(test CamInv)", self.faux.documents[0][1].decode())
        self.assertEqual(mauvaise.chantrea_caminv_etat, "refuse")
        self.assertIn("UBL impossible", mauvaise.chantrea_caminv_message)

    def test_f5_statut_demande_par_qui_peut_envoyer_identifiant_encode(self):
        """Un identifiant de document qui vise un autre chemin de l'API ; un lecteur qui fait appeler CamInv."""
        facture = self.envoyee()
        facture.sudo().chantrea_caminv_document_id = "../auth/token?x="
        lecteur = new_test_user(self.env, login="lecteur_caminv", groups="account.group_account_readonly")
        with self.assertRaises(AccessError):
            facture.with_user(lecteur).action_chantrea_caminv_statut()
        facture.with_user(self.facturiere).action_chantrea_caminv_statut()
        self.assertEqual(self.faux.appels[-1][1], "/api/v1/document/..%2Fauth%2Ftoken%3Fx%3D")

    def test_f6_identifiant_caminv_du_client_reserve_a_la_facturation(self):
        """Les factures d'un client détournées vers la boîte CamInv d'un tiers."""
        with self.assertRaises(AccessError):
            self.clinique.with_user(self.contacts).write({"chantrea_caminv_endpoint_id": "KHUID-AUTRE"})
        comptable = new_test_user(self.env, login="comptable_contacts_caminv",
                                  groups="account.group_account_invoice,base.group_partner_manager")
        self.clinique.with_user(comptable).write({"chantrea_caminv_endpoint_id": "KHUID-CLINIQUE"})

    def test_f7_adresse_de_l_api_en_https_jetons_oublies_si_elle_change(self):
        """Les jetons envoyés vers une autre adresse au renouvellement suivant."""
        self.connecter()
        with self.assertRaises(UserError):
            self.societe.chantrea_caminv_url = "http://attaquant.example"
        self.societe.chantrea_caminv_url = "https://autre.example"
        self.assertFalse(self.societe.chantrea_caminv_renouvellement)
        self.assertFalse(self.societe.chantrea_caminv_actif)
