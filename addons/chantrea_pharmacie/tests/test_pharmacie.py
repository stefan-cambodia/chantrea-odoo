"""Pharmacies : branche, entrepôt FEFO, quarantaine, contraintes."""
from psycopg2 import IntegrityError

from odoo.exceptions import AccessError, ValidationError
from odoo.tests import tagged
from odoo.tools import mute_logger

from .common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestPharmacie(PharmacieCase):

    def test_creation_branche_et_entrepot(self):
        pp = self.pp
        self.assertEqual(pp.code, "TPP", "code en majuscules")
        self.assertEqual(pp.company_id.parent_id, self.mere, "une branche de la société mère")
        self.assertEqual(pp.company_id.name, "Phnom Penh (test)")
        self.assertEqual(pp.company_id.city, "Phnom Penh", "adresse portée par la branche")
        self.assertEqual(pp.company_id.currency_id, self.mere.currency_id)
        self.assertEqual(pp.warehouse_id.company_id, pp.company_id)
        self.assertEqual(pp.warehouse_id.code, "TPP")
        self.assertNotEqual(pp.warehouse_id, self.sr.warehouse_id)

    def test_fefo_quarantaine_et_stock_en_temps_reel(self):
        pp = self.pp
        self.assertEqual(pp.warehouse_id.lot_stock_id.removal_strategy_id.method, "fefo")
        quarantaine = pp.quarantaine_location_id
        self.assertEqual(quarantaine.usage, "internal")
        self.assertEqual(quarantaine.warehouse_id, pp.warehouse_id)
        self.assertNotIn(quarantaine, pp.warehouse_id.lot_stock_id.child_internal_location_ids,
                         "les caisses ne vendent jamais depuis la quarantaine")
        self.assertEqual(pp.company_id.point_of_sale_update_stock_quantities, "real")

    def test_adresse_modifiee_sur_la_branche(self):
        self.pp.write({"street": "Street 51", "phone": "+855 23 000 000"})
        self.assertEqual(self.pp.company_id.street, "Street 51")
        self.assertEqual(self.pp.company_id.partner_id.phone, "+855 23 000 000")

    def test_managers_ont_acces_a_la_nouvelle_branche(self):
        nouvelle = self.Pharmacie.with_user(self.manager).with_context(
            allowed_company_ids=self.manager.company_ids.ids).create({"name": "Kampot (test)", "code": "TKP"})
        self.assertIn(nouvelle.company_id, self.manager.company_ids)
        self.assertIn(nouvelle.company_id, self.env.user.company_ids)

    def test_seul_un_manager_cree_une_pharmacie(self):
        with self.assertRaises(AccessError):
            self.Pharmacie.with_user(self.pharmacien_pp).create({"name": "Interdite", "code": "TXX"})

    def test_code_unique(self):
        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError), self.cr.savepoint():
            self.Pharmacie.create({"name": "Doublon", "code": "TPP"})

    def test_entrepot_de_la_branche(self):
        with self.assertRaises(ValidationError):
            self.pp.warehouse_id = self.sr.warehouse_id

    def test_pharmacien_responsable(self):
        employe = self.env["hr.employee"].create({"name": "Sokha (test)", "company_id": self.pp.company_id.id})
        with self.assertRaises(ValidationError):
            self.pp.pharmacien_responsable_id = employe
        employe.chantrea_pharmacien = True
        self.pp.pharmacien_responsable_id = employe
        self.assertIn(employe, self.pp.employee_ids)
