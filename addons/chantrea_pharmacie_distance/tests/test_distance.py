"""Commandes à distance (lot 19) contre un faux Telegram et un faux Bakong : parcours du bot, limites, règle des
ordonnances, préparation, paiement KHQR relevé, remise encaissée à la caisse, livraison, relances, cloisonnement."""
import base64
from datetime import timedelta
from unittest.mock import MagicMock, patch

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import PARAM_DECALAGE, PARAM_JETON, ClientTelegram
from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase

IMAGE = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")


class FauxTelegram:
    """Messages en attente (getUpdates) et messages envoyés par le bot."""

    def __init__(self):
        self.attente, self.envoyes, self.numero = [], [], 0

    def recevoir(self, **contenu):
        self.numero += 1
        self.attente.append({"update_id": self.numero, **contenu})

    def message(self, chat=501, utilisateur=501, type_chat="private", **champs):
        self.recevoir(message={"message_id": self.numero + 1, "chat": {"id": chat, "type": type_chat},
                               "from": {"id": utilisateur, "first_name": "Sophea"}, **champs})

    def bouton(self, donnee, chat=501):
        self.recevoir(callback_query={"id": f"cb{self.numero}", "data": donnee, "from": {"id": chat},
                                      "message": {"chat": {"id": chat, "type": "private"}}})

    def __call__(self, client, methode, donnees=None, fichiers=None):
        if methode == "getUpdates":
            decalage = int(donnees["offset"])
            return [u for u in self.attente if u["update_id"] >= decalage]
        if methode in ("sendMessage", "sendPhoto"):
            self.envoyes.append((methode, donnees, fichiers))
            return {"message_id": 1}
        if methode == "getFile":
            return {"file_path": f"photos/{donnees['file_id']}.jpg", "file_size": len(IMAGE)}
        return True

    def dernier(self):
        return self.envoyes[-1][1].get("text") or self.envoyes[-1][1].get("caption")


