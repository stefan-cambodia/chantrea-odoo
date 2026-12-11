"""Ordonnances créées ou retrouvées à la réception des ventes ; journal des dérogations."""
from odoo.exceptions import AccessError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestOrdonnances(VenteCaisseCase):

    def vendre_sur_ordonnance(self, produit, **valeurs):
        delivrance = self.delivrance(**valeurs)
        return self.commande([self.ligne(produit, self.lots[(produit, "LOIN")], delivrance_uuid=delivrance["uuid"])],
                             [delivrance])

    def test_ordonnance_creee_a_la_vente(self):
        commande = self.vendre_sur_ordonnance(self.amoxicilline, numero_ordonnance="RX-100", patient_nom="Sok")
        ordonnance = commande.chantrea_delivrance_ids.ordonnance_id
        self.assertEqual(ordonnance.numero, "RX-100")
        self.assertEqual(ordonnance.pharmacie_id, self.pp)
        self.assertEqual(ordonnance.patient_nom, "Sok")
        self.assertEqual(ordonnance.pharmacien_id, self.sokha)
        self.assertEqual(ordonnance.commande_ids, commande)
        self.assertEqual(ordonnance.ligne_ids.product_id, self.amoxicilline)

    def test_meme_ordonnance_retrouvee(self):
        """Renouvellement : même n°, même prescripteur (casse et espaces près), même date."""
        premiere = self.vendre_sur_ordonnance(self.amoxicilline, numero_ordonnance="RX-200")
        seconde = self.vendre_sur_ordonnance(self.diazepam, numero_ordonnance=" rx-200 ", prescripteur_nom="DR  CHAN")
        ordonnance = premiere.chantrea_delivrance_ids.ordonnance_id
        self.assertEqual(seconde.chantrea_delivrance_ids.ordonnance_id, ordonnance)
        self.assertEqual(ordonnance.nb_ventes, 2)
        autre = self.vendre_sur_ordonnance(self.amoxicilline, numero_ordonnance="RX-200", prescripteur_nom="Dr Sok")
        self.assertNotEqual(autre.chantrea_delivrance_ids.ordonnance_id, ordonnance, "autre prescripteur")

    def test_derogation_sans_ordonnance(self):
        commande = self.vendre_sur_ordonnance(self.amoxicilline, type="derogation", motif_derogation="Patient suivi",
                                              numero_ordonnance=False)
        self.assertFalse(commande.chantrea_delivrance_ids.ordonnance_id)
        action = self.env.ref("chantrea_pharmacie_registres.action_journal_derogations")
        journal = self.env["chantrea.delivrance"].search([("type", "=", "derogation")])
        self.assertEqual(action.domain, "[('type', '=', 'derogation')]")
        self.assertIn(commande.chantrea_delivrance_ids, journal)

    def test_ordonnances_reservees_aux_pharmaciens(self):
        commande = self.vendre_sur_ordonnance(self.amoxicilline)
        ordonnance = commande.chantrea_delivrance_ids.ordonnance_id
        self.assertTrue(ordonnance.with_user(self.pharmacien_pp).with_company(self.pp.company_id).read(["numero"]))
        with self.assertRaises(AccessError):
            ordonnance.with_user(self.caissier_pp).read(["patient_nom"])

    def test_ordonnance_creee_par_un_caissier(self):
        """La caisse (caissier, sans droit sur les ordonnances) crée quand même l'ordonnance."""
        self.env = self.en_tant_que(self.caissier_pp)
        saisie = self.delivrance(numero_ordonnance="RX-300", patient_nom="Dara")
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], 1,
                                             saisie["uuid"])], [saisie])
        self.assertEqual(commande.chantrea_delivrance_ids.sudo().ordonnance_id.numero, "RX-300")

    def test_menu_des_ventes_a_verifier(self):
        """Prescriptions › Sales to check : les écarts de la vente signalée, à vérifier et groupés par cause
        (lot 25, D119), pour le pharmacien."""
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        sans_ecart = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])])
        menu = self.env.ref("chantrea_pharmacie_registres.menu_ventes_a_verifier")
        Menu = self.env["ir.ui.menu"]
        chemin = {menu.id, menu.parent_id.id}  # le menu et son parent (Prescriptions, réservé aux pharmaciens)
        self.assertLessEqual(chemin, Menu.with_user(self.pharmacien_pp)._visible_menu_ids(), "menu du pharmacien")
        self.assertFalse(chemin <= Menu.with_user(self.caissier_pp)._visible_menu_ids(), "pas du caissier")
        action = menu.action
        self.assertEqual(action.res_model, "chantrea.vente.ecart")
        self.assertIn("search_default_a_verifier", action.context)
        self.assertIn("search_default_par_cause", action.context)
        trouvees = self.env["chantrea.vente.ecart"].with_user(self.pharmacien_pp).search(
            [("verifiee", "=", False)]).order_id
        self.assertIn(commande, trouvees)
        self.assertNotIn(sans_ecart, trouvees)
