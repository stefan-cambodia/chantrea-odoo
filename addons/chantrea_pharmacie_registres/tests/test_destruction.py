"""Lot 8 : procès-verbal de destruction (D49)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .test_reception import ReceptionCase


@tagged("post_install", "-at_install", "chantrea")
class TestDestruction(ReceptionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.morphine = cls.env["product.template"].create({
            "name": "Morphine 10 mg (test)", "chantrea_medicament": True,
            "chantrea_delivrance": "stupefiant"}).product_variant_id
        cls.medicament.with_company(cls.pp.company_id).standard_price = 0.25
        cls.env_pharmacien = cls.en_tant_que(cls.pharmacien_pp)

    def en_quarantaine(self, produit, nom_lot, quantite):
        """Lot reçu, puis périmé et mis en quarantaine par le pharmacien."""
        self.reception([(produit, nom_lot, quantite, 400)]).button_validate()
        lot = self.env["stock.lot"].search([("name", "=", nom_lot)])
        lot.expiration_date = fields.Datetime.now() - timedelta(days=1)
        self.env["stock.quant"].search([("lot_id", "=", lot.id), ("quantity", ">", 0)]).with_env(
            self.env_pharmacien).action_chantrea_quarantaine()
        return lot

    def test_destruction_depuis_la_quarantaine(self):
        lot = self.en_quarantaine(self.medicament, "CET-DEST", 80)
        destruction = self.env_pharmacien["chantrea.destruction"].create({"pharmacie_id": self.pp.id})
        destruction.action_remplir_quarantaine()
        self.assertEqual((destruction.ligne_ids.lot_id, destruction.ligne_ids.quantite), (lot, 80))
        self.assertAlmostEqual(destruction.valeur, 20, msg="80 × 0,25 au coût de la branche")
        destruction.action_remplir_quarantaine()
        self.assertEqual(len(destruction.ligne_ids), 1, "déjà sur le procès-verbal : pas en double")
        with self.assertRaisesRegex(UserError, "witness"):
            destruction.action_valider()
        destruction.temoin = "Dara (cashier)"
        with self.assertRaises(AccessError):
            destruction.with_user(self.caissier_pp).action_valider()
        destruction.action_valider()
        self.assertEqual(destruction.state, "done")
        self.assertRegex(destruction.name, r"^DEST/TPP/\d{4}/\d{4}$")
        self.assertEqual(destruction.pharmacien_id, self.pharmacien_pp)
        self.assertEqual(destruction.scrap_ids.state, "done")
        self.assertEqual(destruction.scrap_ids.origin, destruction.name)
        reste = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id.usage", "=", "internal")])
        self.assertFalse(sum(reste.mapped("quantity")))
        with self.assertRaises(UserError):
            destruction.unlink()
        pdf, _type = self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.action_rapport_destruction", destruction.ids)
        self.assertIn(b"CET-DEST", pdf)
        self.assertIn(destruction.name.encode(), pdf)

    def test_stupefiants_devant_les_autorites(self):
        lot = self.en_quarantaine(self.morphine, "MOR-DEST", 12)
        destruction = self.env_pharmacien["chantrea.destruction"].create({
            "pharmacie_id": self.pp.id, "temoin": "Witness",
            "ligne_ids": [(0, 0, {"product_id": self.morphine.id, "lot_id": lot.id, "quantite": 12,
                                  "location_id": self.pp.quarantaine_location_id.id})]})
        self.assertTrue(destruction.contient_stupefiant)
        with self.assertRaisesRegex(UserError, "health authority"):
            destruction.action_valider()
        destruction.autorite = "Provincial health department"
        destruction.action_valider()
        registre = self.env["chantrea.registre.stupefiant"].search([("lot_id", "=", lot.id)], order="date, id")
        self.assertEqual(registre[-1].sortie, 12)
        self.assertEqual(registre[-1].solde, 0)
        self.assertEqual(registre[-1].reference, destruction.name)

    def test_quantite_disponible_et_pharmacie(self):
        lot = self.en_quarantaine(self.medicament, "CET-DEST2", 10)
        destruction = self.env_pharmacien["chantrea.destruction"].create({
            "pharmacie_id": self.pp.id, "temoin": "Witness",
            "ligne_ids": [(0, 0, {"product_id": self.medicament.id, "lot_id": lot.id, "quantite": 11,
                                  "location_id": self.pp.quarantaine_location_id.id})]})
        with self.assertRaisesRegex(UserError, "only 10"):
            destruction.action_valider()
        # Le pharmacien de Phnom Penh ne voit pas une destruction de Siem Reap.
        autre = self.env["chantrea.destruction"].create({"pharmacie_id": self.sr.id})
        self.assertFalse(self.env_pharmacien["chantrea.destruction"].search([("id", "=", autre.id)]))