class DistanceCase(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Commande = cls.env["chantrea.commande.distance"]
        cls.zone = cls.env["chantrea.distance.zone"].create({"name": "Town centre", "pharmacie_id": cls.pp.id,
                                                             "frais": 1.5})
        cls.patient = cls.env["res.partner"].create({"name": "Sophea (test)", "phone": "012 345 678"})
        cls.env.company.root_id.chantrea_distance_coursier = True

    def setUp(self):
        super().setUp()
        self.faux = FauxTelegram()
        self.env["ir.config_parameter"].sudo().set_param(PARAM_JETON, "123:abc")
        for cible, remplacement in ((ClientTelegram, "_appel"), (ClientTelegram, "_telecharger")):
            fonction = (lambda client, *a, **k: self.faux(client, *a, **k)) if remplacement == "_appel" \
                else (lambda client, chemin: IMAGE)
            correctif = patch.object(cible, remplacement, new=fonction)
            correctif.start()
            self.addCleanup(correctif.stop)

    def relever(self):
        self.env["chantrea.telegram.conversation"]._relever()

    def commande_saisie(self, **valeurs):
        return self.Commande.create({"pharmacie_id": self.pp.id, "partner_id": self.patient.id, **valeurs})

    def preparer(self, commande, *produits):
        commande.action_preparer()
        lignes = [{"product_id": p.id, "qty": 10, "price_unit": p.list_price,
                   "lot": self.lots[(p, "LOIN")].name} for p in produits]
        return commande.chantrea_caisse_prete(lignes, self.caisse.id)


@tagged("post_install", "-at_install", "chantrea")
class TestDistance(DistanceCase):

    def test_parcours_du_bot(self):
        self.faux.message(text="/start")
        self.relever()
        self.assertIn("inline_keyboard", self.faux.envoyes[-1][1]["reply_markup"])
        self.faux.bouton("langue:en_US")
        self.relever()
        self.assertIn("request_contact", self.faux.envoyes[-1][1]["reply_markup"])
        # Téléphone d'un autre : refusé ; le sien : fiche existante retrouvée malgré le format (+855…).
        self.faux.message(contact={"phone_number": "+85599111222", "user_id": 999})
        self.relever()
        self.assertIn("your own phone number", self.faux.dernier())
        self.faux.message(contact={"phone_number": "+855 12 345 678", "user_id": 501})
        self.relever()
        conversation = self.env["chantrea.telegram.conversation"].search([("chat_id", "=", "501")])
        self.assertEqual(conversation.partner_id, self.patient)
        self.faux.bouton(f"pharmacie:{self.pp.id}")
        self.relever()
        self.assertIn("remise:coursier", self.faux.envoyes[-1][1]["reply_markup"], "modes des réglages")
        self.faux.bouton("remise:livraison")
        self.relever()
        self.faux.bouton(f"zone:{self.zone.id}")
        self.relever()
        self.faux.message(text="House 12, street 3")
        self.relever()
        self.assertEqual(conversation.etape, "commande")
        self.faux.message(text="Paracetamol syrup for my child")
        self.relever()
        commande = conversation.commande_ids
        self.assertEqual(len(commande), 1)
        self.assertEqual((commande.canal, commande.pharmacie_id, commande.mode_remise, commande.zone_id, commande.frais),
                         ("telegram", self.pp, "livraison", self.zone, 1.5))
        self.assertEqual(commande.adresse, "House 12, street 3")
        self.assertIn("Paracetamol syrup", commande.demande)
        # Photo de l'ordonnance : jointe à la même commande.
        self.faux.message(photo=[{"file_id": "petite", "file_size": 10}, {"file_id": "grande", "file_size": 70}])
        self.relever()
        self.assertEqual(len(conversation.commande_ids), 1)
        self.assertEqual(commande.piece_ids.mapped("mimetype"), ["image/jpeg"])
        self.assertEqual(commande.piece_ids.raw, IMAGE)
        self.assertEqual(int(self.env["ir.config_parameter"].sudo().get_param(PARAM_DECALAGE)), self.faux.numero + 1)
        # Déjà traités : rien de nouveau au relevé suivant.
        envoyes = len(self.faux.envoyes)
        self.relever()
        self.assertEqual(len(self.faux.envoyes), envoyes)

    def test_limites_du_bot(self):
        self.faux.message(text="hello", type_chat="group", chat=-77)
        self.relever()
        self.assertFalse(self.faux.envoyes, "groupes ignorés")
        conversation = self.env["chantrea.telegram.conversation"].create({
            "chat_id": "501", "partner_id": self.patient.id, "langue": "en_US", "etape": "commande",
            "pharmacie_id": self.pp.id, "mode_remise": "retrait"})
        self.faux.message(document={"file_id": "x", "file_name": "virus.exe", "mime_type": "application/x-msdownload",
                                    "file_size": 100})
        self.relever()
        self.assertIn("Only photos and PDF", self.faux.dernier())
        self.assertFalse(conversation.commande_ids)
        for _i in range(5):
            self.commande_saisie()
        self.faux.message(text="more medicines")
        self.relever()
        self.assertIn("orders under way", self.faux.dernier())
        self.assertFalse(conversation.commande_ids)
        for _i in range(40):
            self.faux.message(text="spam")
        self.relever()
        self.assertEqual(conversation.nb_messages, 42)
        self.assertEqual(sum("Too many messages" in (e[1].get("text") or "") for e in self.faux.envoyes), 1)

    def test_annulation_par_le_patient(self):
        conversation = self.env["chantrea.telegram.conversation"].create({
            "chat_id": "501", "partner_id": self.patient.id, "langue": "en_US", "etape": "commande",
            "pharmacie_id": self.pp.id, "mode_remise": "retrait"})
        self.faux.message(text="Vitamin C")
        self.faux.message(text="/cancel")
        self.relever()
        self.assertEqual(conversation.commande_ids.state, "annulee")

    # ------------------------------------------------------------------
    def test_regle_des_ordonnances(self):
        racine = self.env.company.root_id
        commande = self.commande_saisie(piece_ids=[(0, 0, {"name": "rx.jpg", "raw": IMAGE})])
        with self.assertRaisesRegex(UserError, "check the prescription photo"):
            self.preparer(commande, self.amoxicilline)
        with self.assertRaises(AccessError):
            commande.with_user(self.caissier_pp).action_verifier_ordonnance()
        commande.with_user(self.pharmacien_pp).action_verifier_ordonnance()
        with self.assertRaisesRegex(UserError, "narcotic"):
            self.preparer(commande, self.paracetamol, self.diazepam)
        self.preparer(commande, self.paracetamol, self.amoxicilline)
        self.assertEqual(commande.state, "prete")
        self.assertAlmostEqual(commande.montant, 10 * 0.05 + 10 * 0.10)
        racine.chantrea_distance_regle = "aucune"
        # Règle lue par la caisse sur sa configuration (société mère, même pour le caissier d'une branche).
        caisse = self.en_tant_que(self.caissier_pp)["pos.config"].browse(self.caisse.id)
        self.assertEqual(caisse.chantrea_distance_regle, "aucune")
        autre = self.commande_saisie()
        with self.assertRaisesRegex(UserError, "not sold remotely"):
            self.preparer(autre, self.amoxicilline)
        racine.chantrea_distance_regle = "comptoir"
        self.preparer(autre, self.amoxicilline, self.diazepam)
        self.assertEqual(autre.state, "prete")

    def test_livraison_non_payee_encaissee_au_retour(self):
        commande = self.commande_saisie(mode_remise="livraison", zone_id=self.zone.id, adresse="Street 3")
        self.preparer(commande, self.paracetamol)
        self.assertAlmostEqual(commande.montant, 0.5 + 1.5, msg="frais de la zone")
        self.assertFalse(commande.khqr_md5, "pas de KHQR configuré : paiement à la remise")
        commande.action_en_route()
        self.assertEqual(commande.state, "en_route")
        with self.assertRaises(UserError):
            commande.action_livree()  # pas encore encaissée
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)
        frais = self.env.ref("chantrea_pharmacie_distance.produit_frais_livraison")
        ligne_frais = {"uuid": "frais-1", "product_id": frais.id, "qty": 1, "price_unit": 1.5,
                       "price_subtotal": 1.5, "price_subtotal_incl": 1.5, "tax_ids": []}
        vente = self.commande([(ligne, None), (ligne_frais, None)], chantrea_commande_distance=commande.id)
        self.assertEqual((commande.state, commande.pos_order_id), ("remise", vente))

    def test_cloisonnement_des_pharmacies(self):
        commande_sr = self.Commande.create({"pharmacie_id": self.sr.id, "partner_id": self.patient.id})
        Caissier = self.en_tant_que(self.caissier_pp)["chantrea.commande.distance"]
        self.assertFalse(Caissier.search([("id", "=", commande_sr.id)]))
        self.assertEqual(Caissier.chantrea_caisse_liste(self.caisse.id), [])
        commande_sr.action_preparer()
        commande_sr.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 1, "price_unit": 0.05}])
        # Une caisse de Phnom Penh ne rattache pas une commande de Siem Reap.
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])
        vente = self.commande([(ligne, None)], chantrea_commande_distance=commande_sr.id)
        self.assertFalse(vente.chantrea_commande_distance_id)
        self.assertEqual(commande_sr.state, "prete")

    def test_relances(self):
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        commande.prete_le = fields.Datetime.now() - timedelta(days=3)
        self.Commande._cron_chantrea_relances()
        self.assertTrue(commande.relance_le)
        self.assertFalse(commande.activity_ids)
        commande.prete_le = fields.Datetime.now() - timedelta(days=8)
        self.Commande._cron_chantrea_relances()
        self.assertTrue(commande.annulation_proposee)
        self.assertEqual(len(commande.activity_ids), 1)
        self.Commande._cron_chantrea_relances()
        self.assertEqual(len(commande.activity_ids), 1, "proposée une fois")

    def test_annulation_payee_demande_un_remboursement(self):
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        commande.write({"khqr_md5": "0" * 32, "khqr_montant": 0.5, "paye": True})
        commande.action_annuler("Out of stock")
        self.assertEqual(commande.state, "annulee")
        self.assertIn("Refund", commande.activity_ids.summary)


