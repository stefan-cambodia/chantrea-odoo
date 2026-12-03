"""Lot 8 : réception fournisseur contrôlée (D46)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie.tests.common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestReception(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.medicament = cls.env["product.template"].create({
            "name": "Cetirizine 10 mg (test)", "chantrea_medicament": True}).product_variant_id
        cls.savon = cls.env["product.product"].create({"name": "Soap (test)", "is_storable": True})
        cls.fournisseur = cls.env["res.partner"].create({"name": "Wholesaler (test)"})
        cls.mere.chantrea_reception_duree_min = 180  # recopié sur les branches

    def reception(self, lignes, utilisateur=None):
        """Réception confirmée dans Phnom Penh : lignes (produit, lot, quantité, péremption en jours ou None)."""
        env = self.en_tant_que(utilisateur) if utilisateur else self.env
        entrepot = self.pp.warehouse_id
        fournisseurs = self.env.ref("stock.stock_location_suppliers")
        transfert = env["stock.picking"].with_company(self.pp.company_id).create({
            "picking_type_id": entrepot.in_type_id.id, "partner_id": self.fournisseur.id,
            "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id,
            "move_ids": [(0, 0, {"product_id": produit.id, "product_uom_qty": quantite, "product_uom": produit.uom_id.id,
                                 "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id})
                         for produit, _lot, quantite, _jours in lignes],
        })
        transfert.action_confirm()
        transfert.move_ids.move_line_ids.unlink()
        for mouvement, (produit, lot, quantite, jours) in zip(transfert.move_ids, lignes):
            valeurs = {"move_id": mouvement.id, "picking_id": transfert.id, "product_id": produit.id,
                       "product_uom_id": produit.uom_id.id, "quantity": quantite, "lot_name": lot,
                       "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id}
            if jours is not None:
                valeurs["expiration_date"] = fields.Datetime.now() + timedelta(days=jours)
            env["stock.move.line"].create(valeurs)
            mouvement.picked = True
        return transfert

    def test_date_de_la_boite_obligatoire(self):
        # Sans date saisie, Odoo mettrait la date de réception : le lot naîtrait périmé.
        transfert = self.reception([(self.medicament, "CET-001", 100, None)])
        self.assertIn("CET-001", transfert.chantrea_alerte_reception)
        with self.assertRaisesRegex(UserError, "expiry date printed on the box"):
            transfert.button_validate()
        transfert = self.reception([(self.medicament, "CET-002", 100, -10)])
        with self.assertRaisesRegex(UserError, "CET-002"):
            transfert.button_validate()
        # Un produit qui n'est pas un médicament n'est pas concerné.
        self.reception([(self.savon, "SAV-1", 5, None)]).button_validate()

    def test_lot_long_accepte_sans_accord(self):
        transfert = self.reception([(self.medicament, "CET-LONG", 100, 400)])
        self.assertFalse(transfert.chantrea_alerte_reception)
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")
        lot = self.env["stock.lot"].search([("name", "=", "CET-LONG")])
        self.assertEqual(lot.expiration_date.date(), fields.Date.today() + timedelta(days=400))

    def test_peremption_courte_acceptee_par_un_pharmacien(self):
        transfert = self.reception([(self.medicament, "CET-COURT", 100, 60)])
        self.assertIn("a pharmacist must accept", transfert.chantrea_alerte_reception)
        with self.assertRaisesRegex(UserError, "Accept short-dated lots"):
            transfert.button_validate()
        with self.assertRaises(AccessError):
            transfert.with_user(self.caissier_pp).action_chantrea_accepter_courtes()
        transfert.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_accepter_courtes()
        self.assertEqual(transfert.chantrea_courtes_acceptees_par, self.pharmacien_pp)
        self.assertIn("CET-COURT", transfert.message_ids[0].body)
        self.assertFalse(transfert.chantrea_alerte_reception)
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")

    def test_accord_perdu_si_la_date_change(self):
        transfert = self.reception([(self.medicament, "CET-COURT2", 100, 60)])
        transfert.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_accepter_courtes()
        transfert.move_line_ids.expiration_date = fields.Datetime.now() + timedelta(days=30)
        with self.assertRaisesRegex(UserError, "CET-COURT2"):
            transfert.button_validate()

    def test_sans_controle_de_duree(self):
        self.mere.chantrea_reception_duree_min = 0
        transfert = self.reception([(self.medicament, "CET-SANS", 100, 20)])
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")
