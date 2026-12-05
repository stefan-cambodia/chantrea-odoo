"""Caisse en dollars qui accepte les riels : taux, commandes, clôture, KHQR en riels."""
import hashlib
import json
import uuid
from unittest.mock import MagicMock, patch

import requests

from odoo import fields
from odoo.exceptions import UserError, ValidationError
from psycopg2 import IntegrityError

from odoo.tests import TransactionCase, new_test_user, tagged
from odoo.tools import mute_logger

from odoo.addons.chantrea_caisse.models.pos_config import arrondir_riels


@tagged("post_install", "-at_install", "chantrea")
class TestCaisse(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.user.group_ids |= cls.env.ref("point_of_sale.group_pos_manager")
        cls.company = cls.env.company
        # Ville du commerçant : obligatoire dans un QR code KHQR.
        cls.company.city = "Kampot"
        cls.usd, cls.khr = cls.env.ref("base.USD"), cls.env.ref("base.KHR")
        # Taux maîtrisés : on part d'une table vide.
        cls.env["res.currency.rate"].search([("currency_id", "=", cls.khr.id)]).unlink()
        cls.env["res.currency.rate"].create({
            "currency_id": cls.khr.id, "name": fields.Date.today(), "rate": 4063,
            "company_id": cls.company.root_id.id, "chantrea_source": "gdt"})
        cls.config = cls.env["pos.config"].create({"name": "Caisse de test"})
        cls.config._create_journal_and_payment_methods(cash_journal_vals={"name": "Caisse test", "code": "CTST"})
        cls.especes = cls.config.payment_method_ids.filtered("is_cash_count")
        cls.produit = cls.env["product.product"].create({
            "name": "Câble HDMI (test)", "list_price": 12.5, "available_in_pos": True, "taxes_id": [(5, 0, 0)]})

    def commande(self, session, total, paiements, rendu=0.0, **valeurs):
        """Commande telle que la caisse l'envoie (montants déjà calculés par la caisse).
        Odoo 19 compte la monnaie rendue en négatif (amount_return)."""
        return {
            "uuid": str(uuid.uuid4()),
            "name": "Commande test",
            "session_id": session.id,
            "user_id": self.env.uid,
            "pricelist_id": self.config.pricelist_id.id,
            "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "state": "paid",
            "amount_total": total, "amount_tax": 0.0,
            "amount_paid": sum(p["amount"] for p in paiements), "amount_return": rendu,
            "lines": [(0, 0, {"product_id": self.produit.id, "qty": total / 12.5, "price_unit": 12.5,
                              "price_subtotal": total, "price_subtotal_incl": total, "tax_ids": []})],
            "payment_ids": [(0, 0, {"payment_method_id": self.especes.id, "name": fields.Datetime.now(), **p})
                            for p in paiements],
            **valeurs,
        }

    # --- Taux de la caisse ---------------------------------------------------------------
    def test_taux_officiel_du_jour(self):
        self.assertEqual(self.config.chantrea_taux_mode, "officiel")
        self.assertEqual(self.config.chantrea_taux_caisse, 4063)

    def test_taux_fixe(self):
        self.config.write({"chantrea_taux_mode": "fixe", "chantrea_taux_fixe": 4000})
        self.assertEqual(self.config.chantrea_taux_caisse, 4000)

    def test_sans_taux_officiel_rien_n_est_invente(self):
        self.env["res.currency.rate"].search([("currency_id", "=", self.khr.id)]).unlink()
        self.config.invalidate_recordset(["chantrea_taux_caisse"])
        self.assertEqual(self.config.chantrea_taux_caisse, 0)

    @mute_logger("odoo.sql_db")
    def test_taux_fixe_nul_refuse(self):
        with self.assertRaises(IntegrityError), self.cr.savepoint():
            self.config.write({"chantrea_taux_mode": "fixe", "chantrea_taux_fixe": 0})
            self.config.flush_recordset()

    def test_arrondi_comme_la_caisse(self):
        """Même règle que static/src/js/riels.js (testé avec Node)."""
        self.assertEqual(arrondir_riels(50787.5, 100, "haut"), 50800)
        self.assertEqual(arrondir_riels(3049, 100), 3000)
        self.assertEqual(arrondir_riels(3050, 100), 3100)
        self.assertEqual(arrondir_riels(0.1 * 3 * 1000, 100, "haut"), 300)

    # --- Chargement dans la caisse ---------------------------------------------------------
    def test_riel_et_taux_charges_dans_la_caisse(self):
        self.config.open_ui()
        session = self.config.current_session_id
        donnees = session.load_data([])
        devises = {d["name"] for d in donnees["res.currency"]}
        self.assertIn("KHR", devises)
        self.assertIn("USD", devises)
        self.assertEqual(donnees["pos.config"][0]["chantrea_taux_caisse"], 4063)
        self.assertIn("chantrea_khqr_riels", donnees["pos.payment.method"][0])
        self.assertIn("qr_code_method", donnees["pos.payment.method"][0])

    def test_noms_anglais_pour_le_ticket(self):
        """Caissière francophone : la caisse a aussi les noms anglais, écrits sur le ticket."""
        self.env["res.lang"]._activate_lang("fr_FR")
        self.produit.product_tmpl_id.update_field_translations(
            "name", {"fr_FR": "Câble HDMI (test)", "en_US": "HDMI cable (test)"})
        self.especes.update_field_translations("name", {"fr_FR": "Espèces", "en_US": "Cash"})
        self.config.open_ui()
        donnees = self.config.current_session_id.with_context(lang="fr_FR").load_data([])
        produit = next(p for p in donnees["product.template"] if p["id"] == self.produit.product_tmpl_id.id)
        self.assertEqual((produit["name"], produit["chantrea_nom_en"]), ("Câble HDMI (test)", "HDMI cable (test)"))
        methode = next(m for m in donnees["pos.payment.method"] if m["id"] == self.especes.id)
        self.assertEqual((methode["name"], methode["chantrea_nom_en"]), ("Espèces", "Cash"))
        unite = self.env.ref("uom.product_uom_unit")
        self.assertEqual(unite.with_context(lang="fr_FR").chantrea_nom_en, unite.with_context(lang="en_US").name)
        for modele in ("uom.uom", "account.tax.group"):
            self.assertIn("chantrea_nom_en", self.env[modele]._load_pos_data_fields(self.config))

    # --- Commandes et clôture --------------------------------------------------------------
    def test_riels_du_tiroir_a_la_cloture(self):
        self.config.open_ui()
        session = self.config.current_session_id
        session.set_opening_control(0, None)
        commandes = [
            # 12,50 $ payés 10 $ + 10 200 ៛ (≈ 2,51 $) ; rendu 0,01 $ : rien en riels.
            self.commande(session, 12.5, [{"amount": 12.51, "chantrea_especes_usd": 10, "chantrea_montant_khr": 10200}],
                          rendu=-0.01, chantrea_taux=4063, chantrea_rendu_khr=0),
            # 25 $ payés avec un billet de 50 $ : rendu 25 $, rien en riels.
            self.commande(session, 25.0, [{"amount": 50.0, "chantrea_especes_usd": 50}],
                          rendu=-25.0, chantrea_taux=4063, chantrea_rendu_usd=25),
            # 12,50 $ payés 20 $ : rendu 7,50 $ = 7 $ + 2 000 ៛.
            self.commande(session, 12.5, [{"amount": 20.0, "chantrea_especes_usd": 20}],
                          rendu=-7.5, chantrea_taux=4063, chantrea_rendu_usd=7, chantrea_rendu_khr=2000),
        ]
        self.env["pos.order"].sync_from_ui(commandes)
        ordres = session.order_ids
        self.assertEqual(len(ordres), 3)
        self.assertEqual(sorted(ordres.mapped("chantrea_rendu_khr")), [0, 0, 2000])
        recu = ordres.payment_ids.filtered("chantrea_montant_khr")
        self.assertEqual(recu.chantrea_montant_khr, 10200)
        self.assertEqual(recu.chantrea_especes_usd, 10)

        donnees = session.get_closing_control_data()
        riels = donnees["default_cash_details"]["chantrea_riels"]
        self.assertEqual(riels["recus"], 10200)
        self.assertEqual(riels["rendus"], 2000)
        self.assertEqual(riels["net"], 8200)
        attendu = donnees["default_cash_details"]["amount"]
        self.assertAlmostEqual(attendu, 50.0, places=2)  # 82,51 reçus − 32,51 rendus
        # Billets en dollars : 10 + 50 + 20 reçus, 25 + 7 rendus.
        self.assertAlmostEqual(riels["dollars_attendus"], 48.0, places=2)
        self.assertAlmostEqual(riels["valeur_usd"], 2.0, places=2)
        self.assertAlmostEqual(riels["taux"], 4100, places=0)
        # Compter exactement les billets attendus ne crée aucun écart.
        self.assertAlmostEqual(riels["dollars_attendus"] + riels["net"] / riels["taux"], attendu, places=2)

    def test_fond_et_comptage_en_deux_devises(self):
        """D58 : fond en dollars et en riels, attendu et écart dans chaque devise, écart signalé."""
        self.config.open_ui()
        session = self.config.current_session_id
        valeur = session.chantrea_enregistrer_fond(20, 40630)  # 20 $ + 10 $ en riels au taux de 4 063
        self.assertAlmostEqual(valeur, 30.0, places=2)
        session.set_opening_control(valeur, None)
        self.assertEqual((session.chantrea_fond_usd, session.chantrea_fond_khr), (20, 40630))
        with self.assertRaisesRegex(UserError, "already open"):
            session.chantrea_enregistrer_fond(1, 0)
        self.env["pos.order"].sync_from_ui([
            self.commande(session, 12.5, [{"amount": 12.51, "chantrea_especes_usd": 10, "chantrea_montant_khr": 10200}],
                          rendu=-0.01, chantrea_taux=4063, chantrea_rendu_khr=0),
            self.commande(session, 12.5, [{"amount": 20.0, "chantrea_especes_usd": 20}],
                          rendu=-7.5, chantrea_taux=4063, chantrea_rendu_usd=7, chantrea_rendu_khr=2000),
        ])
        riels = session.get_closing_control_data()["default_cash_details"]["chantrea_riels"]
        self.assertEqual(riels["attendus_khr"], 40630 + 8200)
        self.assertAlmostEqual(riels["dollars_attendus"], 20 + 10 + 20 - 7, places=2)
        # Tiroir exact : aucun écart.
        ecarts = session.chantrea_enregistrer_comptage(43, 48830)
        self.assertEqual((ecarts["ecart_usd"], ecarts["ecart_khr"], ecarts["ecart_valeur"]), (0, 0, 0))
        self.assertFalse(session.chantrea_ecart_signale)
        # Il manque 2 $ et 4 100 ៛ : au-delà du seuil de 2 $, signalé avec la note de clôture.
        ecarts = session.chantrea_enregistrer_comptage(41, 44730)
        self.assertEqual((ecarts["ecart_usd"], ecarts["ecart_khr"]), (-2, -4100))
        self.assertAlmostEqual(ecarts["ecart_valeur"], -3.0, delta=0.02)
        self.assertTrue(session.chantrea_ecart_signale)
        self.assertEqual((session.chantrea_compte_usd, session.chantrea_attendu_khr), (41, 48830))
        session.update_closing_control_state_session("Change given twice to a customer")
        self.assertIn("Change given twice", session.message_ids[0].body)

    def test_rapport_de_cloture(self):
        """D58 : ventes, remises, retours, paiements par moyen et tiroir en deux devises."""
        self.config.open_ui()
        session = self.config.current_session_id
        session.set_opening_control(session.chantrea_enregistrer_fond(10, 0), None)
        remise = self.commande(session, 11.25, [{"amount": 11.25, "chantrea_especes_usd": 11.25}], chantrea_taux=4063)
        remise["lines"][0][2].update({"qty": 1, "discount": 10, "price_subtotal": 11.25, "price_subtotal_incl": 11.25})
        retour = self.commande(session, -12.5, [{"amount": -12.5, "chantrea_especes_usd": -12.5}], chantrea_taux=4063)
        retour["lines"][0][2].update({"qty": -1})
        self.env["pos.order"].sync_from_ui([
            self.commande(session, 12.5, [{"amount": 12.5, "chantrea_especes_usd": 12.5}], chantrea_taux=4063),
            remise, retour])
        session.chantrea_enregistrer_comptage(21.25, 0)
        d = session._chantrea_donnees_cloture()
        self.assertEqual((d["nb_ventes"], d["total_ventes"]), (2, 23.75))
        self.assertEqual((d["nb_retours"], d["total_retours"]), (1, 12.5))
        self.assertEqual((d["nb_remises"], d["remises"]), (1, 1.25))
        self.assertEqual([(p["methode"], p["montant"]) for p in d["paiements"]], [(self.especes, 11.25)])
        html = str(self.env["ir.actions.report"]._render_qweb_html("chantrea_caisse.rapport_cloture", session.ids)[0])
        self.assertIn("Closing report", html)
        self.assertIn("Discounts given", html)
        self.assertIn("NOT CLOSED YET", html)

    def test_cloture_sans_riels(self):
        self.config.open_ui()
        session = self.config.current_session_id
        session.set_opening_control(0, None)
        self.env["pos.order"].sync_from_ui([self.commande(session, 12.5, [{"amount": 12.5}], chantrea_taux=4063)])
        riels = session.get_closing_control_data()["default_cash_details"]["chantrea_riels"]
        self.assertEqual(riels["net"], 0)
        self.assertEqual(riels["taux"], 4063)

    # --- KHQR en riels ---------------------------------------------------------------------
    def test_khqr_en_riels(self):
        partenaire = self.company.partner_id
        compte = self.env["res.partner.bank"].create({
            "acc_number": "KHQR-CAISSE-1", "partner_id": partenaire.id, "proxy_type": "bakong_id_solo",
            "proxy_value": "chantrea_test@aclb"})
        journal = self.env["account.journal"].create({
            "name": "KHQR test", "type": "bank", "code": "KHQT", "bank_account_id": compte.id})
        methode = self.env["pos.payment.method"].create({
            "name": "KHQR riels", "journal_id": journal.id, "payment_method_type": "qr_code",
            "qr_code_method": "emv_qr", "chantrea_khqr_riels": True})
        image = methode.get_qr_code(50800, "Commande 1", "", self.khr.id, False)
        self.assertTrue(image.startswith("data:image/png;base64,"))
        texte = compte._get_qr_vals("emv_qr", 50800, self.khr, False, "Commande 1", "")
        self.assertIn("5303116", texte)
        self.assertIn("540550800", texte)

    def test_khqr_reverifie_la_nuit(self):
        """D60 : état de vérification de chaque paiement KHQR ; la nuit, ceux confirmés à la main sont
        redemandés à Bakong (trouvé : vérifié ; absent : signalé)."""
        compte = self.env["res.partner.bank"].create({
            "acc_number": "KHQR-NUIT-1", "partner_id": self.company.partner_id.id, "proxy_type": "bakong_id_solo",
            "proxy_value": "chantrea_test@aclb"})
        journal = self.env["account.journal"].create({
            "name": "KHQR nuit", "type": "bank", "code": "KHQN", "bank_account_id": compte.id})
        khqr = self.env["pos.payment.method"].create({
            "name": "KHQR", "journal_id": journal.id, "payment_method_type": "qr_code", "qr_code_method": "emv_qr"})
        self.config.payment_method_ids |= khqr
        self.config.open_ui()
        session = self.config.current_session_id
        session.set_opening_control(0, None)

        def paye_par_khqr(**valeurs):
            commande = self.commande(session, 12.5, [{"amount": 12.5}], chantrea_taux=4063)
            commande["payment_ids"][0][2].update({"payment_method_id": khqr.id, **valeurs})
            return commande

        # « a » : payé et vérifié par Bakong à la caisse (le serveur l'a noté) ; « d » : la caisse prétend qu'il est
        # vérifié, sans vérification du serveur (audit du lot 16) ; « e » : un paiement réel réutilisé.
        Verification = self.env["chantrea.khqr.verification"]
        Verification._noter(khqr, "a" * 32, {"hash": "hash-caisse", "payeur": "client@aba"}, 12.5, khqr.journal_id.currency_id.id or self.company.currency_id.id)
        Verification._noter(khqr, "e" * 32, {"hash": "hash-e"}, 12.5, self.company.currency_id.id)
        self.env["pos.order"].sync_from_ui([
            paye_par_khqr(transaction_id="hash-caisse", chantrea_khqr_md5="a" * 32),
            paye_par_khqr(chantrea_khqr_md5="b" * 32),
            paye_par_khqr(chantrea_khqr_md5="c" * 32),
            self.commande(session, 12.5, [{"amount": 12.5}], chantrea_taux=4063),  # espèces : pas de KHQR
        ])
        caissier = new_test_user(self.env, login="caissier_khqr", groups="base.group_user,point_of_sale.group_pos_user",
                                 company_id=self.company.id)
        self.env["pos.order"].with_user(caissier).sync_from_ui([
            paye_par_khqr(transaction_id="faux", chantrea_khqr_md5="d" * 32, chantrea_khqr_etat="bakong"),
            paye_par_khqr(chantrea_khqr_md5="e" * 32),
            paye_par_khqr(chantrea_khqr_md5="e" * 32),
        ])
        paiements = session.order_ids.payment_ids
        etats = {p.chantrea_khqr_md5: p.chantrea_khqr_etat for p in paiements if p.chantrea_khqr_md5 != "e" * 32}
        self.assertEqual(etats, {"a" * 32: "bakong", "b" * 32: "manuel", "c" * 32: "manuel", "d" * 32: "manuel",
                                 False: False}, "état « bakong » envoyé par la caisse : ignoré")
        faux = paiements.filtered(lambda p: p.chantrea_khqr_md5 == "d" * 32)
        faux.with_user(caissier).write({"chantrea_khqr_etat": "bakong", "chantrea_khqr_md5": False})
        self.assertEqual((faux.chantrea_khqr_etat, faux.chantrea_khqr_md5), ("manuel", "d" * 32),
                         "état et empreinte : écrits par le serveur seulement")
        self.assertEqual(sorted(paiements.filtered(lambda p: p.chantrea_khqr_md5 == "e" * 32).mapped("chantrea_khqr_etat")),
                         ["bakong", "manuel"], "un paiement réel ne couvre qu'une vente")
        paiements = paiements.filtered(lambda p: p.chantrea_khqr_md5 not in ("d" * 32, "e" * 32))
        # Sans jeton, la nuit ne fait rien ; avec, elle interroge Bakong pour les paiements de plus de 2 h.
        paiements.flush_recordset()
        self.env.cr.execute("UPDATE pos_payment SET create_date = now() - interval '5 hours' WHERE id IN %s",
                            [tuple(paiements.ids)])
        paiements.invalidate_recordset(["create_date"])
        self.env["pos.payment"]._cron_chantrea_reverifier_khqr()
        self.assertEqual(paiements.filtered(lambda p: p.chantrea_khqr_md5 == "b" * 32).chantrea_khqr_etat, "manuel")
        parametres = self.env["ir.config_parameter"].sudo()
        parametres.set_param("chantrea_caisse.bakong_token", "jeton-de-test")

        def bakong(url, json=None, **kwargs):
            reponse = MagicMock(status_code=200)
            if json["md5"] == "b" * 32:
                reponse.json.return_value = {"responseCode": 0, "data": {
                    "hash": "hash-nuit", "fromAccountId": "client@aba", "toAccountId": "chantrea_test@aclb",
                    "currency": "USD", "amount": 12.5}}
            else:
                reponse.json.return_value = {"responseCode": 1, "errorCode": 1, "data": None}
            return reponse

        with patch("odoo.addons.chantrea_caisse.models.pos_payment_method.requests.post", side_effect=bakong) as post:
            self.env["pos.payment"]._cron_chantrea_reverifier_khqr()
        self.assertEqual(post.call_count, 2, "seulement les paiements confirmés à la main")
        trouve = paiements.filtered(lambda p: p.chantrea_khqr_md5 == "b" * 32)
        self.assertEqual((trouve.chantrea_khqr_etat, trouve.transaction_id, trouve.chantrea_khqr_payeur),
                         ("bakong", "hash-nuit", "client@aba"))
        absent = paiements.filtered(lambda p: p.chantrea_khqr_md5 == "c" * 32)
        self.assertEqual(absent.chantrea_khqr_etat, "introuvable")
        self.assertIn("Check it in the banking app", absent.pos_order_id.message_ids[0].body)

    def test_khqr_en_riels_reserve_aux_qr_codes(self):
        with self.assertRaises(ValidationError):
            self.especes.chantrea_khqr_riels = True


@tagged("post_install", "-at_install", "chantrea")
class TestVerificationBakong(TransactionCase):
    """Paiement KHQR vérifié auprès de l'API Bakong (réponses simulées, aucun appel réel)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.usd, cls.khr = cls.env.ref("base.USD"), cls.env.ref("base.KHR")
        cls.env.company.city = "Kampot"
        compte = cls.env["res.partner.bank"].create({
            "acc_number": "KHQR-BAKONG-1", "partner_id": cls.env.company.partner_id.id,
            "proxy_type": "bakong_id_solo", "proxy_value": "chantrea_test@aclb"})
        journal = cls.env["account.journal"].create({
            "name": "KHQR Bakong", "type": "bank", "code": "KHQB", "bank_account_id": compte.id})
        cls.methode = cls.env["pos.payment.method"].create({
            "name": "KHQR", "journal_id": journal.id, "payment_method_type": "qr_code",
            "qr_code_method": "emv_qr"})
        cls.md5 = "0123456789abcdef0123456789abcdef"

    def activer(self):
        parametres = self.env["ir.config_parameter"].sudo()
        parametres.set_param("chantrea_caisse.bakong_token", "jeton-de-test")
        parametres.set_param("chantrea_caisse.bakong_url", "https://sit-api-bakong.nbc.gov.kh/")

    def bakong(self, statut=200, corps=None, exception=None):
        """Remplace l'appel HTTP ; renvoie le simulacre pour vérifier la requête."""
        reponse = MagicMock(status_code=statut, text=json.dumps(corps))
        reponse.json.return_value = corps
        simulacre = patch(
            "odoo.addons.chantrea_caisse.models.pos_payment_method.requests.post",
            side_effect=exception, return_value=reponse)
        return simulacre

    def transaction(self, **valeurs):
        return {"responseCode": 0, "responseMessage": "Getting transaction successfully.", "errorCode": None,
                "data": {"hash": "abc123", "fromAccountId": "client@aba", "toAccountId": "chantrea_test@aclb",
                         "currency": "USD", "amount": 12.5, **valeurs}}

    def test_qr_et_empreinte_du_meme_texte(self):
        textes = []
        rapport = type(self.env["ir.actions.report"])
        origine = rapport.barcode

        def espion(modele, *args, **kwargs):
            textes.append(kwargs["value"])
            return origine(modele, *args, **kwargs)

        with patch.object(rapport, "barcode", espion):
            khqr = self.methode.chantrea_qr_khqr(12.5, "Commande 00001", self.usd.id)
        self.assertTrue(khqr["qr"].startswith("data:image/png;base64,"))
        self.assertEqual(len(textes), 1)
        self.assertEqual(khqr["md5"], hashlib.md5(textes[0].encode()).hexdigest())
        self.assertIn("540512.50", textes[0])
        self.assertFalse(khqr["verification"])
        self.activer()
        self.assertTrue(self.methode.chantrea_qr_khqr(12.5, "Commande 00001", self.usd.id)["verification"])

    def test_sans_jeton_pas_d_appel(self):
        with self.bakong() as post:
            self.assertEqual(self.methode.chantrea_verifier_khqr(self.md5, 12.5, self.usd.id), {"etat": "inactif"})
        post.assert_not_called()

    def test_paiement_recu(self):
        self.activer()
        with self.bakong(corps=self.transaction()) as post:
            resultat = self.methode.chantrea_verifier_khqr(self.md5, 12.5, self.usd.id)
        self.assertEqual(resultat, {"etat": "paye", "hash": "abc123", "payeur": "client@aba"})
        args, kwargs = post.call_args
        self.assertEqual(args[0], "https://sit-api-bakong.nbc.gov.kh/v1/check_transaction_by_md5")
        self.assertEqual(kwargs["json"], {"md5": self.md5})
        self.assertEqual(kwargs["headers"]["Authorization"], "Bearer jeton-de-test")
        self.assertTrue(kwargs["timeout"])

    def test_paiement_en_riels(self):
        self.activer()
        with self.bakong(corps=self.transaction(currency="KHR", amount=50800)):
            resultat = self.methode.chantrea_verifier_khqr(self.md5, 50800, self.khr.id)
        self.assertEqual(resultat["etat"], "paye")

    def test_pas_encore_paye(self):
        self.activer()
        corps = {"responseCode": 1, "responseMessage": "Transaction could not be found. Please check and try again.",
                 "errorCode": 1, "data": None}
        with self.bakong(corps=corps):
            self.assertEqual(self.methode.chantrea_verifier_khqr(self.md5, 12.5, self.usd.id), {"etat": "attente"})

    @mute_logger("odoo.addons.chantrea_caisse.models.pos_payment_method")
    def test_paiement_qui_ne_correspond_pas(self):
        self.activer()
        for ecart in ({"amount": 12.0}, {"currency": "KHR"}, {"toAccountId": "autre@aclb"}, {"amount": None}):
            with self.subTest(ecart=ecart), self.bakong(corps=self.transaction(**ecart)):
                self.assertEqual(self.methode.chantrea_verifier_khqr(self.md5, 12.5, self.usd.id)["etat"], "ecart")

    @mute_logger("odoo.addons.chantrea_caisse.models.pos_payment_method")
    def test_erreurs(self):
        self.activer()
        cas = {
            "jeton refusé": {"statut": 401, "corps": {"message": "Unauthorized"}},
            "erreur serveur": {"statut": 500, "corps": None},
            "injoignable": {"exception": requests.ConnectionError("pas de réseau")},
        }
        for nom, simulation in cas.items():
            with self.subTest(nom), self.bakong(**simulation):
                resultat = self.methode.chantrea_verifier_khqr(self.md5, 12.5, self.usd.id)
            self.assertEqual(resultat["etat"], "erreur")
            self.assertTrue(resultat["message"])
        with self.bakong() as post:
            self.assertEqual(self.methode.chantrea_verifier_khqr("pas-une-empreinte", 12.5, self.usd.id)["etat"], "erreur")
        post.assert_not_called()
