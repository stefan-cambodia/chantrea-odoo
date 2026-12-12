"""Quatrième audit de sécurité (lot 31, D132) : prix de vente calculés et étiquettes (lot 27). Une attaque par test,
jouée avec les droits de l'attaquant (appel direct des méthodes publiques, comme par RPC)."""
from psycopg2 import IntegrityError

from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged
from odoo.tools import mute_logger

from .test_prix import PrixCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Prix(PrixCase):

    def test_s96_cout_d_achat_reserve_aux_managers(self):
        """Un pharmacien lisait le coût de référence (dernier achat, toutes pharmacies), le coefficient et la marge
        des propositions (R6)."""
        self.acheter(0.81)
        proposition = self.proposition()
        du_pharmacien = proposition.with_env(self.en_tant_que(self.pharmacien_pp))
        for champ in ("cout_reference", "coefficient", "marge", "prix_calcule", "purchase_order_id"):
            with self.assertRaises(AccessError):
                du_pharmacien.read([champ])
        self.assertEqual(du_pharmacien.read(["nouveau_prix"])[0]["nouveau_prix"], proposition.nouveau_prix)
        self.assertTrue(proposition.with_env(self.en_tant_que(self.manager)).read(["cout_reference", "marge"]))

    def test_s97_coefficient_ou_arrondi_negatif(self):
        """Un pas d'arrondi négatif (ou un coefficient) donnait un prix proposé à 0 ou négatif, appliqué en lot."""
        Classe = self.classe.with_env(self.en_tant_que(self.manager))
        for valeurs in ({"chantrea_prix_arrondi": -1.0}, {"chantrea_prix_coefficient": -2.0}):
            with self.assertRaises(IntegrityError), mute_logger("odoo.sql_db"), self.env.cr.savepoint():
                Classe.write(valeurs)
                self.env.flush_all()
        # Un coût minuscule sans pas d'arrondi ne propose jamais 0.
        self.mere.chantrea_prix_arrondi = 0.0
        self.modele.chantrea_classe_id = False
        self.mere.chantrea_prix_coefficient = 0.001
        self.acheter(0.0001)
        self.assertFalse(self.proposition().filtered(lambda p: p.nouveau_prix <= 0))

    def test_s98_etiquettes_d_une_autre_pharmacie_et_marques_effacees(self):
        """Un utilisateur sans droit sur les produits effaçait la marque « à imprimer » de tout le catalogue (sans
        rien imprimer) ; un pharmacien de Phnom Penh imprimait les prix et le taux de Siem Reap ; et 10 millions
        d'étiquettes occupaient le serveur."""
        self.modele.chantrea_etiquette_a_imprimer = True
        caissier = new_test_user(self.env, login="caissier_prix_audit", groups="point_of_sale.group_pos_user",
                                 company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        Assistant = self.env["product.label.layout"]
        with self.assertRaises(AccessError):
            Assistant.with_env(self.en_tant_que(caissier)).create({
                "product_tmpl_ids": [(6, 0, self.modele.ids)], "print_format": "chantrea_3x8",
                "chantrea_pharmacie_id": self.pp.id}).process()
        self.assertTrue(self.modele.chantrea_etiquette_a_imprimer)
        Rapport = self.env["report.chantrea_pharmacie_prix.etiquettes_rayon"].with_env(
            self.en_tant_que(self.pharmacien_pp))
        with self.assertRaises(AccessError):
            Rapport._get_report_values(self.modele.ids, {"pharmacie_id": self.sr.id})
        with self.assertRaises(UserError):
            Rapport._get_report_values([], {"pharmacie_id": self.pp.id,
                                            "quantity_by_product": {str(self.modele.id): 10_000_000}})
        self.assertTrue(Rapport._get_report_values([], {"pharmacie_id": self.pp.id,
                                                        "quantity_by_product": {str(self.modele.id): 3}})["pages"])

    def test_r14_regles_de_liste_de_prix_historisees(self):
        """Les remises et prix d'une liste de prix changeaient le prix payé sans laisser de trace (R14, ton choix :
        historiser) ; un produit ou une catégorie créés avec un coefficient échappaient au contrôle « manager »."""
        Historique = self.env["chantrea.prix.regle.historique"]
        env_manager = self.en_tant_que(self.manager)
        liste = self.env["product.pricelist"].with_env(env_manager).create(
            {"name": "Clinic pricelist (test)", "company_id": self.pp.company_id.id})
        regle = self.env["product.pricelist.item"].with_env(env_manager).create({
            "pricelist_id": liste.id, "applied_on": "1_product", "product_tmpl_id": self.modele.id,
            "compute_price": "percentage", "percent_price": 10.0})
        regle.write({"percent_price": 25.0})
        regle.write({"min_quantity": 1.0})  # rien ne change : pas de ligne
        regle.unlink()
        liste.action_archive()
        lignes = Historique.search([("pricelist_id", "=", liste.id)], order="id")
        self.assertEqual(lignes.mapped("action"), ["creee", "modifiee", "supprimee", "archivee"])
        self.assertEqual(lignes.user_id, self.manager)
        self.assertIn("10", lignes[1].avant)
        self.assertIn("25", lignes[1].apres)
        self.assertTrue(lignes[0].regle)
        self.assertEqual(lignes.company_id, self.pp.company_id)
        # Supprimer la liste garde ses règles dans l'historique.
        liste.action_unarchive()
        self.env["product.pricelist.item"].with_env(env_manager).create(
            {"pricelist_id": liste.id, "compute_price": "fixed", "fixed_price": 0.5})
        liste.with_env(env_manager).unlink()
        derniere = Historique.search([("liste", "ilike", "Clinic pricelist (test)")], limit=1)
        self.assertEqual((derniere.action, derniere.pricelist_id.id), ("supprimee", False))
        # Personne n'écrit l'historique à la main ; un pharmacien d'une autre pharmacie ne le lit pas.
        with self.assertRaises(AccessError):
            Historique.with_env(env_manager).create({"action": "creee"})
        with self.assertRaises(AccessError):
            lignes[0].with_env(env_manager).write({"apres": "0"})
        pharmacien_sr = new_test_user(self.env, login="pharmacien_sr_prix_audit",
                                      groups="chantrea_pharmacie.groupe_pharmacien", company_id=self.sr.company_id.id,
                                      company_ids=[(6, 0, self.sr.company_id.ids)])
        self.assertFalse(Historique.with_env(self.en_tant_que(pharmacien_sr)).search([("id", "in", lignes.ids)]))
        self.assertEqual(Historique.with_env(self.en_tant_que(self.pharmacien_pp)).search_count(
            [("id", "in", lignes.ids)]), 4)
        # Création d'un produit ou d'une catégorie avec une politique de prix : manager seulement.
        createur = new_test_user(self.env, login="createur_prix_audit",
                                 groups="product.group_product_manager,account.group_account_invoice",
                                 company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        env_createur = self.en_tant_que(createur)
        with self.assertRaises(AccessError):
            self.env["product.template"].with_env(env_createur).create(
                {"name": "Coefficient 9 (test)", "chantrea_prix_coefficient": 9.0})
        with self.assertRaises(AccessError):
            self.env["product.category"].with_env(env_createur).create(
                {"name": "Coefficient 9 (test)", "chantrea_prix_coefficient": 9.0})
        self.assertTrue(self.env["product.template"].with_env(env_createur).create(
            {"name": "Sans politique (test)", "chantrea_prix_coefficient": 0.0, "chantrea_prix_manuel": False}))
        createur.write({"group_ids": [(4, self.env.ref("chantrea_pharmacie.groupe_manager").id)]})
        self.assertTrue(self.env["product.category"].with_env(self.en_tant_que(createur)).create(
            {"name": "Coefficient 2 (test)", "chantrea_prix_coefficient": 2.0}))
