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
