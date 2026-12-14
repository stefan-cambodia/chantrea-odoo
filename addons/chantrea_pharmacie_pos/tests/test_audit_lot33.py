"""Cinquième audit de sécurité (lot 33, D146-D147) : la caisse après les lots 30 et 32, et les failles des audits
précédents rejouées contre le code récent. Une attaque par test, jouée avec les droits de l'attaquant (appel direct
des méthodes publiques, ou vente fabriquée envoyée à sync_from_ui)."""
from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Caisse(VenteCaisseCase):

    def caissier(self, enregistrements):
        return enregistrements.with_env(self.en_tant_que(self.caissier_pp))

    def test_s100_paiement_d_une_vente_payee(self):
        """Les droits de la caisse sur pos.payment (Odoo : lecture, écriture, création, suppression) laissaient un
        caissier baisser, supprimer ou ajouter un paiement d'une vente payée tant que la session est ouverte :
        espèces gardées sans écart à la clôture, règlement de dette (lot 30) réduit après coup."""
        vente = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)])
        paiement = self.caissier(vente.payment_ids)
        with self.assertRaises(UserError):
            paiement.write({"amount": 0.01})
        with self.assertRaises(UserError):
            paiement.unlink()
        with self.assertRaises(UserError):
            self.caissier(self.env["pos.payment"]).create({
                "pos_order_id": vente.id, "payment_method_id": self.especes.id, "amount": -0.4})
        self.assertAlmostEqual(sum(vente.payment_ids.mapped("amount")), vente.amount_total, places=2)

    def test_s101_ligne_d_une_vente_payee(self):
        """Mêmes droits sur les lignes (pos.order.line, pos.pack.operation.lot) : après les contrôles de la
        synchronisation, un caissier changeait la remise, la quantité, le prix ou le lot d'une ligne payée (lot
        rappelé effacé du registre, remise de déstockage ajoutée après coup), ou la supprimait."""
        vente = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)])
        ligne = self.caissier(vente.lines)
        for valeurs in ({"discount": 90}, {"qty": 1}, {"price_unit": 0.01}):
            with self.assertRaises(UserError):
                ligne.write(valeurs)
        with self.assertRaises(UserError):
            ligne.pack_lot_ids.write({"lot_name": "AUTRE-LOT"})
        with self.assertRaises(UserError):
            ligne.pack_lot_ids.unlink()
        with self.assertRaises(UserError):
            ligne.unlink()
        with self.assertRaises(UserError):
            self.caissier(self.env["pos.order.line"]).create({
                "order_id": vente.id, "product_id": self.paracetamol.id, "qty": 1, "price_unit": 0.05,
                "price_subtotal": 0.05, "price_subtotal_incl": 0.05})

    def test_s114_client_session_et_montants_d_une_vente_payee(self):
        """Le client, la session et les montants d'une vente payée s'écrivaient par un appel direct : une vente à
        crédit (sa dette) ou un règlement passait à un autre client ; une vente passait dans la session d'une autre
        caisse (écart de caisse déplacé)."""
        client = self.env["res.partner"].create({"name": "Client (audit 33)"})
        autre = self.env["res.partner"].create({"name": "Autre client (audit 33)"})
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 1)],
                                 partner_id=client.id)
        sienne = commande.with_env(self.en_tant_que(self.caissier_pp))
        for valeurs in ({"partner_id": autre.id}, {"partner_id": False}, {"amount_total": 0.01},
                        {"amount_paid": 0.01}, {"session_id": commande.session_id.id + 1000}):
            with self.assertRaises(UserError, msg=valeurs):
                sienne.write(valeurs)
        sans_client = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 1)])
        sans_client.with_env(self.en_tant_que(self.caissier_pp)).partner_id = client
        self.assertEqual(sans_client.partner_id, client, "client ajouté à une vente payée (pour la facturer)")
