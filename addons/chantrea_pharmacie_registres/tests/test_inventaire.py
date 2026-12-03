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
        self.assertEqual(self.feuille().ligne_ids.lot_id, lot_a | lot_m | lot_q, "tout, quarantaine comprise")
        self.assertEqual(self.feuille(perimetre="narcotics").ligne_ids.lot_id, lot_m)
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
