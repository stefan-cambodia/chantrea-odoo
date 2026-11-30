"""KHQR par pharmacie : compte Bakong de la branche, moyens de paiement sur ses caisses."""
from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestKhqrPharmacie(CaissePharmacieCase):

    def test_configuration_khqr(self):
        self.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        self.pp.action_configurer_khqr()
        methodes = self.pp.chantrea_khqr_methode_ids
        self.assertEqual(len(methodes), 2)
        self.assertEqual(sorted(methodes.mapped("chantrea_khqr_riels")), [False, True])
        self.assertTrue(methodes <= self.caisse.payment_method_ids, "ajoutés aux caisses de la pharmacie")
        self.assertEqual(sorted(methodes.with_context(lang="en_US").mapped("name")), ["KHQR in dollars", "KHQR in riels"],
                         "nommés dans chaque langue, pas seulement celle de la personne qui configure")
        compte = methodes.journal_id.bank_account_id
        self.assertEqual(compte.partner_id, self.pp.company_id.partner_id)
        self.assertEqual(compte.proxy_value, "pharmacie_pp@aclb")
        # QR code : identifiant Bakong et ville de la pharmacie.
        texte = compte._get_qr_vals("emv_qr", 10.0, self.env.ref("base.USD"), False, "PNH-0001", "")
        self.assertIn("pharmacie_pp@aclb", texte)
        self.assertIn("Phnom Penh", texte)
        # Relancé : rien en double ; autre pharmacie : son propre compte.
        self.pp.action_configurer_khqr()
        self.assertEqual(len(self.pp.chantrea_khqr_methode_ids), 2)
        self.assertFalse(self.sr.chantrea_khqr_methode_ids)

    def test_identifiant_bakong_obligatoire(self):
        with self.assertRaises(UserError):
            self.pp.action_configurer_khqr()
        self.pp.chantrea_bakong_id = "pas un identifiant"
        with self.assertRaises(UserError):
            self.pp.action_configurer_khqr()
