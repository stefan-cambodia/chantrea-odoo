"""Lot 7 : couverture du stock et règles de réapprovisionnement d'après les ventes."""
import math

from odoo.exceptions import AccessError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestReappro(VenteCaisseCase):

    def couverture(self, produit, pharmacie=None):
        self.env.flush_all()
        self.env.invalidate_all()
        return self.env["chantrea.couverture.stock"].search(
            [("pharmacie_id", "=", (pharmacie or self.pp).id), ("product_id", "=", produit.id)])

    def vendre(self, produit, lot, quantite):
        self.commande([self.ligne(produit, self.lots[(produit, lot)], quantite)])

    def test_couverture_d_apres_les_ventes(self):
        # Paracétamol : 30 (PROCHE) + 100 (LOIN) vendables, 50 périmés ; 60 vendus → 2 par jour.
        self.vendre(self.paracetamol, "LOIN", 60)
        ligne = self.couverture(self.paracetamol)
        self.assertEqual((ligne.stock_vendable, ligne.stock_perime, ligne.vendu_30), (70, 50, 60))
        self.assertAlmostEqual(ligne.moyenne_jour, 2)
        self.assertAlmostEqual(ligne.couverture_jours, 35)
        self.assertFalse(ligne.a_commander, "35 jours de stock, délai fournisseur 7 jours")
        self.pp.company_id.root_id.chantrea_reappro_delai = 40  # recopié sur les branches
        self.assertTrue(self.couverture(self.paracetamol).a_commander)
        self.assertIn(ligne, self.env["chantrea.couverture.stock"].search([("a_commander", "=", True)]))
        # Sans vente : dormant ; rien à Siem Reap.
        self.assertFalse(self.couverture(self.paracetamol, self.sr))

    def test_retours_deduits(self):
        self.vendre(self.paracetamol, "LOIN", 10)
        self.vendre(self.paracetamol, "LOIN", -4)
        self.assertEqual(self.couverture(self.paracetamol).vendu_30, 6)

    def test_regles_d_apres_les_ventes(self):
        self.vendre(self.paracetamol, "LOIN", 60)  # 2 par jour
        societe = self.pp.company_id
        societe.write({"chantrea_reappro_delai": 7, "chantrea_reappro_couverture": 30})
        manager = self.en_tant_que(self.manager)
        action = manager["chantrea.pharmacie"].browse(self.pp.id).action_regles_reappro()
        self.assertEqual(action["res_model"], "stock.warehouse.orderpoint")
        regle = self.env["stock.warehouse.orderpoint"].search([
            ("product_id", "=", self.paracetamol.id), ("location_id", "=", self.pp.warehouse_id.lot_stock_id.id)])
        self.assertEqual((regle.product_min_qty, regle.product_max_qty, regle.chantrea_auto), (14, 74, True))
        # Règle modifiée à la main : plus jamais touchée.
        regle.write({"product_min_qty": 100, "chantrea_auto": False})
        self.pp._chantrea_calculer_regles_reappro()
        self.assertEqual(regle.product_min_qty, 100)
        with self.assertRaises(AccessError):
            self.en_tant_que(self.pharmacien_pp)["chantrea.pharmacie"].browse(self.pp.id).action_regles_reappro()

    def historique(self, produit, jours, quantites, pharmacie=None):
        """Ventes faites il y a « jours » jours, une par quantité : une vraie vente de la caisse, dont le
        mouvement de stock est recopié puis redaté (et déplacé dans une autre pharmacie si demandé)."""
        commande = self.commande([self.ligne(produit, self.lots[(produit, "LOIN")], 1)])
        modele = commande.picking_ids.move_ids
        mouvements = modele + modele.browse([modele.copy().id for _ in quantites[1:]])
        self.env.flush_all()
        source = (pharmacie or self.pp).warehouse_id.lot_stock_id.id
        for mouvement, quantite in zip(mouvements, quantites):
            self.env.cr.execute(
                "UPDATE stock_move SET state = 'done', product_uom_qty = %s, product_qty = %s, location_id = %s, "
                "date = (now() AT TIME ZONE 'UTC') - %s * interval '1 day' WHERE id = %s",
                [quantite, quantite, source, jours, mouvement.id])

    @staticmethod
    def facteur_attendu(rapport, ventes_avant, ventes_apres, tau=0.25):
        """Rapport de saison pondéré, pour des ventes d'une unité chacune (D45)."""
        return math.exp(math.log(rapport) * tau ** 2 / (tau ** 2 + 1 / ventes_avant + 1 / ventes_apres))

    def test_saison_d_apres_l_an_dernier(self):
        """L'an dernier, les 30 jours suivants ont vendu deux fois plus que les 30 précédents (D45)."""
        self.vendre(self.paracetamol, "LOIN", 30)                    # 1 par jour ces 30 derniers jours
        self.historique(self.paracetamol, 380, [1] * 40)             # mêmes 30 jours, l'an dernier
        self.historique(self.paracetamol, 350, [1] * 80)             # 30 jours suivants, l'an dernier
        facteur = self.facteur_attendu(2, 40, 80)                    # ≈ 1,54 : 120 ventes, poids 0,625
        ligne = self.couverture(self.paracetamol)
        self.assertAlmostEqual(ligne.moyenne_jour, 1)
        self.assertAlmostEqual(ligne.facteur_saison, facteur, places=2)
        self.assertAlmostEqual(ligne.moyenne_prevue, facteur, places=2)
        self.assertEqual(ligne.stock_vendable, 98, "130 vendables, 30 vendus, 2 ventes modèles de l'historique")
        self.assertAlmostEqual(ligne.couverture_jours, 98 / facteur, places=1)
        self.assertEqual(ligne.vendu_90, 30, "les ventes de l'an dernier ne comptent pas dans les 90 jours")
        self.pp.company_id.root_id.write({"chantrea_reappro_delai": 7, "chantrea_reappro_couverture": 30})
        self.pp._chantrea_calculer_regles_reappro()
        regle = self.env["stock.warehouse.orderpoint"].search([("product_id", "=", self.paracetamol.id)])
        self.assertEqual((regle.product_min_qty, regle.product_max_qty),
                         (math.ceil(facteur * 7), math.ceil(facteur * 37)))

    def test_saison_apprise_dans_les_autres_pharmacies(self):
        """Phnom Penh n'a pas d'historique : la saison du paracétamol vient de Siem Reap, où il a doublé
        quand le reste des ventes ne bougeait pas (l'ensemble a fait × 1,5)."""
        self.historique(self.paracetamol, 380, [1] * 40, self.sr)
        self.historique(self.paracetamol, 350, [1] * 80, self.sr)
        self.historique(self.amoxicilline, 380, [1] * 40, self.sr)
        self.historique(self.amoxicilline, 350, [1] * 40, self.sr)
        self.vendre(self.paracetamol, "LOIN", 30)
        self.assertAlmostEqual(self.couverture(self.paracetamol).facteur_saison,
                               self.facteur_attendu(2 / 1.5, 40, 80), places=2)

    def test_saison_peu_d_historique(self):
        self.vendre(self.paracetamol, "LOIN", 30)
        self.assertEqual(self.couverture(self.paracetamol).facteur_saison, 1, "pas d'historique : pas de saison")
        # Une seule vente de chaque côté, une boîte de 50 contre un comprimé : presque rien.
        self.historique(self.paracetamol, 380, [1])
        self.historique(self.paracetamol, 350, [50])
        facteur = self.couverture(self.paracetamol).facteur_saison
        self.assertAlmostEqual(facteur, self.facteur_attendu(50, 1, 1), places=2)
        self.assertLess(facteur, 1.15)

    def test_couverture_cloisonnee(self):
        self.vendre(self.paracetamol, "LOIN", 10)
        self.env.flush_all()
        lignes = self.en_tant_que(self.pharmacien_pp)["chantrea.couverture.stock"].search([])
        self.assertTrue(lignes)
        self.assertEqual(lignes.pharmacie_id, self.pp)


