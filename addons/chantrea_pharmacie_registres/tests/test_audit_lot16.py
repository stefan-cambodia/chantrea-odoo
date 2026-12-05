"""Sécurité : failles trouvées au second audit (lot 16, docs/pharmacy/AUDIT_SECURITE.md), une attaque par test.

Chaque appel est celui qu'un utilisateur ferait directement (RPC), sans passer par les écrans."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .test_reception import ReceptionCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditReceptionDestruction(ReceptionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env_pharmacien = cls.en_tant_que(cls.pharmacien_pp)

    def test_controle_de_reception_non_contournable(self):
        """S6 : le contexte skip_sanity_check ne fait plus entrer un lot périmé."""
        transfert = self.reception([(self.medicament, "CET-PERIME", 10, -5)], self.pharmacien_pp)
        with self.assertRaisesRegex(UserError, "CET-PERIME"):
            transfert.with_context(skip_sanity_check=True, skip_expired=True).button_validate()
        self.assertNotEqual(transfert.state, "done")

    def test_accord_peremption_courte_non_falsifiable(self):
        """S7 : l'accord du pharmacien ne s'écrit pas à la main, et vaut pour la quantité acceptée."""
        transfert = self.reception([(self.medicament, "CET-COURT", 2, 60)], self.pharmacien_pp)
        cle = self.env["stock.picking"]._chantrea_cle(transfert.move_line_ids)
        for utilisateur in (self.caissier_pp, self.pharmacien_pp):
            with self.assertRaises(AccessError):
                transfert.with_user(utilisateur).write({"chantrea_courtes_acceptees": f'["{cle}"]',
                                                        "chantrea_courtes_acceptees_par": self.pharmacien_pp.id})
        transfert.action_chantrea_accepter_courtes()
        transfert.move_line_ids.quantity = 200
        with self.assertRaisesRegex(UserError, "CET-COURT"):
            transfert.button_validate()

    def test_proces_verbal_de_destruction_fige(self):
        """S8 : un procès-verbal ne se crée pas « validé », et ne change plus une fois validé."""
        Destruction = self.env_pharmacien["chantrea.destruction"]
        with self.assertRaises(AccessError):
            Destruction.create({"pharmacie_id": self.pp.id, "state": "done", "name": "DEST/FAUX",
                                "pharmacien_id": self.manager.id, "temoin": "X"})
        self.reception([(self.medicament, "CET-PV", 30, 400)]).button_validate()
        lot = self.env["stock.lot"].search([("name", "=", "CET-PV")])
        destruction = Destruction.create({"pharmacie_id": self.pp.id, "temoin": "Dara", "ligne_ids": [(0, 0, {
            "product_id": self.medicament.id, "lot_id": lot.id, "location_id": self.pp.warehouse_id.lot_stock_id.id,
            "quantite": 5})]})
        destruction.action_valider()
        self.assertEqual(destruction.state, "done")
        with self.assertRaises(AccessError):
            destruction.write({"state": "draft"})
        with self.assertRaises(UserError):
            destruction.write({"temoin": "Quelqu'un d'autre"})
        with self.assertRaises(UserError):
            destruction.ligne_ids.write({"quantite": 1})
        with self.assertRaises(AccessError):
            destruction.ligne_ids.write({"cout_unitaire": 0})
        with self.assertRaises(UserError):
            destruction.ligne_ids.unlink()
        self.assertEqual(destruction.ligne_ids.quantite, 5)

    def test_retour_fournisseur_pour_une_autre_pharmacie(self):
        """S9 : l'assistant de retour créé par appel direct ne sort pas pour une pharmacie que l'on n'a pas."""
        self.reception([(self.medicament, "CET-RET", 30, 400)]).button_validate()
        quant = self.env["stock.quant"].search([("lot_id.name", "=", "CET-RET"), ("quantity", ">", 0)])
        partenaire = self.fournisseur
        assistant = self.env_pharmacien["chantrea.retour.fournisseur"].create({
            "pharmacie_id": self.sr.id, "partner_id": partenaire.id,
            "ligne_ids": [(0, 0, {"quant_id": quant.id, "quantite": 1})]})
        with self.assertRaises(AccessError):
            assistant.action_preparer()
        assistant = self.env["chantrea.retour.fournisseur"].create({
            "pharmacie_id": self.sr.id, "partner_id": partenaire.id,
            "ligne_ids": [(0, 0, {"quant_id": quant.id, "quantite": 1})]})
        with self.assertRaisesRegex(AccessError, "not in the stock"):
            assistant.action_preparer()
