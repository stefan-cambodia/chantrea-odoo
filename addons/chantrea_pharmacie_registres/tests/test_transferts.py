"""Transferts entre pharmacies : réapprovisionnement natif (livraison FEFO, transit, réception)."""
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestTransferts(CaissePharmacieCase):

    def demander(self, produit, quantite):
        transfert = self.env["chantrea.transfert.pharmacie"].create({
            "destination_id": self.sr.id, "source_id": self.pp.id,
            "ligne_ids": [(0, 0, {"product_id": produit.id, "quantite": quantite})]})
        self.assertEqual(transfert.ligne_ids.disponible_source, 130, "30 + 100 vendables, sans le lot périmé")
        action = transfert.action_demander()
        return self.env["stock.picking"].browse(action["domain"][0][2])

    def test_approvisionnement_entre_branches(self):
        self.sr.approvisionnee_par_ids = self.pp
        self.assertIn(self.pp.warehouse_id, self.sr.warehouse_id.resupply_wh_ids)
        self.assertTrue(self.sr.warehouse_id.resupply_route_ids)

    def test_transfert_fefo_jusqu_a_la_reception(self):
        transferts = self.demander(self.amoxicilline, 40)
        livraison = transferts.filtered(lambda p: p.company_id == self.pp.company_id)
        reception = transferts.filtered(lambda p: p.company_id == self.sr.company_id)
        self.assertEqual(len(livraison), 1)
        self.assertEqual(len(reception), 1)
        livraison.action_assign()
        lots = {ml.lot_id: ml.quantity for ml in livraison.move_line_ids}
        self.assertEqual(lots, {self.lots[(self.amoxicilline, "PROCHE")]: 30, self.lots[(self.amoxicilline, "LOIN")]: 10},
                         "le premier à périmer d'abord, jamais le lot périmé")
        livraison.move_ids.picked = True
        livraison.button_validate()
        self.assertEqual(livraison.state, "done")
        reception.action_assign()
        reception.move_ids.picked = True
        reception.button_validate()
        self.assertEqual(reception.state, "done")
        stock_sr = self.env["stock.quant"].search([("product_id", "=", self.amoxicilline.id),
                                                   ("location_id", "=", self.sr.warehouse_id.lot_stock_id.id)])
        self.assertEqual(sum(stock_sr.mapped("quantity")), 40)
        self.assertEqual(stock_sr.lot_id, self.lots[(self.amoxicilline, "PROCHE")] | self.lots[(self.amoxicilline, "LOIN")])

    def test_stupefiant_transfere_dans_les_deux_registres(self):
        transferts = self.demander(self.diazepam, 5)
        for picking in transferts.sorted(lambda p: p.company_id != self.pp.company_id):
            picking.action_assign()
            picking.move_ids.picked = True
            picking.button_validate()
        registre = self.env["chantrea.registre.stupefiant"].search([("product_id", "=", self.diazepam.id)])
        self.assertEqual(sum(registre.filtered(lambda r: r.pharmacie_id == self.pp).mapped("sortie")), 5)
        self.assertEqual(sum(registre.filtered(lambda r: r.pharmacie_id == self.sr).mapped("entree")), 5)
