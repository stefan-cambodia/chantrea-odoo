"""Plafond annuel du tiers payant hors ligne (lot 37, D157) : reste de chaque carte gardé par la caisse, jamais
affiché ; le serveur revérifie toujours à la réception."""
from odoo.tests import tagged

from .common import TiersCase


@tagged("post_install", "-at_install", "chantrea")
class TestTiersHorsLigneLot37(TiersCase):

    def test_reste_charge_et_recharge(self):
        """Avec un plafond : reste envoyé avec la carte, puis rechargé après une vente ; sans plafond : None."""
        self.assertIsNone(self.patient.chantrea_adhesions_pos[0]["reste"], "sans plafond annuel")
        self.carte.plafond_annuel = 1.0
        self.patient.invalidate_recordset(["chantrea_adhesions_pos"])
        lu = self.patient.with_user(self.caissier_pp).read(["chantrea_adhesions_pos"])[0]["chantrea_adhesions_pos"]
        self.assertEqual(lu[0]["reste"], 1.0)
        self.vente_tiers(0.8)
        config = self.caisse.with_user(self.caissier_pp).with_company(self.pp.company_id)
        restes = config.chantrea_instantane_hors_ligne({"patients": [self.patient.id]})["chantrea_restes_tiers"]
        self.assertEqual(restes, {str(self.carte.id): 0.2})
        self.assertEqual(config.chantrea_instantane_hors_ligne({})["chantrea_restes_tiers"], {})

    def test_part_hors_ligne_au_dela_du_reste_signalee(self):
        """La caisse s'est trompée (reste périmé) : la part au-delà du plafond est signalée à la réception."""
        self.carte.plafond_annuel = 1.0
        self.vente_tiers(0.8)
        commande = self.vente_tiers(0.8)
        self.assertTrue(commande.chantrea_a_verifier)
