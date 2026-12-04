"""Données patients (lot 4) : consentement, allergies lisibles par la caisse, notes réservées aux
pharmaciens, historique des délivrances."""
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestPatients(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.j01 = cls.env.ref("chantrea_pharmacie.classe_atc_j01")
        cls.amoxicilline.product_tmpl_id.write({"chantrea_classe_id": cls.j01.id, "chantrea_dci": "Amoxicillin"})
        cls.patient = cls.env["res.partner"].create({"name": "Sok Dara (patient test)"})

    def test_consentement_obligatoire(self):
        with self.assertRaises(ValidationError):
            self.patient.chantrea_allergie_dci = "aspirin"
        self.patient.write({"chantrea_consentement_sante": True, "chantrea_allergie_dci": "Aspirin, Mefloquine",
                            "chantrea_allergie_classe_ids": [(6, 0, self.j01.ids)]})
        self.assertEqual(self.patient.chantrea_allergies_pos["dci"], ["aspirin", "mefloquine"])
        self.assertEqual(self.patient.chantrea_allergies_pos["classes"][0]["id"], self.j01.id)

    def test_cles_allergie_du_medicament(self):
        sous_classe = self.env["chantrea.pharmacie.classe"].create(
            {"name": "Penicillins (test)", "code": "J01C", "parent_id": self.j01.id})
        self.amoxicilline.product_tmpl_id.chantrea_classe_id = sous_classe
        cles = self.amoxicilline.product_tmpl_id.chantrea_cles_allergie
        self.assertEqual(cles["classes"][:2], [sous_classe.id, self.j01.id], "classe puis ses parentes")
        self.assertEqual(cles["dci"], "amoxicillin")

    def test_allergies_chargees_par_la_caisse_notes_reservees(self):
        self.patient.write({"chantrea_consentement_sante": True, "chantrea_allergie_dci": "aspirin",
                            "chantrea_notes_sante": "Pregnant"})
        self.assertIn("chantrea_allergies_pos", self.env["res.partner"]._load_pos_data_fields(self.caisse))
        lu = self.patient.with_user(self.caissier_pp).read(["chantrea_allergies_pos"])[0]
        self.assertEqual(lu["chantrea_allergies_pos"]["dci"], ["aspirin"], "alerte de sécurité à la caisse")
        with self.assertRaises(AccessError):
            self.patient.with_user(self.caissier_pp).read(["chantrea_notes_sante"])
        self.assertEqual(self.patient.with_user(self.pharmacien_pp).read(["chantrea_notes_sante"])[0]
                         ["chantrea_notes_sante"], "Pregnant")

    def test_historique_des_delivrances(self):
        delivrance = self.delivrance(numero_ordonnance="RX-P1")
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        commande.partner_id = self.patient
        self.assertEqual(commande.chantrea_delivrance_ids.partner_id, self.patient)
        self.assertEqual(self.patient.chantrea_nb_delivrances, 1)
        action = self.patient.action_chantrea_voir_delivrances()
        self.assertEqual(self.env["chantrea.delivrance"].search(action["domain"]), commande.chantrea_delivrance_ids)

    def test_medicaments_recents_du_patient(self):
        """D66 : la caisse charge les médicaments du patient des 30 derniers jours (clés d'interaction)."""
        self.paracetamol.product_tmpl_id.chantrea_dci = "Paracetamol"
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 4)])
        commande.partner_id = self.patient
        self.patient.invalidate_recordset(["chantrea_medicaments_recents"])
        recents = self.patient.chantrea_medicaments_recents
        self.assertEqual([r["dci"] for r in recents], ["paracetamol"])
        self.assertIn("chantrea_medicaments_recents", self.env["res.partner"]._load_pos_data_fields(self.caisse))

    def test_interaction_a_deux_cotes(self):
        """D66 : chaque côté d'une interaction a un nom générique ou une classe ; la caisse les charge."""
        with self.assertRaises(ValidationError):
            self.env["chantrea.interaction"].create({"a_dci": "Warfarin", "conseil_en": "Bleeding"})
        interaction = self.env["chantrea.interaction"].create({
            "a_dci": "Warfarin", "b_classe_id": self.j01.id, "gravite": "contre_indique", "conseil_en": "Bleeding"})
        self.assertIn("Warfarin", interaction.name)
        session = self.session
        donnees = session.with_user(self.caissier_pp).with_company(self.pp.company_id).load_data(["chantrea.interaction"])
        self.assertEqual([i["a_dci"] for i in donnees["chantrea.interaction"]], ["Warfarin"])
