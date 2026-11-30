"""Cloisonnement entre pharmacies et droits des trois profils."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import tagged

from .common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestCloisonnement(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.caisse_pp = cls.env["pos.config"].browse(cls.pp.action_nouvelle_caisse()["res_id"])
        cls.caisse_sr = cls.env["pos.config"].browse(cls.sr.action_nouvelle_caisse()["res_id"])
        cls.caisse_sr.with_company(cls.sr.company_id).open_ui()
        cls.produit = cls.env["product.template"].create(
            {"name": "Paracetamol 500 mg (test)", "chantrea_medicament": True}).product_variant_id
        Lot = cls.env["stock.lot"]
        demain = fields.Datetime.now() + timedelta(days=400)
        for pharmacie, nom in ((cls.pp, "LOT-PP"), (cls.sr, "LOT-SR")):
            lot = Lot.create({"name": nom, "product_id": cls.produit.id, "expiration_date": demain})
            cls.env["stock.quant"]._update_available_quantity(
                cls.produit, pharmacie.warehouse_id.lot_stock_id, 100, lot_id=lot)
        cls.type_licence = cls.env.ref("chantrea_pharmacie.type_licence_pharmacie")
        for pharmacie in (cls.pp, cls.sr):
            cls.env["chantrea.pharmacie.licence"].create({
                "pharmacie_id": pharmacie.id, "type_id": cls.type_licence.id, "numero": f"MoH-{pharmacie.code}",
                "date_expiration": fields.Date.today() + timedelta(days=300)})

    def visibles(self, env, modele, domaine=None):
        return env[modele].search(domaine or [])

    def test_pharmacien_ne_voit_que_sa_pharmacie(self):
        env = self.en_tant_que(self.pharmacien_pp)
        self.assertEqual(self.visibles(env, "chantrea.pharmacie"), self.pp)
        self.assertEqual(self.visibles(env, "chantrea.pharmacie.licence").pharmacie_id, self.pp)
        self.assertEqual(self.visibles(env, "pos.config"), self.caisse_pp)
        self.assertFalse(self.visibles(env, "pos.session", [("config_id", "=", self.caisse_sr.id)]))
        self.assertEqual(self.visibles(env, "stock.warehouse"), self.pp.warehouse_id)
        quants = self.visibles(env, "stock.quant", [("product_id", "=", self.produit.id)])
        self.assertEqual(quants.lot_id.mapped("name"), ["LOT-PP"])
        with self.assertRaises(AccessError):
            self.sr.with_env(env).read(["name"])

    def test_caissier_ne_voit_que_sa_pharmacie(self):
        env = self.en_tant_que(self.caissier_pp)
        self.assertEqual(self.visibles(env, "chantrea.pharmacie"), self.pp)
        self.assertEqual(self.visibles(env, "pos.config"), self.caisse_pp)

    def test_manager_voit_toutes_ses_pharmacies(self):
        env = self.en_tant_que(self.manager)
        self.assertEqual(self.visibles(env, "chantrea.pharmacie", [("id", "in", (self.pp | self.sr).ids)]),
                         self.pp | self.sr)
        self.assertEqual(self.visibles(env, "pos.config", [("chantrea_pharmacie_id", "!=", False)]),
                         self.caisse_pp | self.caisse_sr)
        quants = self.visibles(env, "stock.quant", [("product_id", "=", self.produit.id)])
        self.assertEqual(sorted(quants.lot_id.mapped("name")), ["LOT-PP", "LOT-SR"])

    def test_pharmacie_visible_meme_si_branche_non_cochee(self):
        """D24 : les pharmacies auxquelles on est affecté restent visibles, quelle que soit la
        sélection du sélecteur de sociétés."""
        env = self.env(user=self.manager, context=dict(self.env.context, allowed_company_ids=self.mere.ids))
        self.assertEqual(self.visibles(env, "chantrea.pharmacie", [("id", "in", (self.pp | self.sr).ids)]),
                         self.pp | self.sr)

    def test_droits_des_profils(self):
        env_caissier = self.en_tant_que(self.caissier_pp)
        with self.assertRaises(AccessError):
            self.pp.with_env(env_caissier).write({"nom_km": "ឱសថស្ថាន"})
        with self.assertRaises(AccessError):
            env_caissier["chantrea.pharmacie.licence"].search([])
        env_pharmacien = self.en_tant_que(self.pharmacien_pp)
        with self.assertRaises(AccessError):
            env_pharmacien["chantrea.pharmacie.licence"].create({
                "pharmacie_id": self.pp.id, "type_id": self.type_licence.id, "numero": "X",
                "date_expiration": fields.Date.today()})
        with self.assertRaises(AccessError):
            env_pharmacien["chantrea.pharmacie.forme"].create({"name": "Patch"})
        # Le manager gère pharmacies, licences et listes.
        env_manager = self.en_tant_que(self.manager)
        self.pp.with_env(env_manager).write({"nom_km": "ឱសថស្ថានភ្នំពេញ"})
        env_manager["chantrea.pharmacie.forme"].create({"name": "Patch (test)"})

    def test_medicaments_partages(self):
        """D12 : les médicaments sont communs à toutes les pharmacies du client."""
        for utilisateur in (self.pharmacien_pp, self.caissier_pp):
            env = self.en_tant_que(utilisateur)
            self.assertTrue(env["product.product"].search([("id", "=", self.produit.id)]))

    def test_employes_lisibles_sans_droits_rh(self):
        """Un caissier (sans droits RH) lit les employés de sa pharmacie, case « Pharmacist » comprise."""
        sokha = self.env["hr.employee"].create({"name": "Sokha (test)", "company_id": self.pp.company_id.id,
                                                "chantrea_pharmacien": True})
        env = self.en_tant_que(self.caissier_pp)
        lu = env["hr.employee"].browse(sokha.id).read(["name", "chantrea_pharmacien"])[0]
        self.assertTrue(lu["chantrea_pharmacien"])
