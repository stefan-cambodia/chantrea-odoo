"""Tour de caisse des clients pros (D67, D68), dans Chrome (image de test)."""
from odoo import fields
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursClients(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        cls.utilisateur_tour = new_test_user(
            cls.env, login="tour_clients", groups="chantrea_pharmacie.groupe_manager,hr.group_hr_user",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, (cls.pp.company_id | cls.mere).ids)],
            lang="en_US", tz="Asia/Phnom_Penh")
        cls.caisse.payment_method_ids.filtered(lambda m: m._chantrea_est_credit()).with_context(
            lang="en_US").name = "Customer Account"
        tarif = cls.env["product.pricelist"].create({
            "name": "Clinics (test)", "chantrea_tarif_pro": True, "company_id": False,
            "currency_id": cls.caisse.currency_id.id,
            "item_ids": [(0, 0, {"applied_on": "0_product_variant", "product_id": cls.paracetamol.id,
                                 "compute_price": "fixed", "fixed_price": 0.04})]})
        cls.clinique = cls.env["res.partner"].create({
            "name": "Clinique Sokha (test)", "is_company": True, "chantrea_client_pro": "clinique",
            "chantrea_plafond_credit": 0.5, "chantrea_tarif_id": tarif.id})
        cls.env["res.partner"].create({"name": "Patient (test)"})
        khr = cls.env.ref("base.KHR")
        cls.env["res.currency.rate"].create({"currency_id": khr.id, "name": fields.Date.today(), "rate": 4100,
                                             "company_id": cls.pp.company_id.root_id.id, "chantrea_source": "gdt"})

    def test_vente_a_credit(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaClientsCredit", login="tour_clients")
        self.env.invalidate_all()  # écrit par le navigateur
        commande = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid")
        self.assertEqual(commande.partner_id, self.clinique)
        self.assertEqual(commande.chantrea_credit, 0.8)
        self.assertEqual(commande.chantrea_credit_employe_id.name, "Sokha (pharmacien test)")
        self.assertTrue(commande.chantrea_credit_verifie)
        self.assertFalse(commande.chantrea_a_verifier)
        self.assertFalse(commande.account_move, "facturation mensuelle par défaut : pas de facture à la vente")

    def test_vente_a_credit_hors_ligne(self):
        """Lot 37 (D158) : hors ligne, crédit disponible caché ; dans le disponible sans accord, au-delà avec."""
        self.clinique.chantrea_plafond_credit = 1.0
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaClientsCreditHorsLigne", login="tour_clients")
        self.env.invalidate_all()  # écrit par le navigateur
        commandes = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid").sorted("id")
        self.assertEqual(commandes.mapped("chantrea_credit"), [0.4, 0.8])
        sans_accord, avec_accord = commandes
        self.assertFalse(sans_accord.chantrea_credit_employe_id)
        self.assertFalse(sans_accord.chantrea_a_verifier, sans_accord.chantrea_anomalie)
        self.assertEqual(avec_accord.chantrea_credit_employe_id.name, "Sokha (pharmacien test)")
        self.assertFalse(avec_accord.chantrea_credit_verifie, "PIN de la caisse : signalé")
        self.assertTrue(avec_accord.chantrea_a_verifier)

    def test_reglement_d_une_dette(self):
        self.clinique.chantrea_plafond_credit = 100
        societe = self.pp.company_id
        facture = self.env["account.move"].with_company(societe).create({
            "move_type": "out_invoice", "partner_id": self.clinique.id, "company_id": societe.id,
            "invoice_line_ids": [(0, 0, {"product_id": self.paracetamol.id, "quantity": 20, "price_unit": 0.05,
                                         "tax_ids": []})]})
        facture.action_post()
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaClientsReglement", login="tour_clients")
        self.env.invalidate_all()  # écrit par le navigateur
        reglement = self.caisse.current_session_id.order_ids.filtered("chantrea_reglement")
        self.assertEqual(reglement.partner_id, self.clinique)
        self.assertEqual(reglement.chantrea_reglement_montant, 0.6)
        self.assertEqual(reglement.chantrea_reglement_facture_ids, facture)
        self.assertFalse(reglement.lines)
        self.assertFalse(reglement.chantrea_a_verifier, reglement.chantrea_anomalie)
        self.assertEqual(sum(reglement.payment_ids.filtered(lambda p: p.payment_method_id.is_cash_count).mapped(
            "amount")), 0.6)
