"""Lot 30 : dettes des clients pros réglées à la caisse (D134 à D137), lettrage à la clôture, contrôles du serveur."""
from datetime import timedelta

from odoo import Command, fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from .common import ClientsCase


@tagged("post_install", "-at_install", "chantrea")
class TestReglement(ClientsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.clinique.write({"chantrea_plafond_credit": 1000})
        cls.racine = cls.pp.company_id.root_id
        cls.racine.chantrea_credit_facturation = "mensuelle"
        cls.caissier_caisse = cls.caissier_pp

    def facture(self, quantite, jours_avant_echeance=0):
        """Facture de ventes à crédit de la clinique (montant : quantite × 0,05 $)."""
        self.vente_a_credit(self.clinique, quantite)
        action = self.clinique.with_user(self.manager).action_chantrea_facturer_credits()
        facture = self.env["account.move"].browse(action["domain"][0][2])
        if jours_avant_echeance:
            facture.line_ids.filtered(lambda l: l.account_id.account_type == "asset_receivable").date_maturity = \
                fields.Date.today() - timedelta(days=jours_avant_echeance)
            facture.invoice_date_due = fields.Date.today() - timedelta(days=jours_avant_echeance)
        return facture

    def reglement(self, montant, choix, client=None, methode=None, lignes=(), en_plus=0.0, **champs):
        """Règlement envoyé comme par la caisse : rien de vendu, argent reçu, compte client diminué d'autant."""
        paiements = [[0, 0, {"payment_method_id": (methode or self.especes).id, "amount": montant + en_plus,
                             "name": fields.Datetime.now()}],
                     [0, 0, {"payment_method_id": self.compte_client.id, "amount": -montant,
                             "name": fields.Datetime.now()}]]
        return self.commande(list(lignes), partner_id=(client or self.clinique).id, payment_ids=paiements,
                             chantrea_reglement=True, chantrea_reglement_factures=",".join(map(str, choix)),
                             **champs)

    def dettes(self, utilisateur=None):
        return self.clinique.with_user(utilisateur or self.caissier_caisse).chantrea_dettes_a_regler(self.caisse.id)

    def cloturer(self):
        session = self.session
        session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
        resultat = session.close_session_from_ui()
        self.assertTrue(resultat.get("successful"), resultat)
        return session

    def test_reglement_partiel_lettre_a_la_cloture(self):
        ancienne = self.facture(20, jours_avant_echeance=10)  # 1,00 $
        recente = self.facture(10)  # 0,50 $
        dettes = self.dettes()
        self.assertEqual([d["id"] for d in dettes["lignes"]], [ancienne.id, recente.id], "plus ancienne d'abord")
        self.assertEqual(dettes["total"], 1.5)
        self.assertEqual(dettes["lignes"][0]["retard"], 10)
        reglement = self.reglement(1.2, [ancienne.id, recente.id])
        self.assertTrue(reglement.chantrea_reglement)
        self.assertFalse(reglement.chantrea_a_verifier, reglement.chantrea_anomalie)
        self.assertFalse(reglement.account_move, "un règlement n'est pas facturé")
        self.assertEqual(reglement.chantrea_reglement_montant, 1.2)
        self.assertEqual(reglement.chantrea_reglement_facture_ids, ancienne | recente)
        # Session encore ouverte : la caisse ne repropose que ce qui reste.
        dettes = self.dettes()
        self.assertEqual([(d["id"], d["reste"]) for d in dettes["lignes"]], [(recente.id, 0.3)])
        self.assertEqual(self.clinique.chantrea_situation_credit()["dette"], 0.3)
        self.assertEqual(self.clinique.chantrea_situation_credit()["retard"], 0,
                         "la facture en retard est réglée : plus de retard ni de relance avant la clôture")
        self.cloturer()
        self.assertIn(ancienne.payment_state, ("paid", "in_payment"))
        self.assertAlmostEqual(ancienne.amount_residual, 0.0)
        self.assertAlmostEqual(recente.amount_residual, 0.3)
        self.assertEqual(self.dettes()["total"], 0.3)
        # Relevé de compte : le paiement reçu, le total dû.
        releve = self.clinique._chantrea_releve()
        self.assertEqual(releve["total"], 0.3)
        self.assertEqual([r["montant"] for r in releve["reglements"]], [1.2])
        html = self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_clients.releve", self.clinique.ids)[0].decode()
        self.assertIn("Payments received", html)
        # Rapport de clôture : le règlement à part des ventes.
        donnees = self.session._chantrea_donnees_cloture()
        self.assertEqual((donnees["nb_reglements"], donnees["total_reglements"]), (1, 1.2))
        html = self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_caisse.rapport_cloture", self.session.ids)[0].decode()
        self.assertIn("Debt payments", html)

    def test_facture_d_une_autre_pharmacie(self):
        societe_sr = self.sr.company_id
        facture = self.env["account.move"].with_company(societe_sr).create({
            "move_type": "out_invoice", "partner_id": self.clinique.id, "company_id": societe_sr.id,
            "invoice_line_ids": [Command.create({"product_id": self.paracetamol.id, "quantity": 10,
                                                 "price_unit": 0.4, "tax_ids": []})]})
        facture.action_post()
        dettes = self.dettes()
        self.assertEqual(dettes["lignes"][0]["pharmacie"], self.sr.name)
        self.reglement(4.0, [facture.id])
        self.cloturer()
        self.assertAlmostEqual(facture.amount_residual, 0.0, msg="lettrée depuis la caisse de Phnom Penh")

    def test_ventes_pas_encore_facturees_lettrees_sur_leur_facture(self):
        self.vente_a_credit(self.clinique, 20)  # 1,00 $, facturé le 1er du mois
        dettes = self.dettes()
        self.assertEqual([(d["id"], d["reste"]) for d in dettes["lignes"]], [(0, 1.0)])
        reglement = self.reglement(1.0, [0])
        self.assertFalse(reglement.chantrea_a_verifier, reglement.chantrea_anomalie)
        self.assertFalse(self.dettes()["lignes"])
        self.cloturer()
        self.assertFalse(self.dettes()["lignes"], "crédit au compte : rien à régler")
        action = self.clinique.with_user(self.manager).action_chantrea_facturer_credits()
        facture = self.env["account.move"].browse(action["domain"][0][2])
        self.assertAlmostEqual(facture.amount_residual, 0.0, msg="crédit du règlement lettré sur la facture")
        self.assertEqual(self.clinique.chantrea_situation_credit()["dette"], 0.0)

    def test_qui_peut_lister_les_dettes(self):
        self.facture(20)
        patient = self.env["res.partner"].create({"name": "Patient (test)"})
        with self.assertRaises(UserError):
            patient.with_user(self.caissier_caisse).chantrea_dettes_a_regler(self.caisse.id)
        with self.assertRaises(AccessError):
            self.clinique.with_user(self.gestionnaire_contacts).chantrea_dettes_a_regler(self.caisse.id)
        autre = new_test_user(self.env, login="caissier_sr_reglement", groups="point_of_sale.group_pos_user",
                              company_id=self.sr.company_id.id, company_ids=[(6, 0, self.sr.company_id.ids)])
        with self.assertRaises(AccessError):
            self.clinique.with_user(autre).chantrea_dettes_a_regler(self.caisse.id)
        # Le caissier voit les factures, pas le plafond ni la dette (R8).
        self.assertNotIn("dette", self.clinique.with_user(self.caissier_caisse).chantrea_situation_credit())

    def test_attaques_signalees(self):
        """Règlements fabriqués ou détournés : signalés « à vérifier », jamais lettrés sur la facture d'un autre."""
        facture = self.facture(20)
        hopital = self.env["res.partner"].create({"name": "Hôpital (test)", "is_company": True,
                                                  "chantrea_client_pro": "clinique", "chantrea_plafond_credit": 100})
        # Facture de la clinique « réglée » au nom de l'hôpital.
        detourne = self.reglement(1.0, [facture.id], client=hopital)
        self.assertTrue(detourne.chantrea_a_verifier)
        self.assertFalse(detourne.chantrea_reglement_facture_ids)
        # Plus que le dû : le reste demeure au crédit du compte, signalé.
        trop = self.reglement(5.0, [facture.id])
        self.assertIn("credit", trop.chantrea_ecart_ids.mapped("cause"))
        # Une vente avec un compte client négatif : un règlement déguisé.
        deguise = self.commande(
            [self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)], partner_id=self.clinique.id,
            payment_ids=[
                [0, 0, {"payment_method_id": self.especes.id, "amount": 1.5, "name": fields.Datetime.now()}],
                [0, 0, {"payment_method_id": self.compte_client.id, "amount": -1.0, "name": fields.Datetime.now()}]])
        self.assertTrue(deguise.chantrea_a_verifier)
        # Un règlement qui vend aussi un article.
        avec_article = self.reglement(1.0, [facture.id], lignes=[
            self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 1)], en_plus=0.05)
        self.assertTrue(avec_article.chantrea_a_verifier)
        # Client sans crédit (patient).
        patient = self.env["res.partner"].create({"name": "Patient (test)"})
        self.assertTrue(self.reglement(1.0, [facture.id], client=patient).chantrea_a_verifier)
        # Le choix d'un règlement payé ne se réécrit pas.
        with self.assertRaises(AccessError):
            trop.with_user(self.manager).write({"chantrea_reglement_factures": "1"})
        self.cloturer()
        self.assertAlmostEqual(facture.amount_residual, 0.0, msg="réglée par la clinique (règlement « trop »)")
        self.assertFalse(self.env["account.move.line"].search([
            ("chantrea_reglement_commande_id", "=", detourne.id), ("reconciled", "=", True)]),
            "le règlement de l'hôpital n'est lettré sur aucune facture de la clinique")
