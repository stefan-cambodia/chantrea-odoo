"""Médicaments : lot et péremption imposés, délivrance, visa, conditionnements natifs."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import ValidationError
from odoo.tests import Form, tagged

from .common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestMedicament(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Produit = cls.env["product.template"]
        cls.aujourd_hui = fields.Date.context_today(cls.Produit)
        cls.j01 = cls.env.ref("chantrea_pharmacie.classe_atc_j01")
        cls.n02 = cls.env.ref("chantrea_pharmacie.classe_atc_n02")

    def medicament(self, **valeurs):
        return self.Produit.create({"name": "Paracetamol 500 mg (test)", "chantrea_medicament": True, **valeurs})

    def test_lot_peremption_et_fefo_imposes(self):
        produit = self.medicament()
        self.assertEqual(produit.type, "consu")
        self.assertTrue(produit.is_storable)
        self.assertEqual(produit.tracking, "lot")
        self.assertTrue(produit.use_expiration_date)
        self.assertEqual(produit.categ_id, self.env.ref("chantrea_pharmacie.categorie_medicaments"))
        self.assertEqual(produit.categ_id.removal_strategy_id.method, "fefo")
        with self.assertRaises(ValidationError):
            produit.tracking = "none"

    def test_produit_devenu_medicament(self):
        produit = self.Produit.create({"name": "Vitamin C (test)", "type": "consu"})
        produit.chantrea_medicament = True
        self.assertEqual(produit.tracking, "lot")
        self.assertTrue(produit.use_expiration_date)

    def test_formulaire(self):
        formulaire = Form(self.Produit.with_context(default_chantrea_medicament=True))
        formulaire.name = "Ibuprofen 400 mg (test)"
        produit = formulaire.save()
        self.assertTrue(produit.use_expiration_date)
        self.assertEqual(produit.chantrea_delivrance, "libre")

    def test_antibiotique_sur_ordonnance_par_defaut(self):
        sous_classe = self.env["chantrea.pharmacie.classe"].create(
            {"name": "Penicillins (test)", "code": "J01C", "parent_id": self.j01.id})
        produit = self.medicament(name="Amoxicillin 500 mg (test)", chantrea_classe_id=sous_classe.id)
        self.assertTrue(produit.chantrea_antibiotique)
        self.assertEqual(produit.chantrea_delivrance, "ordonnance")
        antalgique = self.medicament(chantrea_classe_id=self.n02.id)
        self.assertFalse(antalgique.chantrea_antibiotique)
        self.assertEqual(antalgique.chantrea_delivrance, "libre")
        # Choix explicite conservé (hypothèse réglementaire modifiable).
        libre = self.medicament(chantrea_classe_id=self.j01.id, chantrea_delivrance="conseil")
        self.assertEqual(libre.chantrea_delivrance, "conseil")
        stupefiant = self.medicament(chantrea_delivrance="stupefiant")
        self.assertEqual(stupefiant.chantrea_delivrance, "stupefiant")

    def test_etat_du_visa(self):
        absent = self.medicament()
        expire = self.medicament(chantrea_visa_numero="KH-1", chantrea_visa_expiration=self.aujourd_hui - timedelta(days=1))
        valide = self.medicament(chantrea_visa_numero="KH-2", chantrea_visa_expiration=self.aujourd_hui + timedelta(days=1))
        sans_date = self.medicament(chantrea_visa_numero="KH-3")
        self.assertEqual(absent.chantrea_etat_visa, "absent")
        self.assertEqual(expire.chantrea_etat_visa, "expire")
        self.assertEqual(valide.chantrea_etat_visa, "valide")
        self.assertEqual(sans_date.chantrea_etat_visa, "valide")
        tous = absent | expire | valide | sans_date
        self.assertEqual(self.Produit.search([("id", "in", tous.ids), ("chantrea_etat_visa", "in", ["expire", "absent"])]),
                         absent | expire)
        self.assertEqual(self.Produit.search([("id", "in", tous.ids), ("chantrea_etat_visa", "=", "valide")]),
                         valide | sans_date)
        self.assertFalse(self.Produit.create({"name": "Not a medicine"}).chantrea_etat_visa)

    def test_boite_conditionnement_natif(self):
        """Stock au comprimé ; boîte de 30 = conditionnement avec son code-barres (natif Odoo 19)."""
        unite = self.env.ref("uom.product_uom_unit")
        boite = self.env["uom.uom"].create({"name": "Box of 30 (test)", "relative_factor": 30,
                                            "relative_uom_id": unite.id})
        produit = self.medicament(uom_id=unite.id, uom_ids=[(6, 0, boite.ids)])
        self.env["product.uom"].create({"product_id": produit.product_variant_id.id, "uom_id": boite.id,
                                        "barcode": "8850000000300"})
        self.assertEqual(boite._compute_quantity(2, unite), 60)
        self.assertEqual(unite._compute_price(0.10, boite), 3.0, "prix de la boîte = 30 comprimés")
