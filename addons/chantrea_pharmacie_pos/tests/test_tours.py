"""Tours de la caisse de pharmacie (navigateur : image de test, docker-compose.test.yml)."""
from datetime import timedelta

from odoo import fields
from odoo.tests import HttpCase, new_test_user, tagged

from .common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursCaisse(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Double authentification par courriel : pas pendant ce test (transaction annulée ensuite).
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        # Manager de la pharmacie, interface en anglais (libellés des utilitaires de tours d'Odoo).
        cls.utilisateur_tour = new_test_user(
            cls.env, login="tour_pharmacie", groups="chantrea_pharmacie.groupe_manager,hr.group_hr_user",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, (cls.pp.company_id | cls.mere).ids)],
            lang="en_US", tz="Asia/Phnom_Penh")
        # Moyen « Cash » nommé en anglais (créé dans la langue de la base, le français).
        cls.caisse.payment_method_ids.filtered("is_cash_count").with_context(lang="en_US").name = "Cash"
        cls.pp.nom_km = "ឱសថស្ថាន (test)"
        cls.pp.write({"chantrea_taux_mode": "fixe", "chantrea_taux_fixe": 4000})
        unite = cls.env.ref("uom.product_uom_unit")
        boite = cls.env["uom.uom"].create({"name": "Box of 30 (test)", "relative_factor": 30, "relative_uom_id": unite.id})
        cls.paracetamol.product_tmpl_id.uom_ids = boite
        cls.thermometre = cls.env["product.product"].create({
            "name": "Thermometer (test)", "list_price": 2.50, "available_in_pos": True, "taxes_id": [(5, 0, 0)]})

    def lancer(self, tour, login="tour_pharmacie"):
        self.start_tour(f"/pos/ui/{self.caisse.id}", tour, login=login)
        return self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid")

    def test_pharmacien_sans_code_de_validation(self):
        """Repli sur le PIN de la caisse (D43) : la vente passe, la délivrance est signalée."""
        self.sokha.sudo().chantrea_code_validation_hash = False
        commande = self.lancer("ChantreaPharmacieSansCodeDeValidation")
        self.assertFalse(commande.chantrea_delivrance_ids.validation_verifiee)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertIn("validation code", commande.chantrea_anomalie)

    def test_vente_sur_ordonnance_par_un_caissier(self):
        """Un utilisateur qui n'a que le rôle « Assistant / Cashier » (ni stock, ni gestion de la caisse)
        ouvre la caisse et vend sur ordonnance : lots, délivrance, PIN du pharmacien."""
        new_test_user(self.env, login="tour_caissier", groups="chantrea_pharmacie.groupe_assistant",
                      company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)],
                      lang="en_US", tz="Asia/Phnom_Penh")
        commande = self.lancer("ChantreaPharmacieVenteOrdonnance", login="tour_caissier")
        # Le diazépam reprend l'ordonnance avec un nouvel accord : sa propre saisie, vérifiée (lot 37, D159).
        delivrances = commande.chantrea_delivrance_ids
        self.assertEqual(set(delivrances.mapped("numero_ordonnance")), {"RX-TOUR-1"})
        self.assertEqual(len(delivrances), 2)
        self.assertTrue(all(delivrances.mapped("validation_verifiee")))
        self.assertEqual(commande.picking_ids.state, "done")
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_vente_hors_ligne_rejouee_au_retour_du_reseau(self):
        """Réseau coupé en pleine vente sur ordonnance (D114) : le code ne peut pas être vérifié, le PIN de la
        caisse sert de repli, la vente est gardée et rejouée au retour du réseau, signalée au pharmacien."""
        commande = self.lancer("ChantreaPharmacieVenteHorsLigne")
        delivrance = commande.chantrea_delivrance_ids
        self.assertEqual(len(commande), 1)
        self.assertEqual(delivrance.numero_ordonnance, "RX-OFF-1")
        self.assertEqual(delivrance.employe_validateur_id, self.sokha)
        self.assertFalse(delivrance.validation_verifiee)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertEqual(commande.picking_ids.state, "done")

    def test_derogation_hors_ligne(self):
        """Dérogation sans ordonnance, réseau coupé : approuvée au PIN de la caisse, gardée, signalée (D10, D43)."""
        self.env.company.root_id.chantrea_ordonnance_mode = "obligatoire"  # sinon la vente sans ordonnance est permise
        commande = self.lancer("ChantreaPharmacieDerogationHorsLigne")
        delivrance = commande.chantrea_delivrance_ids
        self.assertEqual((delivrance.type, delivrance.motif_derogation), ("derogation", "Renouvellement OFF-DER"))
        self.assertFalse(delivrance.validation_verifiee)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertEqual(commande.picking_ids.state, "done")

    def test_stupefiant_hors_ligne(self):
        """Stupéfiant sur ordonnance, réseau coupé : jamais de dérogation, PIN de la caisse, vente signalée."""
        commande = self.lancer("ChantreaPharmacieStupefiantHorsLigne")
        delivrance = commande.chantrea_delivrance_ids
        self.assertEqual((delivrance.type, delivrance.numero_ordonnance), ("ordonnance", "RX-OFF-STUP"))
        self.assertEqual(commande.lines.product_id, self.diazepam)
        self.assertFalse(delivrance.validation_verifiee)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertEqual(commande.picking_ids.state, "done")

    def test_stock_hors_ligne_diminue_des_ventes_payees(self):
        """Lot 37 (D156) : hors ligne, la caisse déduit ses ventes payées de son instantané ; la seconde vente prend
        le lot suivant au lieu du lot vidé par la première."""
        self.lancer("ChantreaPharmacieStockHorsLigne")
        self.env.invalidate_all()
        commandes = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid")
        lots = sorted(commandes.lines.pack_lot_ids.mapped("lot_name"))
        self.assertEqual(lots, sorted([self.lots[(self.paracetamol, "PROCHE")].name,
                                       self.lots[(self.paracetamol, "LOIN")].name]))
        for commande in commandes:
            self.assertNotIn("beyond the pharmacy's stock", commande.chantrea_anomalie or "")

    def test_vente_libre(self):
        commande = self.lancer("ChantreaPharmacieVenteLibre")
        self.assertEqual(len(commande), 1)
        self.assertEqual(commande.lines.pack_lot_ids.lot_name, self.lots[(self.paracetamol, "PROCHE")].name)
        self.assertFalse(commande.chantrea_a_verifier)

    def test_vente_sur_ordonnance_validee_par_pin(self):
        commande = self.lancer("ChantreaPharmacieVenteOrdonnance")
        # Le diazépam (stupéfiant) reprend l'ordonnance avec un nouvel accord : sa propre saisie (lot 37, D159).
        delivrances = commande.chantrea_delivrance_ids
        self.assertEqual(len(delivrances), 2)
        self.assertEqual(set(delivrances.mapped("numero_ordonnance")), {"RX-TOUR-1"})
        self.assertEqual(delivrances.employe_validateur_id, self.sokha)
        self.assertEqual(commande.lines.chantrea_delivrance_id, delivrances, "une saisie par médicament")
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_paiement_mixte_dollars_et_riels(self):
        commande = self.lancer("ChantreaPharmacieMixteUsdKhr")
        especes = commande.payment_ids.filtered(lambda p: not p.is_change)
        self.assertEqual(especes.chantrea_especes_usd, 3.0)
        self.assertEqual(especes.chantrea_montant_khr, 2100)
        self.assertEqual(commande.chantrea_taux, 4000)
        self.assertEqual(commande.chantrea_rendu_usd, 1.0)
        self.assertEqual(commande.chantrea_rendu_khr, 100, "3 $ + 2 100 ៛ pour 2,50 $ : 1 $ + 100 ៛ rendus")

    def test_vente_sans_ordonnance_et_par_boite(self):
        commande = self.lancer("ChantreaPharmacieSansOrdonnanceBoite")
        lignes = {ligne.product_id: ligne for ligne in commande.lines}
        self.assertEqual(lignes[self.paracetamol].qty, 30, "une boîte de 30 comprimés")
        self.assertFalse(lignes[self.amoxicilline].chantrea_delivrance_id, "vendu sans ordonnance")
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_fin_de_lot(self):
        commande = self.lancer("ChantreaPharmacieFinDeLot")
        par_lot = {ligne.pack_lot_ids.lot_name: ligne.qty for ligne in commande.lines}
        self.assertEqual(par_lot, {self.lots[(self.paracetamol, "PROCHE")].name: 30,
                                   self.lots[(self.paracetamol, "LOIN")].name: 15},
                         "30 du lot qui périme le premier, le reste du suivant")
        self.assertAlmostEqual(commande.amount_total, 45 * self.paracetamol.list_price, places=2)
        self.assertFalse(self.env["stock.quant"].search([("product_id", "=", self.paracetamol.id),
                                                         ("quantity", "<", 0)]), "aucun lot négatif")

    def test_alerte_allergie(self):
        j01 = self.env.ref("chantrea_pharmacie.classe_atc_j01")
        self.amoxicilline.product_tmpl_id.chantrea_classe_id = j01
        self.env["res.partner"].create({"name": "Sok Dara (patient test)", "chantrea_consentement_sante": True,
                                        "chantrea_allergie_classe_ids": [(6, 0, j01.ids)]})
        commande = self.lancer("ChantreaPharmacieAllergie")
        self.assertEqual(commande.partner_id.name, "Sok Dara (patient test)")
        self.assertEqual(commande.lines.product_id, self.amoxicilline, "vendu après l'alerte, sur décision")

    def test_cloture_en_deux_devises(self):
        """D58 : fond et comptage en dollars et en riels, écart par devise, motif exigé au-delà de 2 $."""
        # Clôturer la caisse est réservé aux managers (pos_hr) : un employé du manager de la pharmacie.
        self.pointer(self.env["hr.employee"].create({
            "name": "Vibol (manager test)", "company_id": self.pp.company_id.id, "user_id": self.utilisateur_tour.id,
            "pin": "9999", "chantrea_code_validation": "246810"}))
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaPharmacieClotureDeuxDevises", login="tour_pharmacie")
        self.env.invalidate_all()  # écrit par le navigateur, pas par cet environnement
        session = self.env["pos.session"].search([("config_id", "=", self.caisse.id), ("state", "=", "closed")])
        self.assertEqual((session.chantrea_fond_usd, session.chantrea_fond_khr), (20, 40000))
        self.assertEqual((session.chantrea_compte_usd, session.chantrea_compte_khr), (22.5, 28000))
        self.assertEqual((session.chantrea_ecart_usd, session.chantrea_ecart_khr), (0, -12000))
        self.assertTrue(session.chantrea_ecart_signale)
        self.assertIn("Riels given back twice", session.closing_notes)
        self.assertEqual(session.chantrea_responsable_id.name, "Vibol (manager test)", "l'employé qui a clôturé (D59)")
        self.assertTrue(session.chantrea_responsable_verifie, "confirmé par son code de validation (R9)")

    def test_remise_approuvee_par_la_pharmacienne(self):
        """D61 : remise au-delà de 10 % approuvée par le code de validation, ligne effacée journalisée."""
        commandes = self.lancer("ChantreaPharmacieRemiseAccord")
        self.assertEqual(len(commandes), 1)
        self.assertEqual((commandes.chantrea_accord_employe_id, commandes.chantrea_accord_verifie), (self.sokha, True))
        self.assertEqual(commandes.chantrea_accord_motif, "Regular customer")
        self.assertEqual(commandes.chantrea_nb_lignes_effacees, 1)
        self.assertFalse(commandes.chantrea_a_verifier, commandes.chantrea_anomalie)

    def test_posologie(self):
        """D63 : posologie habituelle préremplie, modifiée à la caisse, enregistrée et imprimée."""
        self.paracetamol.product_tmpl_id.write({
            "chantrea_poso_quantite": 1, "chantrea_poso_unite": "tablet", "chantrea_poso_matin": True,
            "chantrea_poso_soir": True, "chantrea_poso_repas": "apres", "chantrea_poso_duree": 3})
        commandes = self.lancer("ChantreaPharmaciePosologie")
        ligne = commandes.lines
        self.assertEqual((ligne.chantrea_poso_duree, ligne.chantrea_poso_midi, ligne.chantrea_poso_repas), (5, True, "apres"))

    def test_equivalents_generiques(self):
        """D65 : équivalents de même nom générique, dosage et forme, proposés par la caisse."""
        forme = self.env.ref("chantrea_pharmacie.forme_tablet")
        valeurs = {"chantrea_medicament": True, "chantrea_dci": "Paracetamol", "chantrea_forme_id": forme.id,
                   "available_in_pos": True, "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-EQ"}
        self.paracetamol.product_tmpl_id.write({**valeurs, "chantrea_dosage": "500 mg"})
        Produit = self.env["product.template"]
        Produit.create({**valeurs, "name": "Paracetamol generic (test)", "chantrea_dosage": "500mg", "list_price": 0.03})
        panadol = Produit.create({**valeurs, "name": "Panadol 500 mg (test)", "chantrea_dosage": "500 MG",
                                  "list_price": 0.08}).product_variant_id
        lot = self.env["stock.lot"].create({"name": "PANADOL-1", "product_id": panadol.id,
                                            "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        self.env["stock.quant"]._update_available_quantity(panadol, self.pp.warehouse_id.lot_stock_id, 20, lot_id=lot)
        self.assertEqual(panadol.chantrea_cle_generique, self.paracetamol.chantrea_cle_generique)
        commandes = self.lancer("ChantreaPharmacieEquivalents")
        self.assertEqual(commandes.lines.product_id, panadol)
        self.assertEqual(commandes.chantrea_nb_lignes_effacees, 0, "un remplacement n'est pas une ligne effacée")

    def test_contre_indications_et_interactions(self):
        """D66 : contre-indication et interaction confirmées à la caisse, notées sur les lignes."""
        self.paracetamol.product_tmpl_id.write({"chantrea_dci": "Paracetamol", "chantrea_age_min": 12})
        ibuprofene = self.env["product.template"].create({
            "name": "Ibuprofen 400 mg (test)", "chantrea_medicament": True, "chantrea_dci": "Ibuprofen",
            "list_price": 0.06, "available_in_pos": True, "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-IB",
        }).product_variant_id
        lot = self.env["stock.lot"].create({"name": "IBU-1", "product_id": ibuprofene.id,
                                            "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        self.env["stock.quant"]._update_available_quantity(ibuprofene, self.pp.warehouse_id.lot_stock_id, 20, lot_id=lot)
        self.env["chantrea.interaction"].create({"a_dci": "Paracetamol", "b_dci": "Ibuprofen", "gravite": "eviter",
                                                 "conseil_en": "Test advice: not together"})
        commandes = self.lancer("ChantreaPharmacieInteractions")
        lignes = {ligne.product_id: ligne for ligne in commandes.lines}
        self.assertIn("not for children under 12 years", lignes[self.paracetamol].chantrea_alertes)
        self.assertIn("Test advice: not together", lignes[ibuprofene].chantrea_alertes)

    def test_patient_choisi_apres_les_medicaments(self):
        """Lot 34 (D149, D151) : patient choisi après le médicament ; réponses enregistrées sur sa fiche,
        contre-indication approuvée par le code de la pharmacienne, rien à vérifier au serveur."""
        ibuprofene = self.env["product.template"].create({
            "name": "Ibuprofen 400 mg (test)", "chantrea_medicament": True, "chantrea_dci": "Ibuprofen",
            "chantrea_age_min": 12, "chantrea_grossesse": "contre_indique", "chantrea_allaitement": "deconseille",
            "list_price": 0.06, "available_in_pos": True, "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-IB",
        }).product_variant_id
        lot = self.env["stock.lot"].create({"name": "IBU-1", "product_id": ibuprofene.id,
                                            "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        self.env["stock.quant"]._update_available_quantity(ibuprofene, self.pp.warehouse_id.lot_stock_id, 20, lot_id=lot)
        patiente = self.env["res.partner"].create({
            "name": "Srey (patiente test)", "chantrea_consentement_sante": True,
            "chantrea_terme_grossesse": fields.Date.today() + timedelta(days=90)})
        commande = self.lancer("ChantreaPharmaciePatientApres")
        self.assertEqual(commande.partner_id, patiente)
        self.assertEqual(patiente.chantrea_date_naissance, fields.Date.to_date("1990-05-01"))
        self.assertFalse(patiente.chantrea_allaitement_jusqu, "un « non » n'est pas gardé")
        self.assertEqual((commande.chantrea_ci_employe_id, commande.chantrea_ci_verifie), (self.sokha, True))
        self.assertEqual(commande.chantrea_ci_motif, "Prescribed by her doctor")
        self.assertIn("grossesse", commande.lines.chantrea_controles.split(","))
        self.assertIn("contraindicated in pregnancy (patient)", commande.lines.chantrea_alertes)
        self.assertFalse(commande.chantrea_ecart_ids.filtered(lambda e: e.cause == "conseil"),
                         commande.chantrea_anomalie)

    def test_ticket_abandonne_hors_ligne(self):
        """D123 : ticket supprimé avec un article pendant une coupure ; il arrive au serveur, annulé, avec son
        article et la caissière."""
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaPharmacieTicketAbandonne", login="tour_pharmacie")
        abandon = self.caisse.current_session_id.order_ids.filtered("chantrea_abandon")
        self.assertEqual(len(abandon), 1)
        self.assertEqual(abandon.state, "cancel")
        self.assertEqual(abandon.lines.product_id, self.thermometre)
        self.assertEqual(abandon.employee_id, self.dara)
        self.assertTrue(abandon.chantrea_abandon_le)
        self.assertFalse(abandon.picking_ids, "aucun mouvement de stock")
