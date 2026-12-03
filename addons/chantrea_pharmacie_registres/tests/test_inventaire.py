"""Lot 9 : feuilles de comptage du stock (D50)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from .test_reception import ReceptionCase


class InventaireCase(ReceptionCase):
    """Deux lots d'un médicament et un stupéfiant dans le stock de Phnom Penh."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.morphine = cls.env["product.template"].create({
            "name": "Morphine 10 mg (test)", "chantrea_medicament": True,
            "chantrea_delivrance": "stupefiant"}).product_variant_id
        cls.medicament.with_company(cls.pp.company_id).standard_price = 0.25
        cls.env_pharmacien = cls.en_tant_que(cls.pharmacien_pp)
        cls.env_caissier = cls.en_tant_que(cls.caissier_pp)
        cls.Inventaire = cls.env_pharmacien["chantrea.inventaire"]

    def dater(self, mouvements, minutes):
        """Mouvements de stock faits il y a « minutes »."""
        instant = fields.Datetime.now() - timedelta(minutes=minutes)
        mouvements.sudo().write({"date": instant})
        mouvements.move_line_ids.sudo().write({"date": instant})

    def entrer(self, produit, nom_lot, quantite):
        """Lot reçu d'un fournisseur, il y a une heure, dans le stock de Phnom Penh."""
        transfert = self.reception([(produit, nom_lot, quantite, 400)])
        transfert.button_validate()
        self.dater(transfert.move_ids, 60)
        return self.env["stock.lot"].search([("name", "=", nom_lot), ("product_id", "=", produit.id)])

    def sortir(self, lot, quantite):
        """Sortie de stock faite maintenant (une vente, pour le comptage) ; rend ses mouvements."""
        rebut = self.env["stock.scrap"].with_company(self.pp.company_id).create({
            "product_id": lot.product_id.id, "product_uom_id": lot.product_id.uom_id.id, "scrap_qty": quantite,
            "lot_id": lot.id, "location_id": self.pp.warehouse_id.lot_stock_id.id,
            "company_id": self.pp.company_id.id})
        rebut.do_scrap()
        return rebut.move_ids

    def feuille(self, **valeurs):
        feuille = self.Inventaire.create({"pharmacie_id": self.pp.id, **valeurs})
        feuille.action_demarrer()
        return feuille

    def ligne(self, feuille, lot):
        return feuille.ligne_ids.filtered(lambda l: l.lot_id == lot)

    def compter(self, ligne, quantite, minutes=0):
        """Quantité saisie ; « minutes » : comptée il y a tant de minutes."""
        ligne.quantite_comptee = quantite
        if minutes:
            ligne.sudo().date_comptage = fields.Datetime.now() - timedelta(minutes=minutes)


