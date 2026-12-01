"""Lot 7 : couverture du stock et règles de réapprovisionnement d'après les ventes."""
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

    def test_couverture_cloisonnee(self):
        self.vendre(self.paracetamol, "LOIN", 10)
        self.env.flush_all()
        lignes = self.en_tant_que(self.pharmacien_pp)["chantrea.couverture.stock"].search([])
        self.assertTrue(lignes)
        self.assertEqual(lignes.pharmacie_id, self.pp)
