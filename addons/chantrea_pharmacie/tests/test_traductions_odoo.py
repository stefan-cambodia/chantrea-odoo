"""Textes d'Odoo vus par le personnel des pharmacies, en khmer (i18n_clients/km*.po, lot 22).

Contrôles généraux des fichiers (variables, balises, chaque texte du code et de la base) :
chantrea_kh/tests/test_traductions_odoo.py. Ici, les libellés que citent les guides et quelques traductions
d'Odoo corrigées, tels que l'écran les reçoit.
"""
from odoo.tests import TransactionCase, tagged
from odoo.tools.translate import code_translations

from odoo.addons.chantrea_kh.traductions_odoo import fichiers_clients


@tagged("post_install", "-at_install", "chantrea")
class TestTraductionsOdooPharmacie(TransactionCase):

    @staticmethod
    def javascript(module):
        return {m["id"]: m["string"] for m in code_translations.get_web_translations(module, "km_KH")["messages"]}

    def test_fichiers(self):
        self.assertEqual([f.name for f in fichiers_clients("km_KH", ["chantrea_pharmacie"])],
                         ["km.po", "km_contexte.po"])

    def test_caisse_en_khmer(self):
        caisse = self.javascript("point_of_sale")
        self.assertEqual(caisse.get("Open Register"), "បើកម៉ាស៊ីនគិតលុយ")
        self.assertEqual(caisse.get("Close Register"), "បិទម៉ាស៊ីនគិតលុយ")
        self.assertEqual(caisse.get("Validate"), "បញ្ជាក់")
        self.assertEqual(caisse.get("New Order"), "ការបញ្ជាទិញថ្មី")
        self.assertEqual(self.javascript("pos_hr").get("Unlock Register"), "ដោះសោម៉ាស៊ីនគិតលុយ")

    def test_back_office_en_khmer(self):
        self.assertEqual(self.javascript("mail").get("Log note"), "កត់ចំណាំ")
        self.assertEqual(self.javascript("web").get("My Preferences"), "ការកំណត់ផ្ទាល់ខ្លួនរបស់ខ្ញុំ")
        self.assertEqual(self.env.ref("point_of_sale.action_pos_session").with_context(lang="km_KH").name, "វគ្គ")

    def test_traduction_d_odoo_corrigee(self):
        """Odoo traduit « Duplicate » par ត្រួត (« se chevaucher ») : remplacé par ចម្លង."""
        self.assertEqual(self.javascript("web").get("Duplicate"), "ចម្លង")
        self.assertEqual(self.javascript("web").get("Group By"), "ដាក់ជាក្រុមតាម")

    def test_sens_propre_a_un_module(self):
        """Même texte anglais, autre sens selon l'écran (km_contexte.po) : « State » est la province d'une
        adresse et l'état d'une activité ; « Sending » est un fragment de phrase dans la caisse."""
        def libelle(xmlid):
            return self.env.ref(xmlid).with_context(lang="km_KH").field_description

        self.assertEqual(libelle("base.field_res_partner__state_id"), "ខេត្ត")
        self.assertEqual(libelle("mail.field_mail_activity__state"), "ស្ថានភាព")
        self.assertEqual(self.javascript("point_of_sale").get("Sending"), "ការផ្ញើ")
        self.assertEqual(self.javascript("mail").get("Sending"), "កំពុងផ្ញើ")
