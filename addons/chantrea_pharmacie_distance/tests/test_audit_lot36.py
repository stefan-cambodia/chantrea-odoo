"""Sixième audit de sécurité (lot 36, D153) : stock mis de côté pour une commande à distance prête (lot 34, D150)."""
from odoo.tests import new_test_user, tagged

from .test_distance import DistanceCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot36Distance(DistanceCase):

    def reserve(self, commande):
        return self.env["chantrea.stock.reserve"].search([("res_model", "=", commande._name),
                                                          ("res_id", "=", commande.id)])

    def test_s119_mis_de_cote_plafonne_au_stock(self):
        """« Prête » avec une quantité sans limite : un caissier mettait de côté un milliard d'unités d'un lot. Le
        lot disparaissait de toutes les caisses de la pharmacie, du risque de péremption et de l'équilibrage, et
        la couverture devenait négative. Plafonné au stock du lot dans la pharmacie, moins ce qui est déjà mis de
        côté pour d'autres commandes."""
        loin = self.lots[(self.paracetamol, "LOIN")]  # 100 en stock
        premiere = self.commande_saisie()
        premiere.action_preparer()
        premiere.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 80, "price_unit": 0.05,
                                         "lot": loin.name}], self.caisse.id)
        self.assertEqual(self.reserve(premiere).quantite, 80)
        Commande = self.Commande.with_user(self.caissier_pp).with_company(self.pp.company_id)
        seconde = Commande.browse(self.commande_saisie().id)
        seconde.action_preparer()
        seconde.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 1e9, "price_unit": 0.05,
                                        "lot": loin.name}], self.caisse.id)
        self.assertEqual(self.reserve(seconde).quantite, 20, "le reste du lot, pas un milliard")
        if "chantrea.couverture.stock" in self.env:
            self.env.flush_all()
            couverture = self.env["chantrea.couverture.stock"].search(
                [("pharmacie_id", "=", self.pp.id), ("product_id", "=", self.paracetamol.id)])
            self.assertEqual(couverture.stock_vendable, 30, "PROCHE 30 + LOIN 100, moins 100 mis de côté")

    def test_s120_commande_prete_supprimee(self):
        """Une commande prête supprimée par un manager gardait son stock mis de côté pour toujours : lot retiré des
        caisses sans commande à retrouver."""
        manager = new_test_user(self.env, login="manager_distance_36", groups="chantrea_pharmacie.groupe_manager",
                                company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        self.assertTrue(self.reserve(commande))
        identifiant = commande.id
        commande.with_user(manager).unlink()
        self.assertFalse(self.env["chantrea.stock.reserve"].search([("res_model", "=", "chantrea.commande.distance"),
                                                                    ("res_id", "=", identifiant)]))
