"""Sécurité : attaques par appel direct (RPC) d'un caissier ou d'un pharmacien d'une autre pharmacie.

Chaque test rejoue une faille trouvée à l'audit du 01/12/2026 (docs/pharmacy/AUDIT_SECURITE.md)."""
from odoo.exceptions import AccessError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestSecurite(VenteCaisseCase):

    def vente_sur_ordonnance(self):
        delivrance = self.delivrance(numero_ordonnance="RX-SEC")
        lot = self.lots[(self.amoxicilline, "LOIN")]
        return self.commande([self.ligne(self.amoxicilline, lot, 1, delivrance["uuid"])], [delivrance])

    def test_caissier_ne_falsifie_pas_une_delivrance(self):
        commande = self.vente_sur_ordonnance()
        caissier = self.en_tant_que(self.caissier_pp)
        delivrance = caissier["chantrea.delivrance"].browse(commande.chantrea_delivrance_ids.id)
        with self.assertRaises(AccessError):
            delivrance.write({"type": "derogation", "motif_derogation": "falsifié"})
        with self.assertRaises(AccessError):
            caissier["chantrea.delivrance"].create({"type": "ordonnance", "patient_nom": "X", "order_id": commande.id,
                                                    "employe_validateur_id": self.sokha.id})
        # Le pharmacien peut corriger.
        self.en_tant_que(self.pharmacien_pp)["chantrea.delivrance"].browse(delivrance.id).write(
            {"numero_ordonnance": "RX-SEC-2"})

    def test_la_caisse_du_caissier_enregistre_toujours_ses_delivrances(self):
        """La vente envoyée par la caisse du caissier (sync_from_ui avec ses droits) passe."""
        self.env = self.en_tant_que(self.caissier_pp)
        commande = self.vente_sur_ordonnance()
        self.assertEqual(commande.chantrea_delivrance_ids.numero_ordonnance, "RX-SEC")
        self.assertEqual(commande.lines.chantrea_delivrance_id, commande.chantrea_delivrance_ids)

    def test_quarantaine_reservee_aux_pharmaciens(self):
        quant = self.env["stock.quant"].search([("lot_id", "=", self.lots[(self.paracetamol, "LOIN")].id),
                                                ("quantity", ">", 0)], limit=1)
        with self.assertRaises(AccessError):
            self.en_tant_que(self.caissier_pp)["stock.quant"].browse(quant.id).action_chantrea_quarantaine()
        self.assertTrue(self.en_tant_que(self.pharmacien_pp)["stock.quant"].browse(quant.id).action_chantrea_quarantaine())

    def test_khqr_reserve_aux_managers(self):
        self.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        for utilisateur in (self.caissier_pp, self.pharmacien_pp):
            with self.assertRaises(AccessError):
                self.en_tant_que(utilisateur)["chantrea.pharmacie"].browse(self.pp.id).action_configurer_khqr()
        self.en_tant_que(self.manager)["chantrea.pharmacie"].browse(self.pp.id).action_configurer_khqr()

    def test_pas_de_demande_de_stock_pour_une_autre_pharmacie(self):
        pharmacien = self.en_tant_que(self.pharmacien_pp)
        transfert = pharmacien["chantrea.transfert.pharmacie"].create({
            "destination_id": self.sr.id, "source_id": self.pp.id,
            "ligne_ids": [(0, 0, {"product_id": self.paracetamol.id, "quantite": 5})]})
        with self.assertRaises(AccessError):
            transfert.action_demander()
        self.assertFalse(self.env["stock.picking"].search([("origin", "=", f"{self.pp.code} → {self.sr.code}")]))

    def test_rappels_de_peremption_cloisonnes(self):
        lot = self.lots[(self.paracetamol, "LOIN")]
        self.env["chantrea.alerte.peremption"].create({"lot_id": lot.id, "pharmacie_id": self.sr.id, "seuil": 30})
        alertes = self.en_tant_que(self.pharmacien_pp)["chantrea.alerte.peremption"].search([])
        self.assertFalse(alertes.filtered(lambda a: a.pharmacie_id == self.sr))
