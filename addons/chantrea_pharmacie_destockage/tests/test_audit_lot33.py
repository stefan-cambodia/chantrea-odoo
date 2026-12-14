"""Cinquième audit de sécurité (lot 33, D146) : déstockage des lots bientôt périmés (lot 32). Une attaque par test,
jouée avec les droits de l'attaquant (appel direct des méthodes publiques, ou vente fabriquée envoyée à
sync_from_ui)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import tagged

from .test_destockage import DestockageCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Destockage(DestockageCase):

    def test_s106_ligne_de_plusieurs_lots(self):
        """Une ligne fabriquée avec deux lots (celui en déstockage et un autre) : toute sa quantité passait au prix
        réduit, sans écart ni accord du pharmacien (la remise validée était sortie du plafond de D61)."""
        self.nuit()
        self.valider(self.de(self.lot_creme))
        autre = self.creer_lot(self.creme, "CREME-400", 400, 100)
        valeurs, _d = self.ligne_destockage(self.lot_creme, 20.0)
        valeurs.update(qty=10, price_subtotal=80.0, price_subtotal_incl=80.0,
                       pack_lot_ids=[[0, 0, {"lot_name": self.lot_creme.name}], [0, 0, {"lot_name": autre.name}]])
        self.mere.chantrea_remise_max = 10.0
        commande = self.commande([(valeurs, None)])
        self.assertIn("destockage", commande.chantrea_ecart_ids.mapped("cause"))
        self.assertFalse(commande.lines.chantrea_destockage_id)
        self.assertAlmostEqual(commande.chantrea_remise_max_ligne, 20.0, msg="remise soumise au plafond de D61")

    def test_s107_vente_datee_avant_la_fin_de_la_remise(self):
        """Une vente reçue après l'arrêt de la remise mais datée d'avant (date reculée par la caisse) gardait la
        remise sans écart. Comme une vente reçue en retard sans pharmacien (S86), elle est à vérifier."""
        self.nuit()
        creme = self.de(self.lot_creme)
        self.valider(creme)
        maintenant = fields.Datetime.now()
        creme.sudo().write({"debut": maintenant - timedelta(days=3), "fin": maintenant - timedelta(hours=1),
                            "state": "arretee"})
        il_y_a_deux_heures = fields.Datetime.to_string(maintenant - timedelta(hours=2))
        commande = self.commande([self.ligne_destockage(self.lot_creme, 20.0)], date_order=il_y_a_deux_heures)
        self.assertIn("destockage", commande.chantrea_ecart_ids.mapped("cause"))
        self.assertIn("ended before the sale reached the server", commande.chantrea_anomalie)
        # Vendue pendant la remise et reçue aussitôt : rien à signaler.
        creme.sudo().write({"fin": False, "state": "en_cours"})
        commande = self.commande([self.ligne_destockage(self.lot_creme, 20.0)])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_s108_pastilles_quantite_negative(self):
        """Le plafond de 1 000 pastilles portait sur la somme des quantités de l'adresse du rapport : une quantité
        négative la faisait passer, et 10 millions de pastilles occupaient le serveur."""
        self.nuit()
        creme = self.de(self.lot_creme)
        self.valider(creme)
        Rapport = self.env["report.chantrea_pharmacie_destockage.pastilles"].with_env(
            self.en_tant_que(self.pharmacien_pp))
        with self.assertRaises(UserError):
            Rapport._get_report_values(creme.ids, {"quantites": {str(creme.id): 10_000_000,
                                                                 "999999999": -9_999_999}})

    def test_s109_prix_reduit_nul_ou_negatif(self):
        """Le manager pouvait mettre un prix réduit négatif (motif de forçage donné) : remise de plus de 100 %, la
        caisse rendait de l'argent à chaque boîte."""
        self.nuit()
        creme = self.de(self.lot_creme).with_env(self.en_tant_que(self.manager))
        for prix in (0.0, -5.0):
            with self.assertRaises(UserError):
                creme.write({"prix_reduit": prix, "motif_forcage": "stock to clear"})