@tagged("post_install", "-at_install", "chantrea")
class TestRisquePeremption(VenteCaisseCase):

    def test_calcul_fefo(self):
        from odoo.addons.chantrea_pharmacie_registres.models.risque_peremption import quantites_a_risque
        # 1 par jour : A (10, 5 jours) perd 5 ; B (10, 20 jours) : 20 ventes en tout, 5 servies par A → 5 restent.
        self.assertEqual(quantites_a_risque([("A", 10, 5), ("B", 10, 20)], 1), [("A", 5), ("B", 0)])
        self.assertEqual(quantites_a_risque([("A", 10, 5), ("B", 30, 20)], 1), [("A", 5), ("B", 15)])
        self.assertEqual(quantites_a_risque([("A", 10, 5)], 0), [("A", 10)], "aucune vente : tout est perdu")
        self.assertEqual(quantites_a_risque([("A", 10, 50)], 1), [("A", 0)])

    def test_lots_a_risque_et_valeur(self):
        # Paracétamol : 0,2 par jour ; PROCHE (30, ~20 jours) et LOIN (100, ~400 jours) ; PERIME exclu.
        self.paracetamol.with_company(self.pp.company_id).standard_price = 0.02
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 6)])
        self.env.flush_all()
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        risques = {r.lot_id.name: r for r in self.env["chantrea.risque.peremption"].search(
            [("product_id", "=", self.paracetamol.id)])}
        proche = risques[self.lots[(self.paracetamol, "PROCHE")].name]
        self.assertAlmostEqual(proche.quantite_a_risque, 30 - 0.2 * 20, delta=0.3)
        self.assertAlmostEqual(proche.valeur_a_risque, proche.quantite_a_risque * 0.02, places=3)
        self.assertNotIn(self.lots[(self.paracetamol, "PERIME")].name, risques, "périmé : déjà perdu, à part")
        # Recalcul : pas de doublon ; pharmacien d'une autre pharmacie : rien.
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        self.assertEqual(self.env["chantrea.risque.peremption"].search_count(
            [("lot_id", "=", self.lots[(self.paracetamol, "PROCHE")].id)]), 1)
        with self.assertRaises(AccessError):
            self.en_tant_que(self.caissier_pp)["chantrea.risque.peremption"].action_recalculer()