@tagged("post_install", "-at_install", "chantrea")
class TestDistanceKhqr(DistanceCase):
    """KHQR configuré avant l'ouverture de la session (moyens ajoutés aux caisses sans session)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        cls.pp.action_configurer_khqr()
        cls.env["ir.config_parameter"].sudo().set_param("chantrea_caisse.bakong_token", "jeton-bakong")

    def test_paiement_khqr_puis_remise(self):
        conversation = self.env["chantrea.telegram.conversation"].create({
            "chat_id": "501", "partner_id": self.patient.id, "langue": "en_US", "etape": "commande",
            "pharmacie_id": self.pp.id, "mode_remise": "retrait"})
        commande = self.commande_saisie(conversation_id=conversation.id)
        self.preparer(commande, self.paracetamol)
        self.assertTrue(commande.khqr_md5)
        self.assertEqual(self.faux.envoyes[-1][0], "sendPhoto", "QR KHQR envoyé au patient")
        self.assertIn("Total: $0.50", self.faux.dernier())
        # Bakong : pas encore payé, puis payé.
        reponse = MagicMock(status_code=200)
        reponse.json.return_value = {"responseCode": 1, "errorCode": 1}
        with patch("odoo.addons.chantrea_caisse.models.pos_payment_method.requests.post", return_value=reponse):
            self.Commande._relever_paiements()
        self.assertFalse(commande.paye)
        reponse.json.return_value = {"responseCode": 0, "data": {
            "hash": "h-123", "amount": 0.5, "currency": "USD", "toAccountId": "pharmacie_pp@aclb",
            "fromAccountId": "sophea@aba"}}
        with patch("odoo.addons.chantrea_caisse.models.pos_payment_method.requests.post", return_value=reponse):
            self.Commande._relever_paiements()
        self.assertTrue(commande.paye and commande.paiement_verifie)
        self.assertIn("Payment received", self.faux.dernier())
        with self.assertRaises(UserError):  # payée : plus de nouvelle préparation
            commande.action_preparer()
        # Remise : le ticket reprend le paiement KHQR, vérifié par Bakong.
        methode = commande.khqr_methode_id
        self.assertIn(methode, self.caisse.payment_method_ids)
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)
        ligne.update(price_unit=0.05, price_subtotal=0.5, price_subtotal_incl=0.5)
        vente = self.commande([(ligne, None)], chantrea_commande_distance=commande.id, payment_ids=[[0, 0, {
            "payment_method_id": methode.id, "amount": 0.5, "name": fields.Datetime.now(),
            "chantrea_khqr_md5": commande.khqr_md5}]])
        self.assertEqual(vente.chantrea_commande_distance_id, commande)
        self.assertEqual(vente.payment_ids.chantrea_khqr_etat, "bakong")
        self.assertEqual((commande.state, commande.pos_order_id), ("remise", vente))
