"""Lot 27 : prix de vente calculés (D128, D129), prix changés validés par un manager (D130), étiquettes (D131)."""
from collections import defaultdict

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_achats.tests.common import AchatsCase

from ..models.product_template import arrondi_haut


class PrixCase(AchatsCase):
    """Politique de prix de démonstration (repris par l'audit du lot 31)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere.write({"chantrea_prix_coefficient": 1.5, "chantrea_prix_arrondi": 0.05, "chantrea_prix_seuil": 3.0})
        cls.classe_parente = cls.env["chantrea.pharmacie.classe"].create({"name": "Cardiovascular (test)", "code": "CX"})
        cls.classe = cls.env["chantrea.pharmacie.classe"].create(
            {"name": "Calcium channel blockers (test)", "code": "CX08", "parent_id": cls.classe_parente.id})
        cls.modele = cls.medicament.product_tmpl_id
        cls.modele.write({"chantrea_classe_id": cls.classe.id, "list_price": 1.0})
        cls.Changement = cls.env["chantrea.prix.changement"]

    def acheter(self, prix, quantite=100, pharmacie=None, unite=None):
        return self.confirmer(self.commande(self.grossiste_a, [(self.medicament, quantite, prix, unite)],
                                            pharmacie=pharmacie))

    def proposition(self):
        return self.Changement.search([("product_tmpl_id", "=", self.modele.id), ("state", "=", "proposee")])



@tagged("post_install", "-at_install", "chantrea")
class TestPrix(PrixCase):

    # ------------------------------------------------------------------
    # Calcul (D128, D129)
    # ------------------------------------------------------------------
    def test_arrondi_haut(self):
        self.assertEqual(arrondi_haut(0.081, 0.05), 0.1)
        self.assertEqual(arrondi_haut(0.10, 0.05), 0.1, "déjà rond : inchangé")
        self.assertEqual(arrondi_haut(1.26, 0.25), 1.5)
        self.assertEqual(arrondi_haut(0.123, 0), 0.12)

    def test_coefficient_medicament_classe_categorie_societe(self):
        self.assertEqual(self.modele._chantrea_regle_prix(), (1.5, 0.05), "réglage de la société mère")
        self.modele.categ_id.chantrea_prix_coefficient = 1.6
        self.assertEqual(self.modele._chantrea_regle_prix()[0], 1.6, "catégorie")
        self.classe_parente.write({"chantrea_prix_coefficient": 1.3, "chantrea_prix_arrondi": 0.1})
        self.assertEqual(self.modele._chantrea_regle_prix(), (1.3, 0.1), "classe parente avant la catégorie")
        self.classe.chantrea_prix_coefficient = 1.25
        self.assertEqual(self.modele._chantrea_regle_prix(), (1.25, 0.1), "classe, arrondi de la parente")
        self.modele.chantrea_prix_coefficient = 2.0
        self.assertEqual(self.modele._chantrea_regle_prix()[0], 2.0, "coefficient propre au médicament")

    def test_cout_de_reference_dernier_achat_toutes_pharmacies(self):
        # Pas d'achat : coût d'Odoo le plus haut des pharmacies.
        self.medicament.with_company(self.pp.company_id).standard_price = 0.3
        self.medicament.with_company(self.sr.company_id).standard_price = 0.4
        self.assertAlmostEqual(self.modele._chantrea_couts_reference()[self.modele], 0.4)
        # Le dernier achat confirmé l'emporte, ramené à l'unité (boîte de 30 à 15 $ = 0,50 $).
        premier = self.acheter(15.0, quantite=2, unite=self.boite)
        self.assertAlmostEqual(self.modele._chantrea_couts_reference()[self.modele], 0.5)
        premier.date_approve = fields.Datetime.subtract(premier.date_approve, days=1)
        self.acheter(0.6, pharmacie=self.sr)
        self.assertAlmostEqual(self.modele._chantrea_couts_reference()[self.modele], 0.6, msg="toutes pharmacies")

    # ------------------------------------------------------------------
    # Prix changés (D130)
    # ------------------------------------------------------------------
    def test_achat_confirme_propose_un_prix_le_manager_applique(self):
        commande = self.acheter(0.81)
        proposition = self.proposition()
        self.assertEqual(proposition.origine, "achat")
        self.assertEqual(proposition.purchase_order_id, commande)
        self.assertAlmostEqual(proposition.cout_reference, 0.81)
        self.assertAlmostEqual(proposition.prix_calcule, 1.25, msg="0,81 × 1,5 = 1,215 → 1,25")
        self.assertAlmostEqual(proposition.ecart, 25.0)
        self.assertAlmostEqual(proposition.marge, (1.25 - 0.81) / 1.25 * 100, places=1)
        self.env["product.template"]._cron_prix()
        self.assertEqual((proposition.origine, proposition.purchase_order_id), ("achat", commande),
                         "même prix la nuit suivante : la proposition garde l'achat qui l'a fait naître")
        # Le pharmacien voit, sans décider ni changer le prix.
        du_pharmacien = proposition.with_env(self.en_tant_que(self.pharmacien_pp))
        self.assertFalse(du_pharmacien.peut_decider)
        with self.assertRaises(AccessError):
            du_pharmacien.action_appliquer()
        with self.assertRaises(AccessError):
            du_pharmacien.nouveau_prix = 1.1
        # Le manager ajuste puis applique : prix public, historique, étiquette à réimprimer.
        du_manager = proposition.with_env(self.en_tant_que(self.manager))
        du_manager.nouveau_prix = 1.2
        du_manager.action_appliquer()
        self.assertEqual(proposition.state, "appliquee")
        self.assertEqual(proposition.decide_par_id, self.manager)
        self.assertAlmostEqual(self.modele.list_price, 1.2)
        historique = self.modele.chantrea_prix_historique_ids
        self.assertEqual((historique.ancien_prix, historique.nouveau_prix, historique.origine, historique.user_id),
                         (1.0, 1.2, "proposition", self.manager))
        self.assertEqual(historique.changement_id, proposition)
        self.assertTrue(self.modele.chantrea_etiquette_a_imprimer)
        with self.assertRaises(UserError):
            du_manager.nouveau_prix = 1.3

    def test_seuil_proposition_unique_et_refus(self):
        self.acheter(0.68)  # 0,68 × 1,5 = 1,02 → 1,05 : +5 %, au-dessus du seuil de 3 %
        self.assertAlmostEqual(self.proposition().prix_calcule, 1.05)
        self.mere.chantrea_prix_seuil = 10.0
        self.env["product.template"]._cron_prix()
        self.assertFalse(self.proposition(), "sous le seuil : la proposition ouverte disparaît")
        self.mere.chantrea_prix_seuil = 3.0
        self.acheter(0.70)  # 1,05 → 1,05 : même proposition
        self.acheter(0.80)  # 1,20
        proposition = self.proposition()
        self.assertEqual(len(proposition), 1, "une seule proposition ouverte par produit, mise à jour")
        self.assertAlmostEqual(proposition.prix_calcule, 1.2)
        proposition.with_env(self.en_tant_que(self.manager)).action_refuser()
        self.env["product.template"]._cron_prix()
        self.assertFalse(self.proposition(), "refusé : pas reproposé tant que le calcul donne le même prix")
        self.acheter(0.90)
        self.assertAlmostEqual(self.proposition().prix_calcule, 1.35)

    def test_prix_manuel_et_politique_reservee_aux_managers(self):
        with self.assertRaises(AccessError):
            self.modele.with_env(self.en_tant_que(self.pharmacien_pp)).chantrea_prix_coefficient = 3.0
        with self.assertRaises(AccessError):
            self.classe.with_env(self.en_tant_que(self.pharmacien_pp)).chantrea_prix_coefficient = 3.0
        self.modele.with_env(self.en_tant_que(self.manager)).chantrea_prix_manuel = True
        self.acheter(2.0)
        self.assertFalse(self.proposition(), "prix fixé à la main : jamais proposé")
        # Une modification à la main est gardée dans l'historique.
        self.modele.list_price = 4.0
        self.assertEqual(self.modele.chantrea_prix_historique_ids.origine, "manuel")

    def test_champs_tenus_par_l_application(self):
        self.acheter(0.81)
        proposition = self.proposition().with_env(self.en_tant_que(self.manager))
        for valeurs in ({"state": "appliquee"}, {"prix_calcule": 0.5}, {"ancien_prix": 0.5}):
            with self.assertRaises(AccessError):
                proposition.write(valeurs)
        with self.assertRaises(AccessError):
            self.env["chantrea.prix.changement"].with_env(self.en_tant_que(self.manager)).create(
                {"product_tmpl_id": self.modele.id, "nouveau_prix": 9.0})
        with self.assertRaises(AccessError):
            self.modele.chantrea_prix_historique_ids.with_env(self.en_tant_que(self.manager)).write(
                {"nouveau_prix": 0.1})

    def test_point_d_attention_pour_les_managers(self):
        self.acheter(0.81)
        vide = defaultdict(lambda: defaultdict(float))
        Pharmacie = self.env["chantrea.pharmacie"]
        points = Pharmacie.with_env(self.en_tant_que(self.manager))._points_attention(self.pp, vide, vide)
        self.assertTrue(any("sale price change(s) to validate" in p["texte"] for p in points))
        points = Pharmacie.with_env(self.en_tant_que(self.pharmacien_pp))._points_attention(self.pp, vide, vide)
        self.assertFalse(any("sale price" in p["texte"] for p in points), "le pharmacien ne décide pas des prix")

    # ------------------------------------------------------------------
    # Étiquettes de rayon (D131)
    # ------------------------------------------------------------------
    def test_etiquettes_bilingues_dollars_et_riels(self):
        self.modele.write({"list_price": 1.23, "chantrea_dosage": "5 mg", "barcode": "8850000000017"})
        self.modele.with_context(lang="km_KH").name = "អាំឡូឌីពីន ៥ មីលីក្រាម"
        self.pp.write({"chantrea_taux_mode": "fixe", "chantrea_taux_fixe": 4100.0, "chantrea_arrondi_khr": 100})
        assistant = self.env["product.label.layout"].with_context(allowed_company_ids=self.pp.company_id.ids).create({
            "product_tmpl_ids": [(6, 0, self.modele.ids)], "print_format": "chantrea_3x8", "custom_quantity": 2,
            "chantrea_pharmacie_id": self.pp.id})
        rapport, donnees = assistant._prepare_report_data()
        self.assertEqual(rapport, "chantrea_pharmacie_prix.action_etiquettes_rayon")
        html = self.env["ir.actions.report"]._render_qweb_html(rapport, self.modele.ids, data=donnees)[0].decode()
        self.assertIn("Amlodipine 5 mg (test)", html)
        self.assertIn("អាំឡូឌីពីន", html)
        self.assertIn("5,100 ៛", html, "1,23 $ × 4 100 = 5 043 ៛ arrondis à 100 au-dessus")
        self.assertEqual(html.count('class="chantrea-etiquette"'), 2 + 1, "2 étiquettes et une case vide")
        self.assertTrue(self.modele.chantrea_etiquette_a_imprimer)
        assistant.process()
        self.assertFalse(self.modele.chantrea_etiquette_a_imprimer, "imprimée : plus à réimprimer")
