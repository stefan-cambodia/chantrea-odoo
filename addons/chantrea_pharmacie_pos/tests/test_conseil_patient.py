"""Lot 34 (D149, D151) : âge, grossesse et allaitement du patient sur sa fiche, réponses de la caisse, contrôle du
conseil au comptoir refait par le serveur (interactions avec l'historique, contre-indications au patient)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestConseilPatient(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.paracetamol.product_tmpl_id.chantrea_dci = "Paracetamol"
        cls.ibuprofene = cls.env["product.template"].create({
            "name": "Ibuprofen 400 mg (test)", "chantrea_medicament": True, "chantrea_dci": "Ibuprofen",
            "chantrea_age_min": 12, "chantrea_grossesse": "contre_indique", "chantrea_allaitement": "deconseille",
            "list_price": 0.06, "available_in_pos": True, "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-IB",
        }).product_variant_id
        cls.lot_ibu = cls.env["stock.lot"].create({"name": "IBU-1", "product_id": cls.ibuprofene.id,
                                                   "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        cls.env["stock.quant"]._update_available_quantity(
            cls.ibuprofene, cls.pp.warehouse_id.lot_stock_id, 50, lot_id=cls.lot_ibu)
        cls.interaction = cls.env["chantrea.interaction"].create({
            "a_dci": "Paracetamol", "b_dci": "Ibuprofen", "gravite": "eviter", "conseil_en": "Test advice"})
        cls.patient = cls.env["res.partner"].create({"name": "Srey (patiente test)",
                                                     "chantrea_consentement_sante": True})
        cls.sans_consentement = cls.env["res.partner"].create({"name": "Vuthy (patient test)"})

    def ecarts_conseil(self, commande):
        return commande.chantrea_ecart_ids.filtered(lambda e: e.cause == "conseil").mapped("texte")

    def test_fiche_du_patient(self):
        """La caisse ne reçoit que l'âge et deux cases, avec le consentement ; rien sans lui."""
        aujourdhui = fields.Date.today()
        self.assertIn("chantrea_sante_pos", self.env["res.partner"]._load_pos_data_fields(self.caisse))
        self.assertEqual(self.patient.chantrea_sante_pos, {"age": None, "enceinte": None, "allaite": None})
        self.patient.write({"chantrea_date_naissance": aujourdhui.replace(year=aujourdhui.year - 30),
                            "chantrea_terme_grossesse": aujourdhui + timedelta(days=60)})
        self.patient.invalidate_recordset(["chantrea_sante_pos"])
        self.assertEqual(self.patient.chantrea_sante_pos, {"age": 30, "enceinte": True, "allaite": None})
        self.assertFalse(self.sans_consentement.chantrea_sante_pos)
        with self.assertRaises(ValidationError):
            self.sans_consentement.chantrea_date_naissance = aujourdhui.replace(year=2000)
        with self.assertRaises(ValidationError):
            self.patient.chantrea_date_naissance = aujourdhui + timedelta(days=1)
        # Champs réservés aux pharmaciens : le caissier ne lit pas la fiche, seulement les valeurs de la caisse.
        with self.assertRaises(AccessError):
            self.patient.with_user(self.caissier_pp).read(["chantrea_terme_grossesse"])
        self.assertEqual(self.patient.with_user(self.caissier_pp).chantrea_sante_pos["enceinte"], True)

    def test_reponses_de_la_caisse(self):
        """Réponse enregistrée sur la fiche avec le consentement ; date de naissance connue jamais remplacée ;
        sans consentement, rien n'est gardé."""
        Partenaire = self.env["res.partner"].with_user(self.caissier_pp).with_company(self.pp.company_id)
        resultat = Partenaire.chantrea_noter_sante(self.patient.id, {"date_naissance": "1990-05-01", "terme": True,
                                                                      "allaite": True})
        self.assertEqual((resultat["enceinte"], resultat["allaite"]), (True, True))
        self.assertEqual(self.patient.chantrea_date_naissance, fields.Date.to_date("1990-05-01"))
        self.assertTrue(self.patient.chantrea_terme_grossesse > fields.Date.today())
        Partenaire.chantrea_noter_sante(self.patient.id, {"date_naissance": "2015-01-01"})
        self.assertEqual(self.patient.chantrea_date_naissance, fields.Date.to_date("1990-05-01"))
        with self.assertRaises(ValidationError):
            Partenaire.chantrea_noter_sante(self.patient.id, {"terme": "2099-01-01"})
        self.assertFalse(Partenaire.chantrea_noter_sante(self.sans_consentement.id, {"date_naissance": "1990-05-01"}))
        self.assertFalse(self.sans_consentement.chantrea_date_naissance)
        hors_caisse = new_test_user(self.env, login="hors_caisse_34", groups="base.group_user",
                                    company_id=self.pp.company_id.id)
        with self.assertRaises(AccessError):
            self.env["res.partner"].with_user(hors_caisse).chantrea_noter_sante(self.patient.id, {"allaite": True})

    def test_grossesse_et_allaitement_effaces_apres(self):
        hier = fields.Date.today() - timedelta(days=1)
        self.patient.write({"chantrea_terme_grossesse": hier, "chantrea_allaitement_jusqu": hier})
        self.env["res.partner"]._cron_chantrea_sante_echue()
        self.assertFalse(self.patient.chantrea_terme_grossesse or self.patient.chantrea_allaitement_jusqu)

    def test_serveur_contre_indication_au_patient(self):
        """D151 : enceinte et allaitante d'après la fiche ; ibuprofène contre-indiqué (grossesse) : accord vérifié
        d'un pharmacien exigé ; déconseillé (allaitement) : confirmé à la caisse."""
        demain = fields.Date.today() + timedelta(days=100)
        self.patient.write({"chantrea_terme_grossesse": demain, "chantrea_allaitement_jusqu": demain})
        sans_rien = self.commande([self.ligne(self.ibuprofene, self.lot_ibu)], partner_id=self.patient.id)
        textes = self.ecarts_conseil(sans_rien)
        self.assertEqual(len(textes), 2, textes)
        self.assertTrue(sans_rien.chantrea_a_verifier)
        # Confirmé à la caisse avec l'accord de Sokha (jeton du serveur lié aux médicaments approuvés).
        uuid_commande = "ci-34-ok"
        produits = str(self.ibuprofene.product_tmpl_id.id)
        valeurs, _d = self.ligne(self.ibuprofene, self.lot_ibu)
        valeurs["chantrea_controles"] = "grossesse,allaitement"
        bonne = self.commande(
            [(valeurs, None)], uuid_commande=uuid_commande, partner_id=self.patient.id,
            chantrea_ci_employe_id=self.sokha.id, chantrea_ci_produits=produits, chantrea_ci_motif="Vu le médecin",
            chantrea_ci_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id, "contre_indication", produits))
        self.assertTrue(bonne.chantrea_ci_verifie)
        self.assertEqual(self.ecarts_conseil(bonne), [])
        # Jeton d'une autre vente (ou fabriqué) : l'accord ne compte pas.
        valeurs, _d = self.ligne(self.ibuprofene, self.lot_ibu)
        valeurs["chantrea_controles"] = "grossesse,allaitement"
        fausse = self.commande(
            [(valeurs, None)], partner_id=self.patient.id, chantrea_ci_employe_id=self.sokha.id,
            chantrea_ci_produits=produits,
            chantrea_ci_jeton=jeton_validation(self.env, uuid_commande, self.sokha.id, "contre_indication", produits))
        self.assertFalse(fausse.chantrea_ci_verifie)
        self.assertEqual(len(self.ecarts_conseil(fausse)), 1)
        # L'approbateur ne vérifie pas la vente (D120).
        self.assertIn(self.sokha.user_id, bonne._chantrea_utilisateurs_impliques())

    def test_serveur_interaction_avec_l_historique(self):
        """D149 : patient choisi après les médicaments, vente hors ligne : l'interaction avec un médicament des 30
        derniers jours, non confirmée à la caisse, rend la vente à vérifier."""
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 4)],
                      partner_id=self.patient.id)
        non_confirmee = self.commande([self.ligne(self.ibuprofene, self.lot_ibu)], partner_id=self.patient.id)
        textes = self.ecarts_conseil(non_confirmee)
        self.assertEqual(len(textes), 1, textes)
        self.assertIn("Paracetamol 500 mg (test)", textes[0])
        valeurs, _d = self.ligne(self.ibuprofene, self.lot_ibu)
        valeurs["chantrea_controles"] = f"i{self.interaction.id}:{self.paracetamol.product_tmpl_id.id}"
        confirmee = self.commande([(valeurs, None)], partner_id=self.patient.id)
        self.assertEqual(self.ecarts_conseil(confirmee), [])
        # Sans patient, rien à refaire.
        self.assertEqual(self.ecarts_conseil(self.commande([self.ligne(self.ibuprofene, self.lot_ibu)])), [])

    def test_controles_figes_apres_paiement(self):
        """Les contrôles confirmés d'une vente payée ne se réécrivent pas après coup (audit du lot 33)."""
        commande = self.commande([self.ligne(self.ibuprofene, self.lot_ibu)], partner_id=self.patient.id)
        with self.assertRaises(AccessError):
            commande.lines.with_user(self.caissier_pp).write({"chantrea_controles": "grossesse"})
        with self.assertRaises(AccessError):
            commande.with_user(self.caissier_pp).write({"chantrea_ci_employe_id": self.sokha.id})
