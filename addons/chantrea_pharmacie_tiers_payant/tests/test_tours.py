"""Tour de caisse du tiers payant (lot 17, D85), dans Chrome (image de test)."""
from datetime import timedelta

from odoo import fields
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursTiersPayant(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        # Un caissier (rôle « Assistant / Cashier » seul) : il ne lit pas les prises en charge.
        cls.utilisateur_tour = new_test_user(
            cls.env, login="tour_tiers", groups="chantrea_pharmacie.groupe_assistant",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)],
            lang="en_US", tz="Asia/Phnom_Penh")
        cls.caisse.payment_method_ids.filtered("chantrea_tiers_payant").with_context(
            lang="en_US").name = "Third-party payer"
        assureur = cls.env["res.partner"].create({"name": "Angkor Insurance (tour)", "is_company": True})
        cls.tiers = cls.env["chantrea.tiers.payant"].create({"name": "Angkor Insurance (tour)",
                                                             "partner_id": assureur.id, "taux": 80.0})
        cls.patient = cls.env["res.partner"].create({"name": "Sok Dara (adherent tour)"})
        cls.carte = cls.env["chantrea.adhesion"].create({
            "partner_id": cls.patient.id, "tiers_id": cls.tiers.id, "numero": "AI-TOUR",
            "date_fin": fields.Date.today() + timedelta(days=100)})

    def test_part_du_tiers_a_la_caisse(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaTiersPayant", login="tour_tiers")
        self.env.invalidate_all()  # écrit par le navigateur
        commande = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid")
        self.assertEqual(commande.partner_id, self.patient)
        self.assertEqual(commande.chantrea_adhesion_id, self.carte)
        prise = commande.chantrea_prise_ids
        self.assertEqual((prise.montant_tiers, prise.montant_attendu, prise.a_verifier), (0.8, 0.8, False))
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_plafond_annuel_hors_ligne(self):
        """Lot 37 (D157) : hors ligne, la part de l'assureur s'arrête au reste du plafond annuel gardé par la caisse."""
        self.carte.plafond_annuel = 1.0
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaTiersPayantHorsLigne", login="tour_tiers")
        self.env.invalidate_all()  # écrit par le navigateur
        commandes = self.caisse.current_session_id.order_ids.filtered(lambda o: o.state == "paid").sorted("id")
        self.assertEqual(commandes.chantrea_prise_ids.sorted("id").mapped("montant_tiers"), [0.8, 0.2])
        self.assertFalse(any(commandes.chantrea_prise_ids.mapped("a_verifier")))
        self.assertEqual(self.carte.sudo().reste_annee, 0.0)
