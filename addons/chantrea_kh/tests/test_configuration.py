from unittest.mock import patch

from odoo.tests import TransactionCase, tagged
from odoo.tools import config


@tagged("post_install", "-at_install", "chantrea")
class TestConfigurationKh(TransactionCase):

    def test_devise_principale_usd(self):
        company = self.env.ref("base.main_company")
        self.assertEqual(company.currency_id, self.env.ref("base.USD"), "USD doit être la devise principale")

    @patch.dict(config.options, {"email_from": "erp@exemple.test"})
    def test_expediteur_du_domaine_d_alias(self):
        """Créer le domaine d'alias (réception des courriels) ne doit pas changer
        l'adresse d'expédition : elle reste EMAIL_FROM, la seule autorisée."""
        domaine = self.env["mail.alias.domain"].create({"name": "exemple.test"})
        self.assertEqual(domaine.default_from_email, "erp@exemple.test")

    @patch.dict(config.options, {"email_from": False})
    def test_expediteur_du_domaine_d_alias_sans_reglage(self):
        domaine = self.env["mail.alias.domain"].create({"name": "exemple.test"})
        self.assertEqual(domaine.default_from_email, "notifications@exemple.test")

    def test_riel_actif_sans_decimales(self):
        khr = self.env.ref("base.KHR")
        self.assertTrue(khr.active)
        self.assertEqual(khr.rounding, 1.0)

    def test_langues_actives(self):
        actives = self.env["res.lang"].search([]).mapped("code")
        for code in ("fr_FR", "en_US", "km_KH", "zh_CN", "ru_RU"):
            self.assertIn(code, actives)

    def test_dates_jour_mois_annee(self):
        for code in ("fr_FR", "en_US", "km_KH"):
            self.assertEqual(self.env["res.lang"]._lang_get(code).date_format, "%d/%m/%Y", code)

    def test_provinces_du_cambodge(self):
        """Les 25 provinces (ISO 3166-2:KH), absentes d'Odoo 19 : adresse des sociétés et pharmacies."""
        provinces = self.env["res.country.state"].search([("country_id", "=", self.env.ref("base.kh").id)])
        self.assertEqual(len(provinces), 25)
        self.assertEqual(self.env.ref("chantrea_kh.state_kh_12").name, "Phnom Penh")
        self.assertEqual(self.env.ref("chantrea_kh.state_kh_17").code, "KH-17")
