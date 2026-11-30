"""Registre des stupéfiants : entrées, sorties (ventes avec n° d'ordonnance), solde, PDF."""
from datetime import timedelta

from odoo import fields
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestRegistreStupefiants(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.morphine = cls.env["product.template"].create({
            "name": "Morphine 10 mg (test)", "chantrea_medicament": True, "chantrea_delivrance": "stupefiant",
            "list_price": 1.0, "available_in_pos": True, "taxes_id": [(5, 0, 0)],
            "chantrea_visa_numero": "V-M"}).product_variant_id
        cls.lot_morphine = cls.env["stock.lot"].create({
            "name": "MOR-1", "product_id": cls.morphine.id,
            "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        cls.env["stock.quant"].with_company(cls.pp.company_id).with_context(inventory_mode=True).create({
            "product_id": cls.morphine.id, "location_id": cls.pp.warehouse_id.lot_stock_id.id,
            "lot_id": cls.lot_morphine.id, "inventory_quantity": 100}).action_apply_inventory()
        cls.Registre = cls.env["chantrea.registre.stupefiant"]

    def lignes(self):
        return self.Registre.search([("product_id", "=", self.morphine.id)], order="date, id")

    def test_entree_puis_vente_sur_ordonnance(self):
        self.assertEqual(self.lignes().mapped("entree"), [100])
        delivrance = self.delivrance(numero_ordonnance="RX-500")
        commande = self.commande([self.ligne(self.morphine, self.lot_morphine, quantite=3,
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        lignes = self.lignes()
        self.assertEqual(len(lignes), 2)
        sortie = lignes[-1]
        self.assertEqual((sortie.sortie, sortie.solde), (3, 97))
        self.assertEqual(sortie.pharmacie_id, self.pp)
        self.assertEqual(sortie.lot_id, self.lot_morphine)
        self.assertEqual(sortie.commande_id, commande)
        self.assertEqual(sortie.ordonnances, "RX-500")

    def test_quarantaine_sans_effet_sur_le_solde(self):
        transfert = self.env["stock.picking"].with_company(self.pp.company_id).create({
            "picking_type_id": self.pp.warehouse_id.int_type_id.id,
            "location_id": self.pp.warehouse_id.lot_stock_id.id,
            "location_dest_id": self.pp.quarantaine_location_id.id,
            "move_ids": [(0, 0, {"product_id": self.morphine.id, "product_uom_qty": 10,
                                 "location_id": self.pp.warehouse_id.lot_stock_id.id,
                                 "location_dest_id": self.pp.quarantaine_location_id.id})],
        })
        transfert.action_confirm()
        transfert.move_ids.move_line_ids.write({"lot_id": self.lot_morphine.id, "quantity": 10})
        transfert.move_ids.picked = True
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")
        self.assertEqual(len(self.lignes()), 1, "mouvement interne à la pharmacie : pas dans le registre")

    def test_registre_cloisonne(self):
        """Un pharmacien de Phnom Penh ne voit pas le registre de Siem Reap."""
        lot_sr = self.env["stock.lot"].create({"name": "MOR-SR", "product_id": self.morphine.id})
        self.env["stock.quant"].with_company(self.sr.company_id).with_context(inventory_mode=True).create({
            "product_id": self.morphine.id, "location_id": self.sr.warehouse_id.lot_stock_id.id,
            "lot_id": lot_sr.id, "inventory_quantity": 20}).action_apply_inventory()
        self.assertEqual(set(self.lignes().mapped("pharmacie_id")), {self.pp, self.sr})
        env_pp = self.en_tant_que(self.pharmacien_pp)
        vues = env_pp["chantrea.registre.stupefiant"].search([("product_id", "=", self.morphine.id)])
        self.assertEqual(set(vues.mapped("pharmacie_id")), {self.pp})

    def test_pdf_par_periode(self):
        delivrance = self.delivrance(numero_ordonnance="RX-501")
        self.commande([self.ligne(self.morphine, self.lot_morphine, quantite=5, delivrance_uuid=delivrance["uuid"])],
                      [delivrance])
        aujourd_hui = fields.Date.context_today(self.Registre)
        impression = self.env["chantrea.registre.stupefiant.impression"].create({
            "pharmacie_id": self.pp.id, "date_debut": aujourd_hui, "date_fin": aujourd_hui})
        groupe = [g for g in impression._donnees_registre() if g["produit"] == self.morphine][0]
        self.assertEqual((groupe["ouverture"], groupe["entrees"], groupe["sorties"], groupe["cloture"]),
                         (0, 100, 5, 95))
        # Période suivante : le solde d'ouverture reprend la clôture.
        impression.write({"date_debut": aujourd_hui + timedelta(days=1), "date_fin": aujourd_hui + timedelta(days=2)})
        groupe = [g for g in impression._donnees_registre() if g["produit"] == self.morphine][0]
        self.assertEqual((groupe["ouverture"], groupe["cloture"]), (95, 95))
        html = self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.registre_stupefiants", impression.ids)[0].decode()
        self.assertIn("បញ្ជីសារធាតុញៀន", html)
        self.assertIn("Morphine 10 mg (test)", html)
