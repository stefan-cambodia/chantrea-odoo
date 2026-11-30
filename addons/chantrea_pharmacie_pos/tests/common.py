"""Pharmacie de Phnom Penh avec une caisse, deux pharmaciens, un caissier et des médicaments en lots."""
from datetime import timedelta

from odoo import fields

from odoo.addons.chantrea_pharmacie.tests.common import PharmacieCase


class CaissePharmacieCase(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.company.root_id.city = "Phnom Penh"  # ville du commerçant (KHQR)
        cls.caisse = cls.env["pos.config"].browse(cls.pp.action_nouvelle_caisse()["res_id"])
        Employe = cls.env["hr.employee"]
        cls.sokha = Employe.create({"name": "Sokha (pharmacien test)", "company_id": cls.pp.company_id.id,
                                    "chantrea_pharmacien": True, "pin": "1111", "user_id": cls.pharmacien_pp.id})
        cls.dara = Employe.create({"name": "Dara (caissier test)", "company_id": cls.pp.company_id.id,
                                   "pin": "2222", "user_id": cls.caissier_pp.id})
        cls.pp.pharmacien_responsable_id = cls.sokha
        Produit = cls.env["product.template"]
        cls.paracetamol = Produit.create({"name": "Paracetamol 500 mg (test)", "chantrea_medicament": True,
                                          "list_price": 0.05, "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                          "chantrea_visa_numero": "V-1"}).product_variant_id
        cls.amoxicilline = Produit.create({"name": "Amoxicillin 500 mg (test)", "chantrea_medicament": True,
                                           "chantrea_delivrance": "ordonnance", "list_price": 0.10,
                                           "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                           "chantrea_visa_numero": "V-2"}).product_variant_id
        cls.diazepam = Produit.create({"name": "Diazepam 5 mg (test)", "chantrea_medicament": True,
                                       "chantrea_delivrance": "stupefiant", "list_price": 0.07,
                                       "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                       "chantrea_visa_numero": "V-3"}).product_variant_id
        maintenant = fields.Datetime.now()
        cls.lots = {}
        for produit in (cls.paracetamol, cls.amoxicilline, cls.diazepam):
            for nom, jours, quantite in (("PERIME", -5, 50), ("PROCHE", 20, 30), ("LOIN", 400, 100)):
                cle = f"{produit.default_code or produit.id}-{nom}"
                lot = cls.env["stock.lot"].create({"name": cle, "product_id": produit.id,
                                                   "expiration_date": maintenant + timedelta(days=jours)})
                cls.env["stock.quant"]._update_available_quantity(
                    produit, cls.pp.warehouse_id.lot_stock_id, quantite, lot_id=lot)
                cls.lots[(produit, nom)] = lot

    def ouvrir_session(self):
        self.caisse.with_company(self.pp.company_id).open_ui()
        session = self.caisse.current_session_id
        session.set_opening_control(0, None)
        return session
