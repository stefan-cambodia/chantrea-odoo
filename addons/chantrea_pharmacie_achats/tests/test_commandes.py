"""Lot 15 : droits d'achat (D75), prix fournisseurs (D77), marge à la commande (D78)."""
from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import AchatsCase


@tagged("post_install", "-at_install", "chantrea")
class TestCommandes(AchatsCase):

    def test_le_pharmacien_prepare_le_manager_confirme(self):
        commande = self.commande(self.grossiste_a, [(self.medicament, 300, 0.5, None)], utilisateur=self.pharmacien_pp)
        self.assertEqual(commande.chantrea_pharmacie_id, self.pp)
        with self.assertRaisesRegex(AccessError, "Only a pharmacies manager"):
            commande.with_env(self.en_tant_que(self.pharmacien_pp)).button_confirm()
        self.assertEqual(commande.state, "draft")
        # L'assistant ne voit pas les achats.
        with self.assertRaises(AccessError):
            commande.with_env(self.en_tant_que(self.caissier_pp)).check_access("read")
        self.confirmer(commande)
        self.assertEqual(commande.state, "purchase")
        self.assertFalse(commande.chantrea_prix_acceptes_par)

    def test_prix_ramene_a_l_unite(self):
        commande = self.commande(self.grossiste_a, [(self.medicament, 10, 15.0, self.boite)])
        ligne = commande.order_line
        self.assertAlmostEqual(ligne.chantrea_prix_unite, 0.5)
        self.assertAlmostEqual(ligne.chantrea_prix_vente, 1.0)
        self.assertAlmostEqual(ligne.chantrea_marge, 50.0)
        self.assertFalse(ligne.chantrea_alerte_marge)

    def test_marge_faible_acceptee_par_le_manager(self):
        self.mere.chantrea_achat_marge_min = 20.0
        commande = self.commande(self.grossiste_a, [(self.medicament, 300, 0.85, None)])
        self.assertTrue(commande.order_line.chantrea_alerte_marge)
        self.assertTrue(commande.chantrea_alerte_marge)
        action = commande.with_env(self.en_tant_que(self.manager)).button_confirm()
        self.assertEqual(action["res_model"], "chantrea.confirmation.prix")
        self.assertEqual(commande.state, "draft")
        assistant = self.en_tant_que(self.manager)["chantrea.confirmation.prix"].browse(action["res_id"])
        self.assertEqual(assistant.ligne_ids, commande.order_line)
        with self.assertRaisesRegex(UserError, "Tick the box"):
            assistant.action_confirmer()
        assistant.accepte = True
        assistant.action_confirmer()
        self.assertEqual(commande.state, "purchase")
        self.assertEqual(commande.chantrea_prix_acceptes_par, self.manager)
        self.assertTrue(commande.chantrea_prix_acceptes_le)
        # Seuil à 0 % : alerte seulement quand le prix d'achat atteint le prix de vente.
        self.mere.chantrea_achat_marge_min = 0.0
        self.assertFalse(self.commande(self.grossiste_a, [(self.medicament, 1, 0.99, None)]).chantrea_alerte_marge)
        self.assertTrue(self.commande(self.grossiste_a, [(self.medicament, 1, 1.0, None)]).chantrea_alerte_marge)

    def test_moins_cher_ailleurs(self):
        self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 300, 0.40, None)]))
        chere = self.commande(self.grossiste_b, [(self.medicament, 300, 0.50, None)])
        ligne = chere.order_line
        self.assertTrue(ligne.chantrea_alerte_prix)
        self.assertEqual(ligne.chantrea_meilleur_fournisseur_id, self.grossiste_a)
        self.assertAlmostEqual(ligne.chantrea_meilleur_prix, 0.40)
        # Moins de 5 % d'écart : pas d'alerte ; le fournisseur lui-même n'est pas comparé à lui-même.
        self.assertFalse(self.commande(self.grossiste_b, [(self.medicament, 300, 0.41, None)]).chantrea_alerte_prix)
        self.assertFalse(self.commande(self.grossiste_a, [(self.medicament, 300, 0.60, None)]).chantrea_alerte_prix)

    def test_tarif_mis_a_jour_a_la_confirmation(self):
        modele = self.medicament.product_tmpl_id
        self.env["product.supplierinfo"].create({
            "partner_id": self.grossiste_a.id, "product_tmpl_id": modele.id, "min_qty": 1000, "price": 0.3})
        self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 10, 15.0, self.boite)]))
        base = modele.seller_ids.filtered(lambda s: s.partner_id == self.grossiste_a and s.min_qty <= 1)
        self.assertEqual(len(base), 1)
        self.assertEqual((base.price, base.product_uom_id), (15.0, self.boite))
        self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 300, 0.45, None)]))
        self.assertEqual((base.price, base.product_uom_id), (0.45, self.medicament.uom_id))
        palier = modele.seller_ids.filtered(lambda s: s.min_qty == 1000)
        self.assertEqual(palier.price, 0.3)  # tarif par quantité jamais touché

    def test_comparaison_des_prix(self):
        self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 10, 15.0, self.boite)]))
        self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 300, 0.6, None)], pharmacie=self.sr))
        # Tarif en riels du grossiste B : 1 600 ៛ le comprimé à 4 000 ៛ le dollar = 0,40 $.
        riel = self.env.ref("base.KHR")
        riel.active = True
        self.env["res.currency.rate"].create({"currency_id": riel.id, "rate": 4000, "name": fields.Date.today(),
                                              "company_id": self.mere.id})
        self.env["product.supplierinfo"].create({
            "partner_id": self.grossiste_b.id, "product_tmpl_id": self.medicament.product_tmpl_id.id,
            "min_qty": 1, "price": 1600, "currency_id": riel.id})
        self.env.flush_all()
        self.env.invalidate_all()  # vue SQL : les lignes déjà lues sont en cache
        # Une ligne par pharmacie : achats de la pharmacie, tarifs communs (R6, audit du lot 16).
        prix = self.env["chantrea.prix.fournisseur"].search([("product_id", "=", self.medicament.id)])
        a = prix.filtered(lambda p: p.partner_id == self.grossiste_a and p.pharmacie_id == self.pp)
        b = prix.filtered(lambda p: p.partner_id == self.grossiste_b and p.pharmacie_id == self.pp)
        a_sr = prix.filtered(lambda p: p.partner_id == self.grossiste_a and p.pharmacie_id == self.sr)
        self.assertAlmostEqual(a.dernier_prix, 0.5)
        self.assertEqual((a.quantite, a.nb_commandes), (300, 1))
        self.assertAlmostEqual(a_sr.dernier_prix, 0.6)
        self.assertEqual((a_sr.quantite, a_sr.nb_commandes), (300, 1))
        self.assertAlmostEqual(a.tarif, 0.6)  # tarif commun, mis à jour par la dernière commande
        self.assertAlmostEqual(b.tarif, 0.4)
        self.assertTrue(b.meilleur)
        self.assertFalse(a.meilleur)
        self.assertAlmostEqual(a.ecart, 25.0)  # 0,50 contre 0,40
        self.assertAlmostEqual(a.marge, 50.0)
        self.assertAlmostEqual(a_sr.marge, 40.0)
        self.mere.chantrea_achat_marge_min = 45.0
        faibles = prix.search([("marge_faible", "=", True)])
        self.assertIn(a_sr, faibles)
        self.assertNotIn(a, faibles)
        self.assertNotIn(b, faibles)
        # Le pharmacien de Phnom Penh ne voit pas les achats d'Angkor.
        vus = self.en_tant_que(self.pharmacien_pp)["chantrea.prix.fournisseur"].search(
            [("product_id", "=", self.medicament.id)])
        self.assertEqual(vus.pharmacie_id, self.pp)