@tagged("post_install", "-at_install", "chantrea")
class TestInventaire(InventaireCase):

    def test_comptage_a_l_aveugle_par_un_assistant(self):
        lot_a = self.entrer(self.medicament, "CET-A", 100)
        lot_b = self.entrer(self.medicament, "CET-B", 50)
        lot_m = self.entrer(self.morphine, "MOR-A", 10)
        with self.assertRaises(AccessError):
            self.env_caissier["chantrea.inventaire"].create({"pharmacie_id": self.pp.id})
        feuille = self.Inventaire.create({"pharmacie_id": self.pp.id, "compteur_id": self.caissier_pp.id})
        with self.assertRaises(AccessError):
            feuille.with_env(self.env_caissier).action_demarrer()
        feuille.action_demarrer()
        self.assertEqual(feuille.state, "counting")
        self.assertRegex(feuille.name, r"^INV/TPP/\d{4}/\d{4}$")
        self.assertEqual(feuille.ligne_ids.lot_id, lot_a | lot_b | lot_m)
        self.assertFalse(any(feuille.ligne_ids.mapped("comptee")))

        # Le compteur ne voit que sa feuille en cours ; un autre assistant ne la voit pas.
        Feuilles = self.env_caissier["chantrea.inventaire"]
        sienne = Feuilles.search([("id", "=", feuille.id)])
        self.assertEqual(sienne, feuille)
        autre = new_test_user(self.env, login="caissier_pp2", groups="chantrea_pharmacie.groupe_assistant",
                              company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        self.assertFalse(self.en_tant_que(autre)["chantrea.inventaire"].search([("id", "=", feuille.id)]))
        ligne_a = self.ligne(sienne, lot_a)
        ligne_a.quantite_comptee = 98
        self.assertTrue(ligne_a.comptee)
        self.assertEqual(ligne_a.compte_par_id, self.caissier_pp)
        self.assertFalse(ligne_a.sudo().ecart, "pas d'écart pendant le comptage")
        for champ in ("quantite_theorique", "ecart", "valeur_ecart"):
            with self.assertRaises(AccessError, msg=f"{champ} : réservé au pharmacien"):
                ligne_a.read([champ])
        with self.assertRaises(AccessError):
            sienne.read(["nb_ecarts"])
        self.assertEqual((sienne.nb_lignes, sienne.nb_a_compter), (3, 2))
        with self.assertRaises(UserError):
            ligne_a.product_id = self.morphine
        with self.assertRaises(AccessError):
            ligne_a.quantite_theorique = 98
        # La fiche enregistre les lignes par la feuille : le compteur n'y écrit rien d'autre.
        sienne.write({"ligne_ids": [(1, self.ligne(sienne, lot_b).id, {"quantite_comptee": 50})]})
        self.assertTrue(self.ligne(sienne, lot_b).comptee)
        with self.assertRaises(AccessError):
            sienne.compteur_id = autre
        with self.assertRaises(AccessError):
            sienne.write({"state": "done"})
        with self.assertRaises(AccessError):
            feuille.write({"state": "done"})
        with self.assertRaisesRegex(UserError, "scope"):
            feuille.perimetre = "narcotics"
        action = sienne.action_terminer()
        self.assertEqual(action["res_model"], "chantrea.inventaire", "le compteur retourne à sa liste")
        self.assertFalse(Feuilles.search([("id", "=", feuille.id)]), "les écarts sont pour le pharmacien")
        self.assertFalse(self.env_caissier["chantrea.inventaire.ligne"].search([("inventaire_id", "=", feuille.id)]))

        # Le pharmacien voit les écarts ; la ligne non comptée n'en a pas.
        feuille.invalidate_recordset()
        self.assertEqual(feuille.state, "review")
        ligne_a = self.ligne(feuille, lot_a)
        self.assertEqual((ligne_a.quantite_theorique, ligne_a.ecart), (100, -2))
        self.assertAlmostEqual(ligne_a.valeur_ecart, -0.5)
        self.assertEqual(self.ligne(feuille, lot_b).ecart, 0)
        self.assertEqual((self.ligne(feuille, lot_m).comptee, self.ligne(feuille, lot_m).ecart), (False, 0))
        self.assertEqual((feuille.nb_lignes, feuille.nb_a_compter, feuille.nb_ecarts), (3, 1, 1))
        self.assertAlmostEqual(feuille.valeur_ecarts, -0.5)

        # Second comptage : seule la ligne en écart repart, sans sa quantité.
        feuille.action_recompter()
        self.assertEqual(feuille.state, "counting")
        self.assertEqual((ligne_a.comptee, ligne_a.quantite_comptee, ligne_a.ecart), (False, 0, 0))
        self.assertTrue(self.ligne(feuille, lot_b).comptee)
        self.assertEqual(Feuilles.search([("id", "=", feuille.id)]), feuille, "le compteur la retrouve")

    def test_stock_a_l_instant_du_comptage(self):
        """La pharmacie reste ouverte : une vente faite après le comptage ne crée pas d'écart."""
        lot = self.entrer(self.medicament, "CET-T", 100)
        feuille = self.feuille(perimetre="products", product_ids=[(6, 0, self.medicament.ids)])
        self.compter(self.ligne(feuille, lot), 100, minutes=2)
        vente = self.sortir(lot, 10)
        feuille.action_terminer()
        ligne = self.ligne(feuille, lot)
        self.assertEqual((ligne.quantite_theorique, ligne.ecart), (100, 0))
        # Une quantité corrigée pendant la revue est comparée au stock de maintenant.
        ligne.quantite_comptee = 88
        self.assertEqual((ligne.quantite_theorique, ligne.ecart), (90, -2))
        # Comptage sur papier : l'heure de la feuille vaut pour toutes les lignes.
        feuille.action_annuler()
        self.dater(vente, 30)
        papier = self.feuille(perimetre="products", product_ids=[(6, 0, self.medicament.ids)])
        self.compter(self.ligne(papier, lot), 100)
        papier.date_reference = fields.Datetime.now() - timedelta(minutes=2)
        self.sortir(lot, 5)
        papier.action_terminer()
        self.assertEqual(self.ligne(papier, lot).quantite_theorique, 90, "le stock d'il y a deux minutes")
        self.assertEqual(self.ligne(papier, lot).ecart, 10)

    def test_perimetres(self):
        lot_a = self.entrer(self.medicament, "CET-P", 20)
        lot_m = self.entrer(self.morphine, "MOR-P", 5)
        lot_q = self.entrer(self.medicament, "CET-Q", 8)
        lot_q.expiration_date = fields.Datetime.now() - timedelta(days=1)
        self.env["stock.quant"].search([("lot_id", "=", lot_q.id), ("quantity", ">", 0)]).with_env(
            self.env_pharmacien).action_chantrea_quarantaine()
        tout = self.feuille()
        self.assertEqual(tout.ligne_ids.lot_id, lot_a | lot_m | lot_q, "tout, quarantaine comprise")
        # Un lot n'est que sur une feuille ouverte à la fois (le même manque serait appliqué deux fois).
        with self.assertRaisesRegex(UserError, "already on the count"):
            self.feuille(perimetre="narcotics")
        tout.action_annuler()
        stupefiants = self.feuille(perimetre="narcotics")
        self.assertEqual(stupefiants.ligne_ids.lot_id, lot_m)
        quarantaine = self.feuille(perimetre="location", location_id=self.pp.quarantaine_location_id.id)
        self.assertEqual(quarantaine.ligne_ids.lot_id, lot_q)
        with self.assertRaisesRegex(UserError, "products to count"):
            self.feuille(perimetre="products")
        with self.assertRaisesRegex(UserError, "Nothing in stock"):
            self.Inventaire.create({"pharmacie_id": self.pp.id, "perimetre": "products",
                                    "product_ids": [(6, 0, self.savon.ids)]}).action_demarrer()
        # Cloisonnement : le pharmacien de Phnom Penh ne voit pas un comptage de Siem Reap.
        ailleurs = self.env["chantrea.inventaire"].create({"pharmacie_id": self.sr.id})
        self.assertFalse(self.Inventaire.search([("id", "=", ailleurs.id)]))
        with self.assertRaisesRegex(UserError, "Only a draft or cancelled"):
            quarantaine.unlink()
        quarantaine.action_annuler()
        quarantaine.unlink()

    def test_lot_trouve_sur_l_etagere(self):
        lot = self.entrer(self.medicament, "CET-L", 30)
        feuille = self.feuille(compteur_id=self.caissier_pp.id)
        sienne = feuille.with_env(self.env_caissier)
        stock = self.pp.warehouse_id.lot_stock_id
        self.ligne(sienne, lot).quantite_comptee = 30
        Ligne = self.env_caissier["chantrea.inventaire.ligne"]
        trouvee = Ligne.create({"inventaire_id": feuille.id, "product_id": self.medicament.id,
                                "location_id": stock.id, "lot_nom": "CET-NEW", "quantite_comptee": 6})
        self.assertTrue(trouvee.ajoutee and trouvee.comptee)
        with self.assertRaisesRegex(UserError, "expiry date printed on the box"):
            sienne.action_terminer()
        trouvee.peremption = fields.Date.today() + timedelta(days=300)
        # Un lot déjà sur la feuille, saisi une seconde fois par son nom : refusé.
        doublon = Ligne.create({"inventaire_id": feuille.id, "product_id": self.medicament.id,
                                "location_id": stock.id, "lot_nom": "CET-L", "quantite_comptee": 1})
        with self.assertRaisesRegex(UserError, "two lines"):
            sienne.action_terminer()
        doublon.unlink()
        with self.assertRaises(UserError):
            self.ligne(sienne, lot).unlink()
        sienne.action_terminer()
        trouvee = trouvee.with_env(self.env_pharmacien)
        self.assertEqual((trouvee.quantite_theorique, trouvee.ecart), (0, 6))


@tagged("post_install", "-at_install", "chantrea")
class TestInventaireValidation(InventaireCase):
    """Lot 9, D51 : validation des écarts, approbation d'un manager, PDF."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere.chantrea_inventaire_seuil = 20  # recopié sur les branches
        cls.env_manager = cls.en_tant_que(cls.manager)
        cls.stock = cls.pp.warehouse_id.lot_stock_id

    def en_stock(self, lot):
        return sum(self.env["stock.quant"].search(
            [("lot_id", "=", lot.id), ("location_id", "=", self.stock.id)]).mapped("quantity"))

    def comptee(self, comptages, minutes=2, **valeurs):
        """Feuille comptée il y a deux minutes et terminée ; « comptages » : {lot: quantité}."""
        feuille = self.feuille(**valeurs)
        for lot, quantite in comptages.items():
            self.compter(self.ligne(feuille, lot), quantite, minutes=minutes)
        feuille.action_terminer()
        return feuille

    def test_ecarts_appliques_au_stock(self):
        lot_a = self.entrer(self.medicament, "CET-VA", 100)
        lot_b = self.entrer(self.medicament, "CET-VB", 50)
        lot_c = self.entrer(self.medicament, "CET-VC", 30)
        feuille = self.comptee({lot_a: 97, lot_b: 52, lot_c: 30})
        self.sortir(lot_a, 10)  # vendu après le comptage : l'écart reste de 3
        self.assertFalse(feuille.approbation_requise, "1,25 $ d'écarts, sous le seuil")
        with self.assertRaises(AccessError):
            feuille.with_env(self.env_caissier).action_valider()
        self.ligne(feuille, lot_a).write({"motif": "breakage", "commentaire": "Blister dropped"})
        feuille.action_valider()
        self.assertEqual((feuille.state, feuille.valide_par_id), ("done", self.pharmacien_pp))
        self.assertFalse(feuille.approuve_par_id)
        self.assertEqual((self.en_stock(lot_a), self.en_stock(lot_b), self.en_stock(lot_c)), (87, 52, 30))
        ligne_a, ligne_b = self.ligne(feuille, lot_a), self.ligne(feuille, lot_b)
        self.assertEqual((ligne_a.ecart, ligne_a.ecart_applique, ligne_b.ecart_applique), (-3, -3, 2))
        mouvements = self.env["stock.move"].search([("reference", "=", feuille.name)])
        self.assertEqual(sorted(mouvements.mapped("quantity")), [2, 3], "deux ajustements au numéro de la feuille")
        self.assertTrue(all(mouvements.mapped("is_inventory")))
        # Coût figé à la validation ; feuille figée.
        self.medicament.with_company(self.pp.company_id).standard_price = 9
        self.assertAlmostEqual(ligne_a.valeur_ecart, -0.75)
        self.assertAlmostEqual(feuille.valeur_ecarts, -0.25)
        with self.assertRaises(UserError):
            ligne_a.quantite_comptee = 100
        with self.assertRaises(UserError):
            feuille.compteur_id = self.manager
        with self.assertRaisesRegex(UserError, "cannot be cancelled"):
            feuille.action_annuler()
        with self.assertRaises(UserError):
            feuille.action_valider()
        # PDF : écarts pour le pharmacien, jamais pour un assistant.
        Rapport = self.env_pharmacien["ir.actions.report"]
        html, _type = Rapport._render_qweb_html("chantrea_pharmacie_registres.action_rapport_ecarts", feuille.ids)
        self.assertIn(feuille.name.encode(), html)
        self.assertIn(b"CET-VA", html)
        self.assertIn(b"Breakage", html)
        self.assertIn(b"Blister dropped", html)
        self.assertNotIn(b"CET-VC", html, "sans écart : pas sur le procès-verbal")
        self.assertNotIn(b"NOT VALIDATED", html)

    def test_stock_jamais_negatif(self):
        lot = self.entrer(self.medicament, "CET-VN", 100)
        feuille = self.comptee({lot: 95})
        self.sortir(lot, 98)  # presque tout vendu depuis : il reste 2, l'écart est de 5
        feuille.action_valider()
        ligne = self.ligne(feuille, lot)
        self.assertEqual((ligne.ecart, ligne.ecart_applique, self.en_stock(lot)), (-5, -2, 0))
        self.assertIn("applied in part", feuille.message_ids[0].body)

    def test_approbation_d_un_manager(self):
        lot = self.entrer(self.medicament, "CET-VM", 500)
        feuille = self.comptee({lot: 400}, compteur_id=self.caissier_pp.id)  # 100 × 0,25 $ = 25 $
        self.assertTrue(feuille.approbation_requise)
        feuille.action_valider()
        self.assertEqual((feuille.state, self.en_stock(lot)), ("approval", 500), "rien n'est ajusté avant l'accord")
        activites = feuille.activity_ids
        self.assertIn(self.manager, activites.user_id, "chaque manager des pharmacies de la branche")
        self.assertNotIn(self.pharmacien_pp, activites.user_id)
        self.assertEqual(activites.activity_type_id, self.env.ref(
            "chantrea_pharmacie_registres.activite_approbation_inventaire"))
        with self.assertRaises(AccessError):
            feuille.action_approuver()
        with self.assertRaises(UserError):
            self.ligne(feuille, lot).quantite_comptee = 500
        html, _type = self.env_pharmacien["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.action_rapport_ecarts", feuille.ids)
        self.assertIn(b"NOT VALIDATED", html)
        # Le manager renvoie la feuille, le pharmacien explique et valide de nouveau.
        du_manager = feuille.with_env(self.env_manager)
        du_manager.action_renvoyer()
        self.assertEqual(feuille.state, "review")
        self.assertFalse(feuille.activity_ids or feuille.valide_par_id)
        self.ligne(feuille, lot).motif = "reception"
        feuille.action_valider()
        du_manager.action_approuver()
        self.assertEqual((feuille.state, feuille.approuve_par_id, self.en_stock(lot)), ("done", self.manager, 400))
        self.assertFalse(feuille.activity_ids)
        # Un manager qui valide lui-même approuve du même geste ; sans seuil, la valeur ne compte plus.
        seconde = self.comptee({lot: 200}, minutes=0).with_env(self.env_manager)
        seconde.action_valider()
        self.assertEqual((seconde.state, seconde.approuve_par_id, self.en_stock(lot)), ("done", self.manager, 200))
        self.mere.chantrea_inventaire_seuil = 0
        troisieme = self.comptee({lot: 50}, minutes=0)
        self.assertFalse(troisieme.approbation_requise)

    def test_stupefiant_motif_et_registre(self):
        lot = self.entrer(self.morphine, "MOR-V", 10)
        feuille = self.comptee({lot: 9}, perimetre="narcotics")
        self.assertTrue(feuille.approbation_requise, "un stupéfiant en écart, quelle que soit la valeur")
        with self.assertRaisesRegex(UserError, "reason for the variance"):
            feuille.action_valider()
        self.ligne(feuille, lot).motif = "dispensing"
        feuille.action_valider()
        self.assertEqual(feuille.state, "approval")
        feuille.with_env(self.env_manager).action_approuver()
        registre = self.env["chantrea.registre.stupefiant"].search([("lot_id", "=", lot.id)], order="date, id")
        self.assertEqual((registre[-1].sortie, registre[-1].solde, registre[-1].reference), (1, 9, feuille.name))
        # Un comptage juste d'un stupéfiant se valide sans manager.
        juste = self.comptee({lot: 9}, minutes=0, perimetre="narcotics")
        self.assertFalse(juste.approbation_requise)
        juste.action_valider()
        self.assertEqual(juste.state, "done")
        self.assertFalse(self.env["stock.move"].search([("reference", "=", juste.name)]))

    def test_lot_trouve_cree_a_la_validation(self):
        lot = self.entrer(self.medicament, "CET-VL", 30)
        feuille = self.feuille()
        self.compter(self.ligne(feuille, lot), 30)
        peremption = fields.Date.today() + timedelta(days=300)
        trouvee = self.env_pharmacien["chantrea.inventaire.ligne"].create({
            "inventaire_id": feuille.id, "product_id": self.medicament.id, "location_id": self.stock.id,
            "lot_nom": "CET-FOUND", "peremption": peremption, "quantite_comptee": 6})
        # Feuille de comptage à l'aveugle : le compteur l'imprime, sans les écarts.
        html, _type = self.env_pharmacien["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.action_rapport_feuille_comptage", feuille.ids)
        self.assertIn(b"CET-VL", html)
        self.assertIn(b"CET-FOUND", html)
        feuille.action_terminer()
        self.assertEqual(trouvee.ecart, 6)
        feuille.action_valider()
        nouveau = trouvee.lot_id
        self.assertEqual((nouveau.name, nouveau.expiration_date.date(), trouvee.lot_nom), ("CET-FOUND", peremption, False))
        self.assertEqual(self.en_stock(nouveau), 6)

    def test_pdf_reserve_au_pharmacien(self):
        lot = self.entrer(self.medicament, "CET-VP", 30)
        feuille = self.feuille(compteur_id=self.caissier_pp.id)
        Rapport = self.env_caissier["ir.actions.report"]
        html, _type = Rapport._render_qweb_html(
            "chantrea_pharmacie_registres.action_rapport_feuille_comptage", feuille.ids)
        self.assertIn(b"CET-VP", html)
        self.assertNotIn(b"30.0", html, "pas de quantité sur la feuille à l'aveugle")
        with self.assertRaises(AccessError):
            Rapport._render_qweb_html("chantrea_pharmacie_registres.action_rapport_ecarts", feuille.ids)
        self.assertEqual(self.env.ref("chantrea_pharmacie_registres.action_rapport_ecarts").group_ids,
                         self.env.ref("chantrea_pharmacie.groupe_pharmacien"))
        self.assertTrue(lot)


@tagged("post_install", "-at_install", "chantrea")
class TestComptageStupefiants(InventaireCase):
    """Lot 9, D52 : comptage mensuel des stupéfiants."""

    def test_comptage_mensuel(self):
        self.entrer(self.medicament, "CET-M", 20)
        Pharmacie = self.env["chantrea.pharmacie"]
        ouvertes = [("perimetre", "=", "narcotics"), ("state", "=", "draft"),
                    ("pharmacie_id", "in", (self.pp | self.sr).ids)]
        Pharmacie._cron_comptage_stupefiants()
        self.assertFalse(self.env["chantrea.inventaire"].search(ouvertes), "aucun stupéfiant en stock : rien à compter")
        lot = self.entrer(self.morphine, "MOR-M", 10)
        Pharmacie._cron_comptage_stupefiants()
        feuille = self.env["chantrea.inventaire"].search(ouvertes)
        self.assertEqual(feuille.pharmacie_id, self.pp, "une feuille, dans la pharmacie qui détient des stupéfiants")
        responsable = self.pp._destinataire_des_rappels()
        self.assertEqual((feuille.compteur_id, feuille.activity_ids.user_id), (responsable, responsable))
        self.assertIn("Monthly count of narcotics", feuille.activity_ids.summary)
        Pharmacie._cron_comptage_stupefiants()
        self.assertEqual(self.env["chantrea.inventaire"].search(ouvertes), feuille, "pas de seconde feuille")
        self.assertFalse(self.pp.dernier_comptage_stupefiants)

        # Le pharmacien démarre le jour où il compte, compte juste et valide : rappel soldé.
        feuille = feuille.with_env(self.env_pharmacien)
        feuille.action_demarrer()
        self.assertEqual(feuille.ligne_ids.lot_id, lot)
        self.compter(self.ligne(feuille, lot), 10)
        feuille.action_terminer()
        feuille.action_valider()
        self.assertEqual(feuille.state, "done")
        self.assertFalse(feuille.activity_ids)
        self.pp.invalidate_recordset(["dernier_comptage_stupefiants"])
        self.assertEqual(self.pp.dernier_comptage_stupefiants, feuille.date)
        self.assertFalse(self.sr.dernier_comptage_stupefiants)

        # Le registre de la période liste ce comptage.
        impression = self.env_pharmacien["chantrea.registre.stupefiant.impression"].create({
            "pharmacie_id": self.pp.id, "date_debut": feuille.date, "date_fin": feuille.date})
        self.assertEqual(impression._comptages_de_la_periode(), [{"feuille": feuille, "lots": 1, "ecarts": 0}])
        html = self.env_pharmacien["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.registre_stupefiants", impression.ids)[0].decode()
        self.assertIn(feuille.name, html)
        self.assertIn("Stock counts in the period", html)
        # Le mois suivant, une nouvelle feuille.
        Pharmacie._cron_comptage_stupefiants()
        self.assertEqual(len(self.env["chantrea.inventaire"].search(ouvertes)), 1)


@tagged("post_install", "-at_install", "chantrea")
class TestComptageTournant(InventaireCase):
    """Lot 9, D53 : classes ABC d'après les ventes, produits dont le comptage est dû."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere.write({"chantrea_inventaire_frequence_a": 30, "chantrea_inventaire_frequence_b": 90,
                        "chantrea_inventaire_frequence_c": 180, "chantrea_inventaire_produits_par_feuille": 2})
        cls.produits, cls.lots = {}, {}
        for nom in ("Alpha", "Bravo", "Charlie"):
            cls.produits[nom] = cls.env["product.template"].create({
                "name": f"{nom} 10 mg (test)", "chantrea_medicament": True}).product_variant_id
            cls.produits[nom].with_company(cls.pp.company_id).standard_price = 1

    def vendre(self, lot, quantite):
        """Sortie vers les clients, comme une vente de la caisse."""
        stock, clients = self.pp.warehouse_id.lot_stock_id, self.env.ref("stock.stock_location_customers")
        mouvement = self.env["stock.move"].with_company(self.pp.company_id).create({
            "product_id": lot.product_id.id, "product_uom_qty": quantite, "product_uom": lot.product_id.uom_id.id,
            "location_id": stock.id, "location_dest_id": clients.id, "company_id": self.pp.company_id.id,
            "move_line_ids": [(0, 0, {
                "product_id": lot.product_id.id, "lot_id": lot.id, "quantity": quantite, "location_id": stock.id,
                "location_dest_id": clients.id, "company_id": self.pp.company_id.id})]})
        mouvement.picked = True
        mouvement._action_done()

    def compter_juste(self, feuille):
        """Tout compté à la quantité en stock, terminé et validé."""
        for ligne in feuille.ligne_ids:
            self.compter(ligne, sum(self.env["stock.quant"].search([
                ("lot_id", "=", ligne.lot_id.id), ("location_id", "=", ligne.location_id.id)]).mapped("quantity")))
        feuille.action_terminer()
        feuille.action_valider()
        self.assertEqual((feuille.state, feuille.nb_ecarts), ("done", 0))

    def due(self, **valeurs):
        return self.Inventaire.create({"pharmacie_id": self.pp.id, "perimetre": "due", **valeurs})

    def test_classes_abc_et_produits_dus(self):
        lots = {nom: self.entrer(produit, f"{nom.upper()}-1", 1000) for nom, produit in self.produits.items()}
        self.entrer(self.morphine, "MOR-T", 10)  # stupéfiant : compté chaque mois, jamais par le tournant
        for nom, quantite in (("Alpha", 800), ("Bravo", 150), ("Charlie", 50)):
            self.vendre(lots[nom], quantite)
        alpha, bravo, charlie = (self.produits[nom] for nom in ("Alpha", "Bravo", "Charlie"))
        premiere = self.due()
        self.assertEqual(premiere._classes_abc(), {alpha.id: "a", bravo.id: "b", charlie.id: "c"},
                         "80 % de la valeur vendue, puis 15 %, puis le reste")
        # Jamais comptés : tout est dû ; deux produits par feuille, la classe A d'abord.
        premiere.action_demarrer()
        self.assertEqual(premiere.ligne_ids.product_id, alpha | bravo)
        self.assertEqual(premiere.ligne_ids.mapped("classe_abc"), ["a", "b"])
        self.assertFalse(any(premiere.ligne_ids.mapped("dernier_comptage")))
        # Un produit déjà sur une feuille ouverte n'est pas repris : la suivante prend le dernier.
        seconde = self.due()
        seconde.action_demarrer()
        self.assertEqual(seconde.ligne_ids.product_id, charlie)
        self.assertEqual(seconde.ligne_ids.classe_abc, "c")
        # Le comptage mensuel des stupéfiants démarre malgré les feuilles tournantes ouvertes.
        stupefiants = self.Inventaire.create({"pharmacie_id": self.pp.id, "perimetre": "narcotics"})
        stupefiants.action_demarrer()
        self.assertEqual(stupefiants.ligne_ids.product_id, self.morphine)
        stupefiants.action_annuler()
        self.compter_juste(premiere)
        self.compter_juste(seconde)
        with self.assertRaisesRegex(UserError, "No product is due"):
            self.due().action_demarrer()
        # Un mois plus tard : la classe A est de nouveau due, pas les autres.
        aujourd_hui = fields.Date.context_today(self.Inventaire)
        plus_tard = self.due(date=aujourd_hui + timedelta(days=31))
        self.assertEqual(plus_tard._produits_a_compter(), alpha.ids)
        plus_tard.action_demarrer()
        self.assertEqual(plus_tard.ligne_ids.dernier_comptage, aujourd_hui)
        plus_tard.action_annuler()
        # Six mois plus tard : tout est dû, les plus en retard (classe A) d'abord ; sans limite, tout vient.
        self.mere.chantrea_inventaire_produits_par_feuille = 0
        self.assertEqual(self.due(date=aujourd_hui + timedelta(days=200))._produits_a_compter(),
                         [alpha.id, bravo.id, charlie.id])
        # Fréquence 0 : la classe n'est plus comptée d'office.
        self.mere.chantrea_inventaire_frequence_a = 0
        self.assertFalse(self.due(date=aujourd_hui + timedelta(days=31))._produits_a_compter())
