"""Lot 17 : tiers payant (D83 à D87)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import TiersCase


@tagged("post_install", "-at_install", "chantrea")
class TestTiersPayant(TiersCase):

    def part(self, lignes, utilisateur=None, carte=None):
        carte = (carte or self.carte).with_user(utilisateur or self.caissier_pp)
        return carte.chantrea_part_tiers(lignes, self.caisse.id)

    def test_part_du_tiers(self):
        """D83, D85 : lignes couvertes × taux ; hors médicaments, ordonnance exigée, classe exclue, plafond de vente."""
        lignes = [{"product_id": self.paracetamol.id, "montant": 1.0, "ordonnance": False},
                  {"product_id": self.thermometre.id, "montant": 2.0, "ordonnance": False}]
        self.assertEqual(self.part(lignes)["montant"], 0.8, "le thermomètre n'est pas un médicament")
        self.tiers.ordonnance_requise = True
        self.assertEqual(self.part(lignes)["montant"], 0.0)
        lignes[0]["ordonnance"] = True
        self.assertEqual(self.part(lignes)["montant"], 0.8)
        classe = self.env["chantrea.pharmacie.classe"].create({"name": "Analgesics (test)", "code": "N02T"})
        sous_classe = self.env["chantrea.pharmacie.classe"].create({"name": "Other (test)", "parent_id": classe.id})
        self.paracetamol.product_tmpl_id.chantrea_classe_id = sous_classe
        self.tiers.classe_exclue_ids = classe
        self.assertEqual(self.part(lignes)["montant"], 0.0, "sous-classe d'une classe exclue")
        self.tiers.write({"classe_exclue_ids": [(5, 0, 0)], "plafond_vente": 0.5})
        resultat = self.part(lignes)
        self.assertEqual(resultat["montant"], 0.5)
        self.assertIn("Limit per sale", resultat["motifs"][0])

    def test_plafond_annuel_et_carte_expiree(self):
        """D84 : le plafond annuel se consomme vente après vente ; une carte expirée ne couvre rien."""
        self.carte.plafond_annuel = 1.0
        self.vente_tiers(0.8)  # 20 × 0,05 = 1 $ → 0,80
        lignes = [{"product_id": self.paracetamol.id, "montant": 1.0, "ordonnance": False}]
        resultat = self.part(lignes)
        self.assertAlmostEqual(resultat["montant"], 0.2)
        self.assertAlmostEqual(self.carte.reste_annee, 0.2)
        self.carte.date_fin = fields.Date.today() - timedelta(days=1)
        self.assertEqual(self.part(lignes)["montant"], 0.0)
        self.assertFalse(self.patient.chantrea_adhesions_pos, "plus envoyée à la caisse")

    def test_vente_prise_en_charge_et_controles(self):
        """D85 : prise en charge enregistrée ; pas un crédit au patient ; part trop grande ou carte d'un autre signalée."""
        commande = self.vente_tiers(0.8)
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        self.assertEqual(commande.chantrea_credit, 0.0, "le tiers payant n'est pas une vente à crédit")
        self.assertFalse(commande.to_invoice)
        prise = commande.chantrea_prise_ids
        self.assertEqual((prise.tiers_id, prise.montant_tiers, prise.montant_attendu, prise.state),
                         (self.tiers, 0.8, 0.8, "a_facturer"))
        trop = self.vente_tiers(1.0)
        self.assertIn("more than the 0.8 covered", trop.chantrea_anomalie)
        self.assertTrue(trop.chantrea_prise_ids.a_verifier)
        autre = self.env["res.partner"].create({"name": "Autre patient (test)"})
        commande = self.vente_tiers(0.8, patient=autre)
        self.assertIn("is not the card of", commande.chantrea_anomalie)

    def test_creance_sur_l_organisme_bordereau_et_paiement(self):
        """D86, D87 : à la clôture, la créance est sur l'assureur ; bordereau ; payé quand rapproché."""
        commande = self.vente_tiers(0.8)
        self.cloturer()
        prise = commande.chantrea_prise_ids
        self.assertEqual(prise.ligne_id.partner_id, self.assureur)
        self.assertEqual(prise.ligne_id.account_id.account_type, "asset_receivable")
        self.assertAlmostEqual(prise.ligne_id.balance, 0.8)
        lignes_patient = self.env["account.move.line"].search([("partner_id", "=", self.patient.id),
                                                               ("account_id.account_type", "=", "asset_receivable")])
        self.assertFalse(lignes_patient, "le patient ne doit rien")
        with self.assertRaises(AccessError):
            self.env["chantrea.tiers.bordereau"].with_user(self.pharmacien_pp).action_preparer_maintenant()
        bordereaux = self.env["chantrea.tiers.bordereau"]._preparer(fields.Date.today())
        self.assertEqual((bordereaux.tiers_id, bordereaux.prise_ids, bordereaux.montant_total), (self.tiers, prise, 0.8))
        self.assertEqual(prise.state, "facture")
        bordereaux.action_envoyer()
        self.assertEqual(bordereaux.state, "sent")
        self.assertTrue(self.env["ir.actions.report"]._render_qweb_pdf(
            "chantrea_pharmacie_tiers_payant.action_rapport_bordereau", bordereaux.ids)[0])
        # Paiement de l'assureur rapproché de la créance.
        paiement = self.env["account.payment"].with_company(self.pp.company_id).create({
            "payment_type": "inbound", "partner_type": "customer", "partner_id": self.assureur.id, "amount": 0.8,
            "company_id": self.pp.company_id.id})
        paiement.action_post()
        ligne_paiement = paiement.move_id.line_ids.filtered(lambda l: l.account_id == prise.ligne_id.account_id)
        (ligne_paiement | prise.ligne_id).reconcile()
        self.assertEqual(prise.state, "paye")
        self.assertTrue(bordereaux.paye)

    def test_refus_repris_sur_le_patient_ou_en_perte(self):
        """D87 : un refus transfère la créance de l'assureur au patient, ou en perte (compte des réglages)."""
        premiere = self.vente_tiers(0.8)
        seconde = self.vente_tiers(0.8)
        self.cloturer()
        bordereau = self.env["chantrea.tiers.bordereau"]._preparer(fields.Date.today())
        Refus = self.env["chantrea.tiers.refus"].with_user(self.manager)
        with self.assertRaises(AccessError):
            self.env["chantrea.tiers.refus"].with_user(self.pharmacien_pp).create({
                "prise_ids": [(6, 0, premiere.chantrea_prise_ids.ids)], "type": "patient", "motif": "x"}).action_refuser()
        Refus.create({"prise_ids": [(6, 0, premiere.chantrea_prise_ids.ids)], "type": "patient",
                      "motif": "Card not active at the date"}).action_refuser()
        prise = premiere.chantrea_prise_ids
        self.assertEqual(prise.state, "refuse_patient")
        self.assertTrue(prise.ligne_id.reconciled, "l'assureur ne la doit plus")
        du_patient = prise.refus_move_id.line_ids.filtered(lambda l: l.partner_id == self.patient)
        self.assertAlmostEqual(du_patient.balance, 0.8)
        refus_perte = Refus.create({"prise_ids": [(6, 0, seconde.chantrea_prise_ids.ids)], "type": "perte",
                                    "motif": "Medicine not covered"})
        with self.assertRaisesRegex(UserError, "account for third-party refusals"):
            refus_perte.action_refuser()
        compte = self.env["account.account"].search([("account_type", "=", "expense"),
                                                     *self.env["account.account"]._check_company_domain(self.mere)],
                                                    limit=1)
        self.mere.chantrea_tiers_compte_perte_id = compte
        refus_perte.action_refuser()
        self.assertEqual(seconde.chantrea_prise_ids.state, "refuse_perte")
        self.assertAlmostEqual(bordereau.montant_refuse, 1.6)
        self.assertTrue(bordereau.paye, "plus rien n'est dû")

    def test_droits(self):
        """Organismes : managers ; cartes : pharmaciens ; prises en charge : pas pour un caissier."""
        with self.assertRaises(AccessError):
            self.env["chantrea.tiers.payant"].with_user(self.pharmacien_pp).create({
                "name": "X", "partner_id": self.assureur.id})
        with self.assertRaises(AccessError):
            self.env["chantrea.adhesion"].with_user(self.caissier_pp).create({
                "partner_id": self.patient.id, "tiers_id": self.tiers.id, "numero": "X-1"})
        self.env["chantrea.adhesion"].with_user(self.pharmacien_pp).create({
            "partner_id": self.patient.id, "tiers_id": self.tiers.id, "numero": "AI-0002"})
        commande = self.vente_tiers(0.8)
        with self.assertRaises(AccessError):
            commande.chantrea_prise_ids.with_user(self.caissier_pp).read(["montant_tiers"])
        self.assertIn("chantrea.tiers.payant", self.env["pos.session"]._load_pos_data_models(self.caisse))
        self.assertTrue(self.methode_tiers, "moyen « Tiers payant » sur la caisse")
