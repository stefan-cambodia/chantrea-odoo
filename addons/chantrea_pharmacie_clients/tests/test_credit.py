"""Clients pros (D67) : crédit au compte client, tarif du client ; plafond et accord du pharmacien (D68)."""
from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

from .common import ClientsCase


@tagged("post_install", "-at_install", "chantrea")
class TestCredit(ClientsCase):

    def test_compte_client_sur_chaque_caisse(self):
        self.assertEqual(len(self.compte_client), 1, "« Customer Account » sur la caisse créée par « New till »")
        deuxieme = self.env["pos.config"].browse(self.pp.action_nouvelle_caisse()["res_id"])
        self.assertTrue(deuxieme.payment_method_ids.filtered(lambda m: m._chantrea_est_credit()))

    def test_client_pro_reserve_aux_managers(self):
        contacts = self.clinique.with_user(self.gestionnaire_contacts)
        with self.assertRaises(AccessError):
            contacts.chantrea_plafond_credit = 1000
        contacts.phone = "012 345 678"  # le reste de la fiche reste modifiable

    def test_credit_refuse_a_un_patient(self):
        patient = self.env["res.partner"].create({"name": "Patient sans crédit (test)"})
        commande = self.vente_a_credit(patient)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertIn("not allowed credit", commande.chantrea_anomalie)

    def test_credit_sous_le_plafond_puis_dette(self):
        commande = self.vente_a_credit(self.clinique, 100)  # 5 $
        self.assertEqual(commande.chantrea_credit, 5.0)
        self.assertFalse(commande.chantrea_a_verifier)
        situation = self.clinique.chantrea_situation_credit()
        self.assertEqual((situation["dette"], situation["retard"]), (5.0, 0), "vente de la session ouverte")
        # R8 (audit du lot 16) : la caisse demande si le crédit passe ; un caissier n'a pas les montants.
        self.assertNotIn("chantrea_dette", self.env["res.partner"]._load_pos_data_fields(self.caisse))
        caissier = self.clinique.with_user(self.caissier_pp)
        situation = caissier.chantrea_situation_credit(6.0)
        self.assertEqual(situation, {"autorise": True, "motifs": [{"type": "plafond"}]}, "5 + 6 > 10, sans montant")
        self.assertEqual(caissier.chantrea_situation_credit(4.0)["motifs"], [])
        with self.assertRaises(AccessError):
            caissier.read(["chantrea_dette"])
        self.assertEqual(self.clinique.with_user(self.pharmacien_pp).chantrea_situation_credit(6.0)["motifs"][0]["dette"],
                         5.0)

    def test_plafond_depasse_accord_du_pharmacien(self):
        # Assez de boîtes pour les 480 vendues : sinon la vente est signalée « au-delà du stock » (lot 37, D156).
        self.env["stock.quant"]._update_available_quantity(
            self.paracetamol, self.pp.warehouse_id.lot_stock_id, 400, lot_id=self.lots[(self.paracetamol, "LOIN")])
        self.vente_a_credit(self.clinique, 160)  # 8 $
        sans_accord = self.vente_a_credit(self.clinique, 60)  # + 3 $ > 10 $
        self.assertTrue(sans_accord.chantrea_a_verifier)
        self.assertIn("Credit limit", sans_accord.chantrea_anomalie)
        uuid = "a1b2c3d4-0000-4000-8000-000000000013"
        avec_accord = self.vente_a_credit(self.clinique, 60, uuid_commande=uuid, chantrea_credit_employe_id=self.sokha.id,
                                          chantrea_credit_motif="Regular clinic", chantrea_credit_plafond="3.00",
                                          chantrea_credit_jeton=jeton_validation(self.env, uuid, self.sokha.id,
                                                                                 "credit", "3.00"))
        self.assertTrue(avec_accord.chantrea_credit_verifie)
        self.assertFalse(avec_accord.chantrea_a_verifier)
        # S21 (audit du lot 16) : un accord de 3 $ ne couvre pas 10 $ de crédit.
        uuid = "a1b2c3d4-0000-4000-8000-000000000014"
        trop = self.vente_a_credit(self.clinique, 200, uuid_commande=uuid, chantrea_credit_employe_id=self.sokha.id,
                                   chantrea_credit_motif="Regular clinic", chantrea_credit_plafond="3.00",
                                   chantrea_credit_jeton=jeton_validation(self.env, uuid, self.sokha.id, "credit", "3.00"))
        self.assertIn("more than what", trop.chantrea_anomalie)

    def test_facture_en_retard(self):
        self.clinique.chantrea_plafond_credit = 1000
        facture = self.env["account.move"].with_company(self.pp.company_id).create({
            "move_type": "out_invoice", "partner_id": self.clinique.id,
            "invoice_line_ids": [(0, 0, {"name": "Old invoice", "quantity": 1, "price_unit": 20, "tax_ids": []})]})
        facture.action_post()
        # Échéance passée (une facture ne se date pas avant la date de verrouillage de la démo).
        facture.line_ids.filtered(lambda l: l.account_id.account_type == "asset_receivable").date_maturity = \
            fields.Date.subtract(fields.Date.today(), days=90)
        self.assertEqual(self.clinique.chantrea_situation_credit()["retard"], 90)
        commande = self.vente_a_credit(self.clinique, 10)
        self.assertIn("overdue by 90 days", commande.chantrea_anomalie)

    def test_tarif_du_client_pro_charge(self):
        tarif = self.env["product.pricelist"].create({
            "name": "Clinics (test)", "chantrea_tarif_pro": True, "company_id": False, "currency_id": self.caisse.currency_id.id})
        self.assertIn(tarif, self.caisse._get_available_pricelists())
        self.assertNotIn(tarif, self.caisse.available_pricelist_ids, "pas dans les tarifs au choix")
        self.clinique.chantrea_tarif_id = tarif
        self.assertIn("chantrea_tarif_id", self.env["res.partner"]._load_pos_data_fields(self.caisse))
