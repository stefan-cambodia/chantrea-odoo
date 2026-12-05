"""Troisième audit de sécurité (lot 20, D101) : une attaque par test contre les commandes à distance (constats D1 à
D10 de docs/pharmacy/AUDIT_SECURITE.md), plus les limites ajoutées (fichiers par jour, copies neutralisées)."""
import base64
from pathlib import Path
from unittest.mock import patch

import requests

from odoo import fields
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import new_test_user, tagged
from odoo.tools.misc import file_path

from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import (PARAM_DECALAGE, PARAM_JETON,
                                                                           ClientTelegram, ErreurTelegram)
from odoo.addons.chantrea_pharmacie_distance.models.conversation import (FICHIERS_PAR_JOUR,
                                                                        ChantreaTelegramConversation)

from .test_distance import DistanceCase

APPEL_REEL = ClientTelegram._appel  # avant le faux Telegram des tests


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot20Distance(DistanceCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Caissier = cls.en_tant_que(cls.caissier_pp)["chantrea.commande.distance"]
        cls.victime = cls.env["res.partner"].create({"name": "Victime (test lot 20)", "phone": "097 777 666"})
        cls.conversation = cls.env["chantrea.telegram.conversation"].create({
            "chat_id": "601", "partner_id": cls.victime.id, "langue": "en_US", "etape": "commande",
            "pharmacie_id": cls.pp.id, "mode_remise": "retrait"})

    def message(self, **champs):
        self.faux.message(chat=601, utilisateur=601, **champs)
        self.relever()

    def test_d1_conversation_d_un_autre_patient(self):
        """Une commande saisie rattachée à la conversation d'un autre patient : hameçonnage par le bot, photos
        d'ordonnance du patient détournées vers la commande de l'attaquant."""
        for valeurs in ({"conversation_id": self.conversation.id}, {"canal": "telegram"}):
            with self.assertRaises(AccessError):
                self.Caissier.create({"pharmacie_id": self.pp.id, "partner_id": self.patient.id, **valeurs})
        piege = self.commande_saisie()
        piege.sudo().conversation_id = self.conversation  # par un ancien défaut, ou une donnée corrompue
        self.message(text="Amoxicillin please")
        commande = self.conversation.commande_ids - piege
        self.assertEqual((len(commande), commande.partner_id), (1, self.victime))
        self.assertNotIn("Amoxicillin", piege.demande or "")
        self.assertIn(commande.name, self.faux.envoyes[-2][1]["text"])

    def test_d2_champs_ecrits_par_les_etapes(self):
        """Ordonnance « vérifiée », paiement « reçu », état et lignes écrits à la main par un caissier."""
        commande = self.commande_saisie()
        caissier = commande.with_env(self.Caissier.env)
        for valeurs in ({"ordonnance_verifiee": True, "ordonnance_verifiee_par": self.pharmacien_pp.id},
                        {"paye": True, "paiement_verifie": True}, {"state": "prete"}, {"montant_lignes": 0.01},
                        {"khqr_md5": "0" * 32}, {"pos_order_id": 1}):
            with self.assertRaises(AccessError):
                caissier.write(valeurs)
        caissier.action_preparer()  # les étapes, elles, écrivent l'état
        self.assertEqual(commande.state, "preparation")
        caissier.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 2, "price_unit": 0.05}])
        Ligne = self.en_tant_que(self.caissier_pp)["chantrea.commande.distance.ligne"]
        with self.assertRaises(AccessError):
            commande.ligne_ids.with_env(Ligne.env).write({"prix_unitaire": 0.0001})
        with self.assertRaises(AccessError):
            Ligne.create({"commande_id": commande.id, "product_id": self.diazepam.id, "quantite": 1})
        # Prête : pharmacie, patient, remise et frais figés (le montant demandé au patient ne bouge plus).
        for valeurs in ({"partner_id": self.victime.id}, {"mode_remise": "coursier"}, {"frais": 5}):
            with self.assertRaises(UserError):
                caissier.write(valeurs)
        caissier.write({"coursier_reference": "Grab 42"})  # le reste se saisit toujours

    def test_d2_pharmacie_et_zone(self):
        """Une commande « déplacée » vers une pharmacie que le caissier n'a pas, ou avec la zone d'une autre."""
        commande = self.Caissier.create({"pharmacie_id": self.pp.id, "partner_id": self.patient.id})
        with self.assertRaises(AccessError):
            commande.write({"pharmacie_id": self.sr.id})
        zone_sr = self.env["chantrea.distance.zone"].create({"name": "SR", "pharmacie_id": self.sr.id, "frais": 0})
        with self.assertRaises(ValidationError):
            commande.write({"mode_remise": "livraison", "zone_id": zone_sr.id})

    def test_d3_une_commande_defaillante_n_arrete_pas_la_tache(self):
        """Un paiement sans moyen KHQR, une commande prête sans date : la tâche de chaque minute (et ses messages
        Telegram) tombait à chaque passage."""
        self.env["ir.config_parameter"].sudo().set_param("chantrea_caisse.bakong_token", "jeton-bakong")
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        commande.write({"khqr_md5": "0" * 32, "khqr_methode_id": False, "khqr_montant": 0.5})
        self.Commande._relever_paiements()
        commande.prete_le = False
        self.Commande._cron_chantrea_relances()
        # Un message qui fait échouer son traitement : les suivants passent, le décalage avance.
        self.faux.message(chat=601, utilisateur=601, text="un")
        self.faux.message(chat=601, utilisateur=601, text="deux")
        original = ChantreaTelegramConversation._traiter

        def traiter(conversation, client, nouvelle):
            if nouvelle["update_id"] == 1:
                raise RuntimeError("panne imprévue")
            return original(conversation, client, nouvelle)

        with patch.object(ChantreaTelegramConversation, "_traiter", new=traiter), \
                self.assertLogs("odoo.addons.chantrea_pharmacie_distance.models.conversation", level="ERROR"):
            self.env["chantrea.telegram.conversation"].with_context(chantrea_essai_erreurs=True)._relever()
        self.assertEqual(self.conversation.commande_ids.demande, "deux")
        self.assertEqual(self.env["ir.config_parameter"].sudo().get_param(PARAM_DECALAGE), "3")

    def test_d6_posologie_seulement(self):
        """Une « posologie » qui change le prix de la ligne sur le ticket du pharmacien qui remet la commande."""
        commande = self.commande_saisie()
        commande.action_preparer()
        commande.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 2, "price_unit": 0.05,
                                         "posologie": {"price_unit": 0.01, "chantrea_alertes": "",
                                                       "chantrea_poso_note": "After meals", "chantrea_poso_matin": True,
                                                       "chantrea_poso_unite": {"x": 1}}}])
        self.assertEqual(commande.ligne_ids.posologie, {"chantrea_poso_note": "After meals",
                                                        "chantrea_poso_matin": True})

    def test_d7_piece_d_un_autre_document(self):
        """Une photo d'ordonnance d'un autre dossier détachée de son enregistrement en la mettant sur une commande."""
        autre = self.env["ir.attachment"].create({"name": "ordonnance.jpg", "raw": b"x", "res_model": "res.partner",
                                                  "res_id": self.victime.id, "public": True})
        with self.assertRaises(AccessError):
            self.Caissier.create({"pharmacie_id": self.pp.id, "partner_id": self.patient.id,
                                  "piece_ids": [(6, 0, autre.ids)]})
        self.assertEqual((autre.res_model, autre.res_id), ("res.partner", self.victime.id))
        # Une photo envoyée depuis l'écran de la commande, elle, est rattachée.
        Piece = self.en_tant_que(self.caissier_pp)["ir.attachment"]
        mienne = Piece.create({"name": "photo.jpg", "raw": b"y", "res_model": "chantrea.commande.distance"})
        commande = self.Caissier.create({"pharmacie_id": self.pp.id, "partner_id": self.patient.id,
                                         "piece_ids": [(6, 0, mienne.ids)]})
        self.assertEqual(mienne.sudo().res_id, commande.id)

    def test_d8_conversations_cloisonnees(self):
        """Un manager d'une seule pharmacie lit et modifie toutes les conversations Telegram."""
        manager_sr = new_test_user(self.env, login="manager_sr_lot20", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.sr.company_id.id, company_ids=self.sr.company_id.ids)
        Conversation = self.en_tant_que(manager_sr)["chantrea.telegram.conversation"]
        self.assertFalse(Conversation.search([("id", "=", self.conversation.id)]))
        Conversation = self.en_tant_que(self.manager)["chantrea.telegram.conversation"]
        conversation = Conversation.browse(self.conversation.id)
        for valeurs in ({"chat_id": "999"}, {"partner_id": self.patient.id}):
            with self.assertRaises(AccessError):
                conversation.write(valeurs)
        conversation.write({"bloquee": True})

    def test_d9_jeton_absent_des_erreurs(self):
        """L'adresse d'appel, qui contient le jeton du bot, écrite dans le journal à chaque panne réseau."""
        self.env["ir.config_parameter"].sudo().set_param(PARAM_JETON, "777:secret-du-bot")
        client = ClientTelegram(self.env)
        panne = requests.ConnectionError("Max retries exceeded with url: /bot777:secret-du-bot/getUpdates")
        with patch("odoo.addons.chantrea_pharmacie_distance.models.client_telegram.requests.post", side_effect=panne):
            with self.assertRaises(ErreurTelegram) as erreur:
                APPEL_REEL(client, "getUpdates")
        self.assertNotIn("secret-du-bot", str(erreur.exception))
        self.assertIsNone(erreur.exception.__cause__)

    def test_d10_pharmacie_et_zone_archivees(self):
        """Un bouton forgé qui choisit une pharmacie ou une zone archivée (et ses anciens frais)."""
        self.conversation.etape = "pharmacie"
        self.sr.active = False
        self.faux.bouton(f"pharmacie:{self.sr.id}", chat=601)
        self.relever()
        self.assertEqual(self.conversation.pharmacie_id, self.pp)
        self.conversation.write({"etape": "zone", "mode_remise": "livraison"})
        self.zone.active = False
        self.faux.bouton(f"zone:{self.zone.id}", chat=601)
        self.relever()
        self.assertFalse(self.conversation.zone_id)

    def test_fichiers_par_jour(self):
        """30 messages par heure de 10 Mo : des gigaoctets par jour et par compte Telegram."""
        for numero in range(FICHIERS_PAR_JOUR + 1):
            self.faux.message(chat=601, utilisateur=601, photo=[{"file_id": f"p{numero}", "file_size": 70}])
        self.relever()
        self.assertEqual(len(self.conversation.commande_ids.piece_ids), FICHIERS_PAR_JOUR)
        self.assertIn("many files", self.faux.dernier())

    def test_copie_neutralisee_sans_bot(self):
        """Une copie de la base qui relève le même bot et répond aux vrais patients."""
        requete = Path(file_path("chantrea_pharmacie_distance/data/neutralize.sql")).read_text()
        self.env.flush_all()
        self.env.cr.execute(requete)
        self.env.registry.clear_cache()
        self.assertFalse(self.env["ir.config_parameter"].sudo().get_param(PARAM_JETON))


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot20DistanceCaisse(DistanceCase):
    """D4 et D5 : le ticket qui encaisse une commande à distance."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        cls.pp.action_configurer_khqr()

    def test_d4_qr_d_une_commande_sur_une_autre_vente(self):
        """Le paiement KHQR d'une commande annulée (et remboursée) repris sur une vente au comptoir en espèces."""
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        self.assertTrue(commande.khqr_md5)
        commande.action_annuler("Out of stock")
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)
        ligne.update(price_unit=0.05, price_subtotal=0.5, price_subtotal_incl=0.5)
        vente = self.commande([(ligne, None)], payment_ids=[[0, 0, {
            "payment_method_id": commande.khqr_methode_id.id, "amount": 0.5, "name": fields.Datetime.now(),
            "chantrea_khqr_md5": commande.khqr_md5}]])
        self.assertEqual(vente.payment_ids.chantrea_khqr_etat, "ecart")

    def test_d5_ticket_moins_cher_que_la_preparation(self):
        """Une commande « remise » par un ticket à un centime, ou par un retour."""
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)  # 10 boîtes
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=1)
        ligne.update(price_unit=0.01, price_subtotal=0.01, price_subtotal_incl=0.01)
        vente = self.commande([(ligne, None)], chantrea_commande_distance=commande.id)
        self.assertEqual(vente.chantrea_commande_distance_id, commande)
        self.assertTrue(vente.chantrea_a_verifier)
        self.assertIn(commande.name, vente.chantrea_anomalie)
        self.assertIn("missing from the ticket: Paracetamol", vente.chantrea_anomalie)
        # Ticket à zéro (ou retour) : jamais rattaché.
        autre = self.commande_saisie()
        self.preparer(autre, self.paracetamol)
        ligne["price_unit"] = ligne["price_subtotal"] = ligne["price_subtotal_incl"] = 0.0
        ligne["uuid"] = "zero-1"
        vente = self.commande([(ligne, None)], chantrea_commande_distance=autre.id)
        self.assertFalse(vente.chantrea_commande_distance_id)
        self.assertEqual(autre.state, "prete")
