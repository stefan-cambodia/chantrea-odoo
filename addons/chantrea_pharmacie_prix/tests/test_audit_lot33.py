"""Cinquième audit de sécurité (lot 33, D147) : les failles du lot 31 rejouées contre le code récent. Une attaque par
test, jouée avec les droits de l'attaquant."""
from odoo.exceptions import UserError
from odoo.tests import tagged

from .test_prix import PrixCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Prix(PrixCase):

    def test_s108_etiquettes_quantite_negative(self):
        """S98 (lot 31) plafonnait la somme des quantités lues dans l'adresse du rapport : une quantité négative la
        faisait passer sous le plafond, et une autre de 10 millions occupait encore le serveur."""
        Rapport = self.env["report.chantrea_pharmacie_prix.etiquettes_rayon"].with_env(
            self.en_tant_que(self.pharmacien_pp))
        with self.assertRaises(UserError):
            Rapport._get_report_values([], {"pharmacie_id": self.pp.id, "quantity_by_product": {
                str(self.modele.id): 10_000_000, "999999999": -9_999_999}})
