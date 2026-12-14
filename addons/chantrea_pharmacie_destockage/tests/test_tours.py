"""Tour du déstockage à la caisse (navigateur : image de test, docker-compose.test.yml)."""
from datetime import timedelta

from odoo import fields
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursDestockage(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        new_test_user(cls.env, login="tour_destockage", groups="chantrea_pharmacie.groupe_manager,hr.group_hr_user",
                      company_id=cls.pp.company_id.id, company_ids=[(6, 0, (cls.pp.company_id | cls.mere).ids)],
                      lang="en_US", tz="Asia/Phnom_Penh")
        cls.caisse.payment_method_ids.filtered("is_cash_count").with_context(lang="en_US").name = "Cash"
        cls.mere.chantrea_remise_max = 10.0
        # Remise de déstockage validée sur le lot qui périme le premier (choisi d'office par la caisse).
        cls.destockage = cls.env["chantrea.destockage"].sudo().create({
            "pharmacie_id": cls.pp.id, "product_id": cls.paracetamol.id,
            "lot_id": cls.lots[(cls.paracetamol, "PROCHE")].id, "palier": 3, "remise_palier": 50.0,
            "prix_public": 0.05, "prix_reduit": 0.03, "state": "en_cours",
            "debut": fields.Datetime.now() - timedelta(hours=1)})

    def test_remise_d_office_et_ticket(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaDestockageCaisse", login="tour_destockage")
        commande = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid")
        ligne = commande.lines
        self.assertEqual((ligne.discount, ligne.chantrea_destockage_remise), (40.0, 40.0))
        self.assertTrue(ligne.chantrea_destockage_peremption)
        self.assertEqual(ligne.chantrea_destockage_id, self.destockage)
        self.assertFalse(commande.chantrea_accord_employe_id, "pas d'accord de pharmacien")
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
