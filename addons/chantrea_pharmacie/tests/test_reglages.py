"""Réglages des pharmacies et profils d'accès."""
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "chantrea")
class TestReglages(TransactionCase):

    def test_reglages_recopies_sur_les_branches(self):
        """Une branche (= une pharmacie) suit les réglages de la société mère."""
        mere = self.env.company.root_id
        mere.write({"chantrea_controle_visa": "blocage", "chantrea_alerte_licence_jours": 45})
        branche = self.env["res.company"].create({"name": "Branche (test)", "parent_id": mere.id})
        self.assertEqual(branche.chantrea_controle_visa, "blocage")
        self.assertEqual(branche.chantrea_alerte_licence_jours, 45)
        mere.chantrea_controle_visa = "aucun"
        self.assertEqual(branche.chantrea_controle_visa, "aucun")

    def test_profils_cumulatifs(self):
        manager = self.env.ref("chantrea_pharmacie.groupe_manager")
        pharmacien = self.env.ref("chantrea_pharmacie.groupe_pharmacien")
        assistant = self.env.ref("chantrea_pharmacie.groupe_assistant")
        self.assertIn(pharmacien, manager.all_implied_ids)
        self.assertIn(assistant, pharmacien.all_implied_ids)
        self.assertIn(self.env.ref("point_of_sale.group_pos_user"), assistant.all_implied_ids)
        self.assertNotIn(self.env.ref("stock.group_stock_user"), assistant.all_implied_ids,
                         "un caissier ne gère pas le stock")

    def test_lots_et_emplacements_actives(self):
        utilisateur = self.env.ref("base.group_user")
        for groupe in ("stock.group_production_lot", "stock.group_stock_multi_locations",
                       "stock.group_stock_multi_warehouses", "uom.group_uom"):
            self.assertIn(self.env.ref(groupe), utilisateur.all_implied_ids, groupe)
