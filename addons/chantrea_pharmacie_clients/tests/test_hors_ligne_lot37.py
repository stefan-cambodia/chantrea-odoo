"""Crédit d'un client pro hors ligne (lot 37, D158) : crédit encore disponible et retard gardés par la caisse, jamais
affichés ; le serveur revérifie toujours à la réception."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import new_test_user, tagged

from .common import ClientsCase


@tagged("post_install", "-at_install", "chantrea")
class TestCreditHorsLigneLot37(ClientsCase):

    def test_credit_disponible_charge_et_recharge(self):
        self.assertIn("chantrea_credit_pos", self.env["res.partner"]._load_pos_data_fields(self.caisse))
        lu = self.clinique.with_user(self.caissier_pp).read(["chantrea_credit_pos"])[0]["chantrea_credit_pos"]
        self.assertEqual(lu, {"client": self.clinique.id, "disponible": 10.0, "retard": False})
        self.vente_a_credit(self.clinique, quantite=40)  # 2 $
        config = self.caisse.with_user(self.caissier_pp).with_company(self.pp.company_id)
        credits = config.chantrea_instantane_hors_ligne({"clients": [self.clinique.id]})["chantrea_credits"]
        self.assertEqual(credits[str(self.clinique.id)]["disponible"], 8.0)
        particulier = self.env["res.partner"].create({"name": "Particulier (lot 37)"})
        self.assertFalse(particulier.chantrea_credit_pos, "pas de crédit : rien n'est envoyé")

    def test_credit_pos_reserve_a_la_caisse(self):
        employe = new_test_user(self.env, login="employe_credit37", groups="base.group_user",
                                company_id=self.pp.company_id.id)
        with self.assertRaises(AccessError):
            self.clinique.with_user(employe).read(["chantrea_credit_pos"])

    def test_retard_envoye_sans_les_jours(self):
        """Facture en retard au-delà du réglage : « retard » vrai, sans le nombre de jours ni la dette."""
        self.pp.company_id.root_id.chantrea_credit_retard_max = 30
        facture = self.env["account.move"].with_company(self.pp.company_id).create({
            "move_type": "out_invoice", "partner_id": self.clinique.id,
            "invoice_line_ids": [(0, 0, {"name": "Old invoice", "quantity": 1, "price_unit": 2, "tax_ids": []})]})
        facture.action_post()
        facture.line_ids.filtered(lambda l: l.account_id.account_type == "asset_receivable").date_maturity = (
            fields.Date.today() - timedelta(days=45))
        self.clinique.invalidate_recordset(["chantrea_credit_pos"])
        self.assertEqual(set(self.clinique.chantrea_credit_pos), {"client", "disponible", "retard"})
        self.assertTrue(self.clinique.chantrea_credit_pos["retard"])
