"""Facturation des ventes à crédit (par vente ou mensuelle), relevé de compte, relances (D69)."""
from datetime import timedelta

from odoo import fields
from odoo.tests import tagged

from .common import ClientsCase


@tagged("post_install", "-at_install", "chantrea")
class TestFacturation(ClientsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.clinique.write({"chantrea_plafond_credit": 1000, "email": "compta@clinique.test"})
        cls.racine = cls.pp.company_id.root_id

    def test_facture_mensuelle(self):
        self.racine.chantrea_credit_facturation = "mensuelle"
        mois_passe = fields.Datetime.now() - timedelta(days=40)
        anciennes = [self.vente_a_credit(self.clinique, 20, date_order=fields.Datetime.to_string(mois_passe))
                     for _i in range(2)]
        du_mois = self.vente_a_credit(self.clinique, 10)
        self.assertFalse(du_mois.account_move, "pas de facture à la vente")
        dette_avant = self.clinique.chantrea_situation_credit()["dette"]
        self.env["pos.order"]._cron_chantrea_facturation_mensuelle()
        facture = anciennes[0].account_move
        self.assertTrue(facture)
        self.assertEqual(anciennes[1].account_move, facture, "une facture pour les ventes du mois passé")
        self.assertFalse(du_mois.account_move, "la vente de ce mois attend le mois prochain")
        self.assertEqual(facture.amount_total, 2.0)
        self.assertEqual(facture.partner_id, self.clinique)
        self.assertEqual(self.clinique.chantrea_situation_credit()["dette"], dette_avant, "dette inchangée")

    def test_facture_a_chaque_vente(self):
        self.racine.chantrea_credit_facturation = "vente"
        commande = self.vente_a_credit(self.clinique, 20)
        self.assertTrue(commande.account_move)
        self.assertEqual(commande.account_move.amount_residual, 1.0)

    def test_facturer_maintenant_et_releve(self):
        self.vente_a_credit(self.clinique, 20)
        action = self.clinique.with_user(self.manager).action_chantrea_facturer_credits()
        facture = self.env["account.move"].browse(action["domain"][0][2])
        self.assertEqual(facture.amount_total, 1.0)
        self.vente_a_credit(self.clinique, 10)
        releve = self.clinique._chantrea_releve()
        self.assertEqual((len(releve["factures"]), len(releve["ventes"]), releve["total"]), (1, 1, 1.5))
        html = self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_clients.releve", self.clinique.ids)[0].decode()
        self.assertIn("Statement of account", html)
        self.assertIn(facture.name, html)

    def test_relances(self):
        self.racine.write({"chantrea_relance_1": 15, "chantrea_relance_2": 30, "chantrea_relance_3": 60})
        self.vente_a_credit(self.clinique, 20)
        action = self.clinique.action_chantrea_facturer_credits()
        facture = self.env["account.move"].browse(action["domain"][0][2])
        echeance = facture.line_ids.filtered(lambda l: l.account_id.account_type == "asset_receivable")
        echeance.date_maturity = fields.Date.today() - timedelta(days=20)
        Partenaire = self.env["res.partner"]
        Partenaire._cron_chantrea_relances()
        self.assertEqual(self.clinique.chantrea_relance_niveau, 1)
        activites = self.clinique.activity_ids.filtered(lambda a: "reminder 1" in (a.summary or ""))
        self.assertEqual(activites.user_id, self.pharmacien_pp, "pharmacien responsable de la pharmacie")
        courriels = self.env["mail.mail"].search([("model", "=", "res.partner"), ("res_id", "=", self.clinique.id)])
        self.assertTrue(courriels.attachment_ids, "relevé joint")
        Partenaire._cron_chantrea_relances()
        self.assertEqual(len(self.clinique.activity_ids.filtered(lambda a: "reminder" in (a.summary or ""))), 1)
        echeance.date_maturity = fields.Date.today() - timedelta(days=35)
        Partenaire._cron_chantrea_relances()
        self.assertEqual(self.clinique.chantrea_relance_niveau, 2)
        # Payée : niveau remis à zéro.
        self.env["account.payment.register"].with_context(
            active_model="account.move", active_ids=facture.ids).create({})._create_payments()
        Partenaire._cron_chantrea_relances()
        self.assertEqual(self.clinique.chantrea_relance_niveau, 0)
