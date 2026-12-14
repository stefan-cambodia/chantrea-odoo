"""Fidélité hors médicaments (D70) : règles, récompenses, et un tour de caisse dans Chrome."""
from odoo import fields
from odoo.exceptions import ValidationError
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_clients.tests.common import ClientsCase
from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestFidelite(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.thermometre = cls.env["product.template"].create({
            "name": "Thermometer (test)", "list_price": 2.50, "available_in_pos": True,
            "taxes_id": [(5, 0, 0)]}).product_variant_id
        cls.programme = cls.env["loyalty.program"].create({
            "name": "Pharmacy points (test)", "program_type": "loyalty", "trigger": "auto", "applies_on": "both",
            "pos_ok": True, "sale_ok": False,
            "rule_ids": [(5, 0, 0), (0, 0, {"reward_point_mode": "money", "reward_point_amount": 10})],
            "reward_ids": [(5, 0, 0), (0, 0, {"reward_type": "discount", "discount": 10, "discount_mode": "percent",
                                              "discount_applicability": "order", "required_points": 1000})]})

    def test_regles_et_recompenses_hors_medicaments(self):
        regle = self.programme.rule_ids
        self.assertFalse(regle.any_product, "« tous les produits » devient une liste hors médicaments")
        self.assertIn(self.thermometre, regle.valid_product_ids)
        self.assertNotIn(self.paracetamol, regle.valid_product_ids)
        recompense = self.programme.reward_ids
        remisables = self.env["product.product"].search(recompense._get_discount_product_domain())
        self.assertIn(self.thermometre, remisables)
        self.assertNotIn(self.paracetamol, remisables)
        # Domaine envoyé à la caisse : sans le chemin vers le modèle de produit (la caisse l'évalue sur les
        # données brutes du produit) ; elle écarte les médicaments elle-même (isDiscountable).
        self.assertNotIn("chantrea_medicament", recompense.reward_product_domain or "")
        with self.assertRaises(ValidationError):
            self.programme.reward_ids = [(0, 0, {"reward_type": "product", "reward_product_id": self.paracetamol.id,
                                                 "required_points": 100})]

    def test_points_a_la_caisse(self):
        self.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        new_test_user(self.env, login="tour_fidelite", groups="chantrea_pharmacie.groupe_manager,hr.group_hr_user",
                      company_id=self.pp.company_id.id, company_ids=[(6, 0, (self.pp.company_id | self.mere).ids)],
                      lang="en_US", tz="Asia/Phnom_Penh")
        self.caisse.payment_method_ids.filtered("is_cash_count").with_context(lang="en_US").name = "Cash"
        patient = self.env["res.partner"].create({"name": "Patient fidèle (test)"})
        # Client société : Odoo la facture ; une facture demande le taux USD/KHR du jour (chantrea_kh_facture).
        self.env["res.currency.rate"].create({"currency_id": self.env.ref("base.KHR").id, "name": fields.Date.today(),
                                              "rate": 4100, "company_id": self.pp.company_id.root_id.id,
                                              "chantrea_source": "gdt"})
        self.env["res.partner"].create({"name": "Clinique (test)", "is_company": True, "chantrea_client_pro": "clinique"})
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaFidelite", login="tour_fidelite")
        carte = self.env["loyalty.card"].search([("partner_id", "=", patient.id), ("program_id", "=", self.programme.id)])
        self.assertEqual(carte.points, 25, "2,50 $ de thermomètre ; le paracétamol ne compte pas")
        clinique = self.env["res.partner"].search([("name", "=", "Clinique (test)")])
        self.assertFalse(self.env["loyalty.card"].search([("partner_id", "=", clinique.id)]), "client pro exclu")




@tagged("post_install", "-at_install", "chantrea")
class TestAuditFidelite(ClientsCase):
    """S25 (audit du lot 16) : une remise de fidélité plus grande que la part hors médicaments est signalée."""

    def test_remise_de_fidelite_sur_des_medicaments(self):
        programme = self.env["loyalty.program"].create({
            "name": "Points (audit)", "program_type": "loyalty", "trigger": "auto", "applies_on": "both",
            "pos_ok": True, "sale_ok": False,
            "rule_ids": [(5, 0, 0), (0, 0, {"reward_point_mode": "money", "reward_point_amount": 10})],
            "reward_ids": [(5, 0, 0), (0, 0, {"reward_type": "discount", "discount": 50, "discount_mode": "percent",
                                              "discount_applicability": "order", "required_points": 1})]})
        recompense = programme.reward_ids
        remise, _d = self.ligne(recompense.discount_line_product_id, self.lots[(self.paracetamol, "LOIN")], 1)
        remise.update(price_unit=-2.0, price_subtotal=-2.0, price_subtotal_incl=-2.0, is_reward_line=True,
                      reward_id=recompense.id, pack_lot_ids=[])
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 100),
                                  (remise, None)])
        self.assertIn("medicines or short-expiry products were discounted", commande.chantrea_anomalie or "")
