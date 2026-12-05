"""Sécurité des achats : failles trouvées au second audit (lot 16, docs/pharmacy/AUDIT_SECURITE.md)."""
from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import AchatsCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditAchats(AchatsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env_pharmacien = cls.en_tant_que(cls.pharmacien_pp)

    def test_pharmacien_ne_confirme_pas_par_ecriture(self):
        """S15 : D75 ne se contourne pas en écrivant l'état, ni en créant la commande confirmée."""
        commande = self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)], utilisateur=self.pharmacien_pp)
        with self.assertRaises(AccessError):
            commande.write({"state": "purchase"})
        with self.assertRaises(AccessError):
            self.env_pharmacien["purchase.order"].with_company(self.pp.company_id).create({
                "partner_id": self.grossiste_a.id, "company_id": self.pp.company_id.id, "state": "purchase",
                "picking_type_id": self.pp.warehouse_id.in_type_id.id})
        self.assertEqual(commande.state, "draft")

    def test_commande_confirmee_figee_pour_le_pharmacien(self):
        """S15 : une commande confirmée par le manager ne grossit pas et ne change pas de prix sous la main du
        pharmacien ; le manager peut la corriger."""
        commande = self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)],
                                                utilisateur=self.pharmacien_pp))
        self.assertEqual(commande.state, "purchase")
        ligne = self.env_pharmacien["purchase.order.line"].browse(commande.order_line.id)
        for champs in ({"product_qty": 1000}, {"price_unit": 9.0}):
            with self.assertRaises(AccessError):
                ligne.write(champs)
        with self.assertRaises(AccessError):
            self.env_pharmacien["purchase.order.line"].create({
                "order_id": commande.id, "product_id": self.medicament.id, "product_qty": 500, "price_unit": 0.5})
        self.en_tant_que(self.manager)["purchase.order.line"].browse(ligne.id).write({"product_qty": 120})
        self.assertEqual(ligne.product_qty, 120)

    def test_champs_d_acceptation_et_d_achat_groupe(self):
        """S16, S18 : acceptation des prix et rattachement à un achat groupé ne s'écrivent pas à la main."""
        commande = self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)], utilisateur=self.pharmacien_pp)
        groupe = self.en_tant_que(self.manager)["chantrea.achat.groupe"].create({
            "partner_id": self.grossiste_a.id, "livraison": "par_pharmacie", "pharmacie_ids": [(6, 0, self.pp.ids)]})
        for champs in ({"chantrea_prix_acceptes_par": self.manager.id}, {"chantrea_achat_groupe_id": groupe.id}):
            with self.assertRaises(AccessError):
                commande.write(champs)

    def test_marge_faible_jamais_confirmee_sans_accord(self):
        """S18 : button_approve appelé directement, ou le contexte d'autrefois, ne passent pas l'accord du manager."""
        commande = self.commande(self.grossiste_a, [(self.medicament, 100, 1.5, None)], utilisateur=self.pharmacien_pp)
        self.assertTrue(commande.chantrea_alerte_marge)
        manager = commande.with_env(self.en_tant_que(self.manager))
        with self.assertRaisesRegex(UserError, "accept the purchase prices"):
            manager.button_approve()
        action = manager.with_context(chantrea_prix_acceptes=True).button_confirm()
        self.assertEqual(action["res_model"], "chantrea.confirmation.prix")
        self.assertEqual(commande.state, "draft")
        # Prix acceptés, puis commande remise en brouillon : l'accord tombe.
        self.confirmer(commande)
        self.assertEqual(commande.chantrea_prix_acceptes_par, self.manager)
        manager.button_cancel()
        manager.button_draft()
        self.assertFalse(commande.chantrea_prix_acceptes_par)

    def test_prix_d_achat_du_mouvement(self):
        """S19 : le prix de valorisation d'un achat groupé ne s'écrit pas à la main sur un mouvement."""
        commande = self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 10, 0.5, None)]))
        mouvement = self.env_pharmacien["stock.move"].browse(commande.picking_ids.move_ids.id)
        with self.assertRaises(AccessError):
            mouvement.write({"chantrea_prix_achat": 0.01})

    def test_achat_groupe_dans_ses_pharmacies(self):
        """S20 : un manager limité à certaines pharmacies ne fait pas d'achat groupé (en sudo) pour les autres."""
        self.manager.company_ids = self.mere | self.pp.company_id
        manager = self.en_tant_que(self.manager)
        with self.assertRaises(AccessError):
            manager["chantrea.achat.groupe"].create({
                "partner_id": self.grossiste_a.id, "livraison": "repartie",
                "pharmacie_ids": [(6, 0, (self.pp | self.sr).ids)], "pharmacie_reception_id": self.sr.id})
        achat = manager["chantrea.achat.groupe"].create({
            "partner_id": self.grossiste_a.id, "livraison": "par_pharmacie", "pharmacie_ids": [(6, 0, self.pp.ids)]})
        with self.assertRaises(AccessError):
            achat.ligne_ids = [(0, 0, {"product_id": self.medicament.id, "pharmacie_id": self.sr.id, "quantite": 30})]

    def test_avoir_attendu_reste_aux_actions(self):
        """S17 : le pharmacien n'abandonne, ne solde ni ne déplace un avoir attendu ; un avoir rattaché est un
        avoir de ce fournisseur."""
        commande = self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 300, 0.5, None)],
                                                utilisateur=self.pharmacien_pp)).with_env(self.env)
        self.recevoir(commande, [("AUD-AV", 300, 400)])
        facture = self.env["account.move"].browse(commande.action_create_invoice()["res_id"])
        facture.invoice_date = fields.Date.today()
        facture.action_post()
        quant = self.env["stock.quant"].search([("lot_id.name", "=", "AUD-AV"), ("quantity", ">", 0),
                                                ("location_id.usage", "=", "internal")])
        retour = self.env_pharmacien["chantrea.retour.fournisseur"].browse(
            quant.with_env(self.env_pharmacien).action_chantrea_retour_fournisseur()["res_id"])
        retour.ligne_ids.quantite = 20
        transfert = self.env_pharmacien["stock.picking"].browse(retour.action_preparer()["res_id"])
        transfert.button_validate()
        avoir = self.env_pharmacien["chantrea.avoir.fournisseur"].search([("picking_id", "=", transfert.id)])
        self.assertEqual(avoir.state, "attendu")
        for champs in ({"abandonne": True}, {"state": "recu"}, {"pharmacie_id": self.sr.id}, {"reste": 0}):
            with self.assertRaises(AccessError):
                avoir.write(champs)
        autre = self.env["account.move"].create({
            "move_type": "in_refund", "partner_id": self.grossiste_b.id, "company_id": self.pp.company_id.id,
            "invoice_date": fields.Date.today(),
            "invoice_line_ids": [(0, 0, {"name": "x", "quantity": 1, "price_unit": 100})]})
        autre.action_post()
        with self.assertRaisesRegex(UserError, "not a credit note of"), self.env.cr.savepoint():
            avoir.write({"facture_ids": [(4, autre.id)]})
        with self.assertRaises(AccessError):
            self.en_tant_que(self.manager)["chantrea.avoir.fournisseur"].create({
                "pharmacie_id": self.pp.id, "partner_id": self.grossiste_a.id, "picking_id": transfert.id,
                "date": fields.Date.today()})
        avoir.invalidate_recordset()
        self.assertEqual((avoir.state, avoir.facture_ids), ("attendu", self.env["account.move"]))

    def test_r6_lignes_d_achat_groupe_de_sa_pharmacie(self):
        """R6 : un pharmacien ne voit que les lignes de sa pharmacie dans un achat groupé."""
        achat = self.en_tant_que(self.manager)["chantrea.achat.groupe"].create({
            "partner_id": self.grossiste_a.id, "livraison": "par_pharmacie",
            "pharmacie_ids": [(6, 0, (self.pp | self.sr).ids)],
            "ligne_ids": [(0, 0, {"product_id": self.medicament.id, "pharmacie_id": ph.id, "quantite": q})
                          for ph, q in ((self.pp, 30), (self.sr, 60))]})
        self.env.flush_all()
        self.env.invalidate_all()  # comme une requête du pharmacien : les règles s'appliquent à la lecture
        vu = self.env_pharmacien["chantrea.achat.groupe"].browse(achat.id)
        self.assertEqual(vu.ligne_ids.pharmacie_id, self.pp)
        self.env.invalidate_all()
        self.assertEqual(len(achat.ligne_ids), 2, "le manager voit tout")

    def test_r6_avoir_sans_le_prix_d_une_autre_pharmacie(self):
        """R6 : un lot acheté par une autre pharmacie (hors achat groupé) est rendu au coût de la pharmacie."""
        commande = self.confirmer(self.commande(self.grossiste_a, [(self.medicament, 50, 0.9, None)], pharmacie=self.sr))
        self.recevoir(commande.with_env(self.env), [("AUD-SR", 50, 400)])
        lot = self.env["stock.lot"].search([("name", "=", "AUD-SR")])
        self.medicament.with_company(self.pp.company_id).standard_price = 0.3
        self.env["stock.quant"]._update_available_quantity(self.medicament, self.pp.warehouse_id.lot_stock_id, 10,
                                                           lot_id=lot)
        quant = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id", "=",
                                                                          self.pp.warehouse_id.lot_stock_id.id)])
        retour = self.env_pharmacien["chantrea.retour.fournisseur"].browse(
            quant.with_env(self.env_pharmacien).action_chantrea_retour_fournisseur()["res_id"])
        retour.ligne_ids.quantite = 10
        transfert = self.env_pharmacien["stock.picking"].browse(retour.action_preparer()["res_id"])
        transfert.button_validate()
        avoir = self.env["chantrea.avoir.fournisseur"].search([("picking_id", "=", transfert.id)])
        self.assertTrue(avoir.ligne_ids.au_cout)
        self.assertAlmostEqual(avoir.montant_attendu, 3.0, msg="10 × 0,30, pas le prix d'Angkor (0,90)")
