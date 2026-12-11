"""Ventes reçues de la caisse : délivrances enregistrées, écarts signalés sans refuser la vente (D10)."""
import ast
import html
import json
import re
import uuid

from odoo.tests import tagged

from ..models.hr_employee import jeton_validation
from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestVente(VenteCaisseCase):

    def test_vente_libre(self):
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])])
        self.assertEqual(commande.state, "paid")
        self.assertFalse(commande.chantrea_a_verifier)
        self.assertFalse(self.activites(commande))

    def test_vente_sur_ordonnance(self):
        delivrance = self.delivrance()
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "PROCHE")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        enregistree = commande.chantrea_delivrance_ids
        self.assertEqual(len(enregistree), 1)
        self.assertEqual(commande.lines.chantrea_delivrance_id, enregistree, "ligne reliée par son uuid")
        self.assertEqual(enregistree.employe_validateur_id, self.sokha)
        self.assertEqual(enregistree.pharmacie_id, self.pp)
        self.assertEqual(enregistree.company_id, self.pp.company_id)
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_ordonnance_facultative_par_defaut(self):
        """Au Cambodge, l'ordonnance n'est souvent pas présentée : par défaut, vente sans ordonnance
        acceptée sans écart (D33) ; les stupéfiants restent sur ordonnance."""
        self.assertEqual(self.env.company.root_id.chantrea_ordonnance_mode, "facultative")
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")])])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        self.assertIn("without a prescription", commande.chantrea_anomalie)

    def test_stupefiants_sans_controle_si_desactive(self):
        self.env.company.root_id.write({"chantrea_ordonnance_mode": "aucune", "chantrea_stupefiant_ordonnance": False})
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_ordonnance_manquante_signalee_sans_refuser_la_vente(self):
        """Ordonnance obligatoire, vente faite hors ligne sans ordonnance : enregistrée, mais signalée."""
        self.env.company.root_id.chantrea_ordonnance_mode = "obligatoire"
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")])])
        self.assertEqual(commande.state, "paid")
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertIn("without a prescription", commande.chantrea_anomalie)
        self.assertFalse(self.activites(commande), "plus d'activité par vente (D121)")
        self.assertEqual(commande.chantrea_ecart_ids.mapped("cause"), ["delivrance"])
        self.assertIn("without a prescription", commande.message_ids[:1].body)

    def test_vente_signalee_visible_du_pharmacien(self):
        """La vente signalée se trouve (filtre « To check ») et montre son anomalie et ses délivrances."""
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        self.assertTrue(commande.chantrea_a_verifier)
        Commande = self.env["pos.order"].with_user(self.pharmacien_pp)
        vues = Commande.get_views([(False, "form"), (False, "list"), (False, "search")])["views"]
        self.assertIn("chantrea-anomalie", vues["form"]["arch"], "bandeau de l'anomalie")
        self.assertIn('name="chantrea_pharmacie"', vues["form"]["arch"], "onglet du contrôle, pour le pharmacien")
        self.assertIn("chantrea_a_verifier", vues["list"]["arch"])
        filtre = re.search(r'<filter[^>]*name="chantrea_a_verifier"[^>]*domain="([^"]+)"', vues["search"]["arch"])
        self.assertTrue(filtre, "filtre « To check »")
        self.assertIn(commande, Commande.search(ast.literal_eval(html.unescape(filtre.group(1)))))
        self.assertIn("without a prescription", commande.with_user(self.pharmacien_pp).chantrea_anomalie)

    def test_medicament_sans_lot_signale(self):
        """Un médicament suivi par lot vendu sans lot (vide ou absent) est signalé, sans « lot False »."""
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        sans_lot = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])
        sans_lot[0]["pack_lot_ids"] = []
        commande = self.commande([sans_lot])
        self.assertIn("sold without a lot number", commande.chantrea_anomalie)
        lot_vide = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])
        lot_vide[0]["pack_lot_ids"] = [[0, 0, {"lot_name": False}]]
        commande = self.commande([lot_vide])
        self.assertIn("sold without a lot number", commande.chantrea_anomalie)
        self.assertNotIn("False", commande.chantrea_anomalie)

    def test_stupefiant_jamais_sur_derogation(self):
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertIn("narcotic or psychotropic sold on an exception", commande.chantrea_anomalie)

    def test_signalement_dans_la_langue_du_pharmacien(self):
        """L'écart et le rappel sont écrits dans la langue du pharmacien responsable, pas dans celle de la
        caisse (défaut vu en préparant les guides : rappels en français pour un pharmacien anglophone)."""
        self.env["res.lang"]._activate_lang("fr_FR")
        self.pharmacien_pp.lang = "fr_FR"
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        self.assertNotEqual(self.env.lang, "fr_FR")  # vente enregistrée dans une autre langue
        commande = self.commande(
            [self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")], delivrance_uuid=delivrance["uuid"])],
            [delivrance])
        self.assertIn("stupéfiant ou psychotrope vendu par dérogation", commande.chantrea_anomalie)
        self.assertIn("stupéfiant ou psychotrope vendu par dérogation", " ".join(commande.chantrea_ecart_ids.mapped("texte")))
        self.assertIn("delivrance", commande.chantrea_ecart_ids.mapped("cause"))

    def test_validation_par_un_non_pharmacien(self):
        delivrance = self.delivrance(employe_validateur_id=self.dara.id)
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertIn("not approved by a pharmacist", commande.chantrea_anomalie)

    def test_derogation_motivee_acceptee(self):
        delivrance = self.delivrance(type="derogation", motif_derogation="Renouvellement, patient suivi",
                                     numero_ordonnance=False, prescripteur_nom=False, date_ordonnance=False)
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_lot_perime_signale(self):
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])])
        self.assertIn("was expired when sold", commande.chantrea_anomalie)

    def test_lot_rappele_signale(self):
        """Vente hors ligne d'un lot rappelé entre-temps : gardée, signalée au pharmacien (D10, D54)."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        lot.chantrea_rappele = True
        commande = self.commande([self.ligne(self.paracetamol, lot)])
        self.assertEqual(commande.state, "paid")
        self.assertIn("is recalled", commande.chantrea_anomalie)
        self.assertEqual(commande.chantrea_ecart_ids.mapped("cause"), ["lot"])

    def test_ecart_de_caisse_signale_au_pharmacien(self):
        """D58 : un écart de caisse au-delà du seuil arrive au pharmacien responsable."""
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)])
        attendu = self.session.get_closing_control_data()["default_cash_details"]["chantrea_riels"]["dollars_attendus"]
        self.session.employee_id = self.sokha  # employé connecté à la caisse (pos_hr)
        self.session.chantrea_enregistrer_comptage(attendu + 5, 0)
        self.assertTrue(self.session.chantrea_ecart_signale)
        self.assertEqual((self.session.chantrea_responsable_id, self.session.chantrea_ecart_absolu), (self.sokha, 5))
        self.assertEqual(self.session.chantrea_pharmacie_id, self.pp)
        self.session.employee_id = False  # la caisse déconnecte l'employé avant de clôturer : responsable gardé
        self.session.update_closing_control_state_session("Found a 5 $ note under the till")
        activite = self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
            ("summary", "ilike", self.session.name)])
        self.assertEqual(activite.user_id, self.pharmacien_pp)
        self.assertIn("5 $ note", str(activite.note))

    def test_khqr_introuvable_signale_au_pharmacien(self):
        """D60 : un paiement KHQR que Bakong ne connaît pas arrive au pharmacien responsable."""
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        paiement = commande.payment_ids[:1]
        paiement.chantrea_khqr_etat = "introuvable"
        paiement._chantrea_signaler_khqr()
        activite = self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id), ("summary", "ilike", "KHQR")])
        self.assertEqual(activite.user_id, self.pharmacien_pp)
        self.assertIn(commande.name, str(activite.note))

    def test_remise_et_retour_sans_accord_signales(self):
        """D61 : remise au-delà de 10 % et retour sans accord d'un pharmacien : signalés, jamais refusés."""
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)
        ligne.update(discount=20, price_subtotal=0.4, price_subtotal_incl=0.4)
        commande = self.commande([(ligne, None)])
        self.assertEqual(commande.state, "paid")
        self.assertIn("Discount of 20", commande.chantrea_anomalie)
        self.assertEqual((commande.chantrea_remise_max_ligne, round(commande.chantrea_remise_montant, 2)), (20, 0.1))
        retour, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], -2)
        commande = self.commande([(retour, None)])
        self.assertTrue(commande.chantrea_est_retour)
        self.assertIn("Refund without a pharmacist's approval", commande.chantrea_anomalie)

    def test_remise_approuvee_par_un_pharmacien(self):
        """D61 : accord du pharmacien vérifié par le serveur (jeton lié à la vente) ; lignes effacées journalisées."""
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)
        ligne.update(discount=20, price_subtotal=0.4, price_subtotal_incl=0.4)
        uuid_commande = str(uuid.uuid4())
        effacees = json.dumps([{"produit": "Paracetamol", "qte": 5, "prix": 0.05, "employe": "Dara"},
                               {"produit": "Vitamin C", "qte": 1, "prix": 1.5, "employe": "Dara"}])
        commande = self.commande(
            [(ligne, None)], uuid_commande=uuid_commande, chantrea_accord_employe_id=self.sokha.id,
            chantrea_accord_motif="Regular customer", chantrea_lignes_effacees=effacees,
            chantrea_accord_plafond="20.00|0.00",
            chantrea_accord_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id, "accord", "20.00|0.00"))
        self.assertTrue(commande.chantrea_accord_verifie)
        self.assertFalse(commande.chantrea_accord_jeton, "jeton jamais conservé")
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        self.assertEqual(commande.chantrea_nb_lignes_effacees, 2)
        # Jeton d'une autre vente : accord non vérifié, signalé.
        commande = self.commande(
            [(dict(ligne, uuid=str(uuid.uuid4())), None)], chantrea_accord_employe_id=self.sokha.id,
            chantrea_accord_motif="Regular customer", chantrea_accord_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id))
        self.assertFalse(commande.chantrea_accord_verifie)
        self.assertIn("without the server checking", commande.chantrea_anomalie)

    def test_prix_baisse_a_la_main(self):
        """R10 (audit du lot 16) : un prix baissé à la caisse au lieu d'une remise est signalé ; le prix du tarif non."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        ligne, _d = self.ligne(self.paracetamol, lot, 10)
        self.assertFalse(self.commande([(ligne, None)]).chantrea_a_verifier)
        ligne, _d = self.ligne(self.paracetamol, lot, 10)
        ligne.update(price_unit=0.01, price_subtotal=0.1, price_subtotal_incl=0.1)
        commande = self.commande([(ligne, None)])
        self.assertIn("Price lowered at the till", commande.chantrea_anomalie)

    def test_accord_lie_a_ce_qui_est_approuve(self):
        """S21 (audit du lot 16) : le jeton d'une délivrance ne vaut pas accord de remise ; un accord donné pour
        20 % ne couvre pas 100 % ; changer l'approbateur sans jeton fait tomber la vérification."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        ligne, _d = self.ligne(self.paracetamol, lot, 10)
        ligne.update(discount=20, price_subtotal=0.4, price_subtotal_incl=0.4)
        uuid_commande = str(uuid.uuid4())
        commande = self.commande(
            [(ligne, None)], uuid_commande=uuid_commande, chantrea_accord_employe_id=self.sokha.id,
            chantrea_accord_motif="x", chantrea_accord_plafond="20.00|0.00",
            chantrea_accord_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id))
        self.assertFalse(commande.chantrea_accord_verifie, "jeton de délivrance")
        ligne, _d = self.ligne(self.paracetamol, lot, 10)
        ligne.update(discount=100, price_subtotal=0, price_subtotal_incl=0)
        uuid_commande = str(uuid.uuid4())
        commande = self.commande(
            [(ligne, None)], uuid_commande=uuid_commande, chantrea_accord_employe_id=self.sokha.id,
            chantrea_accord_motif="x", chantrea_accord_plafond="20.00|0.00",
            chantrea_accord_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id, "accord", "20.00|0.00"))
        self.assertTrue(commande.chantrea_accord_verifie)
        self.assertIn("larger than what", commande.chantrea_anomalie)
        commande.write({"chantrea_accord_employe_id": self.dara.id})
        self.assertFalse(commande.chantrea_accord_verifie)
        commande.with_user(self.caissier_pp).write({"chantrea_a_verifier": False, "chantrea_anomalie": False})
        self.assertTrue(commande.chantrea_a_verifier and commande.chantrea_anomalie, "valeurs du caissier ignorées")

    def test_alerte_retours_hebdomadaire(self):
        """D61 : un employé dont les retours dépassent 5 % de ses ventes est signalé aux managers."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        for _i in range(2):
            vente, _d = self.ligne(self.paracetamol, lot, 40)
            self.commande([(vente, None)], employee_id=self.dara.id)
        for _i in range(2):
            retour, _d = self.ligne(self.paracetamol, lot, -4)
            self.commande([(retour, None)], employee_id=self.dara.id)
        self.env["pos.order"]._cron_chantrea_alerte_retours()
        alerte = self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id), ("user_id", "=", self.manager.id),
            ("summary", "ilike", "Dara")])
        self.assertEqual(len(alerte), 1, "retours : 0,40 $ pour 4 $ de ventes, 10 %")

    def test_posologie_enregistree_sur_la_ligne(self):
        """D63 : la posologie saisie à la caisse est enregistrée sur la ligne de vente."""
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 6)
        ligne.update(chantrea_poso_quantite=1, chantrea_poso_unite="tablet", chantrea_poso_matin=True,
                     chantrea_poso_soir=True, chantrea_poso_repas="apres", chantrea_poso_duree=3,
                     chantrea_poso_note="Drink water")
        commande = self.commande([(ligne, None)])
        vendue = commande.lines
        self.assertEqual((vendue.chantrea_poso_quantite, vendue.chantrea_poso_unite, vendue.chantrea_poso_duree),
                         (1, "tablet", 3))
        self.assertTrue(vendue.chantrea_poso_matin and vendue.chantrea_poso_soir and not vendue.chantrea_poso_midi)
        self.assertIn("chantrea_poso_duree", self.env["pos.order.line"]._load_pos_data_fields(self.caisse))
        self.assertIn("chantrea_poso_unite", self.env["product.template"]._load_pos_data_fields(self.caisse))

    def test_visa_en_blocage(self):
        self.env.company.root_id.chantrea_controle_visa = "blocage"
        self.paracetamol.chantrea_visa_numero = False
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        self.assertIn("valid Ministry registration", commande.chantrea_anomalie)

    def test_brouillon_renvoye_sans_doublon(self):
        """Commande brouillon synchronisée deux fois (hors ligne puis en ligne) : une seule délivrance."""
        delivrance = self.delivrance()
        ligne = self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], delivrance_uuid=delivrance["uuid"])
        uuid_commande = str(uuid.uuid4())
        self.commande([ligne], [delivrance], etat="draft", uuid_commande=uuid_commande)
        commande = self.commande([ligne], [dict(delivrance, numero_ordonnance="RX-2")], uuid_commande=uuid_commande)
        self.assertEqual(len(commande.chantrea_delivrance_ids), 1)
        self.assertEqual(commande.chantrea_delivrance_ids.numero_ordonnance, "RX-2")
        self.assertEqual(commande.state, "paid")
