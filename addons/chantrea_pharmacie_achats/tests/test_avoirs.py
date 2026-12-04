"""Lot 15 : avoirs fournisseur attendus après un retour (D79)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import AchatsCase


@tagged("post_install", "-at_install", "chantrea")
class TestAvoirs(AchatsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Avoir = cls.env["chantrea.avoir.fournisseur"]

    def acheter(self, facturer=True):
        """300 comprimés à 0,50 $ reçus à Phnom Penh (lot AML-RET), facturés si demandé."""
        commande = self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 300, 0.5, None)],
                                                utilisateur=self.pharmacien_pp))
        commande = commande.with_env(self.env)
        self.recevoir(commande, [("AML-RET", 300, 400)])
        if facturer:
            facture = self.env["account.move"].browse(commande.action_create_invoice()["res_id"])
            facture.invoice_date = fields.Date.today()
            facture.action_post()
        return commande

    def retourner(self, quantite, partenaire=None):
        lot = self.env["stock.lot"].search([("name", "=", "AML-RET")])
        quant = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("quantity", ">", 0),
                                                ("location_id.usage", "=", "internal")])
        env = self.en_tant_que(self.pharmacien_pp)
        retour = env["chantrea.retour.fournisseur"].browse(quant.with_env(env).action_chantrea_retour_fournisseur()["res_id"])
        if partenaire:
            retour.partner_id = partenaire
        retour.write({"motif": "damaged"})
        retour.ligne_ids.quantite = quantite
        transfert = env["stock.picking"].browse(retour.action_preparer()["res_id"])
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")
        return transfert, self.Avoir.search([("picking_id", "=", transfert.id)])

    def test_retour_apres_la_facture(self):
        commande = self.acheter()
        transfert, avoir = self.retourner(100)
        ligne_commande = commande.order_line
        # Le retour est lié à la commande : la quantité reçue diminue, 100 sont à créditer.
        self.assertEqual(transfert.move_ids.purchase_line_id, ligne_commande)
        self.assertEqual((ligne_commande.qty_received, ligne_commande.qty_invoiced), (200, 300))
        self.assertEqual((avoir.state, avoir.motif, avoir.pharmacie_id), ("attendu", "damaged", self.pp))
        self.assertAlmostEqual(avoir.montant_attendu, 50.0)
        self.assertEqual(avoir.ligne_ids.quantite_deduite, 0)
        self.assertEqual(avoir.user_id, self.pharmacien_pp)  # acheteur de la commande
        # Avoir créé depuis la fiche par le pharmacien, comptabilisé : réglé.
        action = avoir.with_env(self.en_tant_que(self.pharmacien_pp)).action_creer_avoir()
        note = self.env["account.move"].browse(action["res_id"])
        self.assertEqual((note.move_type, note.partner_id), ("in_refund", self.grossiste_a))
        self.assertEqual(note.invoice_line_ids.purchase_line_id, ligne_commande)
        self.assertEqual(note.invoice_line_ids.quantity, 100)
        self.assertEqual(avoir.state, "attendu")  # brouillon : pas encore reçu
        note.invoice_date = fields.Date.today()
        note.action_post()
        self.assertEqual(avoir.facture_ids, note)
        self.assertAlmostEqual(avoir.montant_recu, 50.0)
        self.assertEqual(avoir.state, "recu")
        self.assertEqual(ligne_commande.qty_invoiced, 200)

    def test_retour_avant_la_facture(self):
        commande = self.acheter(facturer=False)
        _transfert, avoir = self.retourner(100)
        # Pas encore facturé : la facture du fournisseur sera de 200, aucun avoir n'est attendu.
        self.assertEqual(avoir.ligne_ids.quantite_deduite, 100)
        self.assertEqual((avoir.montant_attendu, avoir.state), (0, "recu"))
        self.assertEqual(commande.order_line.qty_to_invoice, 200)

    def test_avoir_rattache_depuis_la_commande(self):
        commande = self.acheter()
        _transfert, avoir = self.retourner(60)
        # Avoir fait depuis la commande native (« Create Bill » propose l'avoir des 60 rendus).
        note = self.env["account.move"].browse(commande.action_create_invoice()["res_id"])
        self.assertEqual(note.move_type, "in_refund")
        note.invoice_date = fields.Date.today()
        note.action_post()
        self.assertEqual(avoir.facture_ids, note)
        self.assertEqual(avoir.state, "recu")

    def test_lot_sans_commande_au_cout(self):
        self.medicament.with_company(self.pp.company_id).standard_price = 0.3
        lot = self.env["stock.lot"].create({"name": "AML-RET", "product_id": self.medicament.id,
                                            "expiration_date": fields.Datetime.now() + timedelta(days=50)})
        self.env["stock.quant"]._update_available_quantity(self.medicament, self.pp.warehouse_id.lot_stock_id, 10,
                                                           lot_id=lot)
        transfert, avoir = self.retourner(10, partenaire=self.grossiste_b)
        self.assertFalse(transfert.move_ids.purchase_line_id)
        self.assertTrue(avoir.ligne_ids.au_cout)
        self.assertAlmostEqual(avoir.montant_attendu, 3.0)
        self.assertEqual(avoir.user_id, self.pp._destinataire_des_rappels())

    def test_relance_et_abandon(self):
        self.acheter()
        _transfert, avoir = self.retourner(100)
        self.mere.chantrea_avoir_relance_jours = 30
        self.Avoir._cron_relances()
        self.assertFalse(avoir.activity_ids)
        avoir.date = fields.Date.today() - timedelta(days=31)
        self.assertIn(avoir, self.Avoir.search([("en_retard", "=", True)]))
        self.Avoir._cron_relances()
        self.Avoir._cron_relances()
        self.assertEqual(len(avoir.activity_ids), 1)
        self.assertEqual(avoir.activity_ids.user_id, self.pharmacien_pp)
        # Abandon : manager seulement, avec un motif.
        with self.assertRaises(AccessError):
            avoir.with_env(self.en_tant_que(self.pharmacien_pp)).action_abandonner()
        avoir_manager = avoir.with_env(self.en_tant_que(self.manager))
        with self.assertRaisesRegex(UserError, "reason"):
            avoir_manager.action_abandonner()
        avoir_manager.motif_abandon = "Supplier closed."
        avoir_manager.action_abandonner()
        self.assertEqual(avoir.state, "abandonne")
        self.assertFalse(avoir.activity_ids)
        self.assertNotIn(avoir, self.Avoir.search([("en_retard", "=", True)]))
