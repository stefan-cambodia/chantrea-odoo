"""Démarrage d'une pharmacie : import du catalogue de médicaments."""
from pathlib import Path

from odoo.tests import TransactionCase, tagged
from odoo.tools.misc import file_path


@tagged("post_install", "-at_install", "chantrea")
class TestImportCatalogue(TransactionCase):

    def test_modele_d_import_des_medicaments(self):
        modeles = self.env["product.template"].get_import_templates()
        modele = next(m for m in modeles if "medicaments.csv" in m["template"])
        contenu = Path(file_path("chantrea_pharmacie/static/import/medicaments.csv")).read_bytes()
        Import = self.env["base_import.import"].create({
            "res_model": "product.template", "file": contenu, "file_type": "text/csv", "file_name": "medicaments.csv"})
        options = {"has_headers": True, "quoting": '"', "separator": ",", "encoding": "utf-8",
                   "date_format": "%Y-%m-%d", "float_decimal_separator": ".", "float_thousand_separator": ","}
        apercu = Import.parse_preview(options)
        self.assertFalse(apercu.get("error"), apercu.get("error"))
        colonnes = apercu["headers"]
        resultat = Import.execute_import(colonnes, colonnes, options)
        self.assertFalse([m for m in resultat["messages"] if m["type"] == "error"], resultat["messages"])
        amoxicilline = self.env["product.template"].search([("default_code", "=", "AMOX500")])
        self.assertTrue(amoxicilline.chantrea_medicament)
        self.assertEqual((amoxicilline.tracking, amoxicilline.use_expiration_date), ("lot", True),
                         "médicament : lot et péremption imposés, même importé")
        self.assertEqual(amoxicilline.chantrea_classe_id.code, "J01")
        self.assertTrue(amoxicilline.chantrea_antibiotique)
        self.assertEqual(amoxicilline.chantrea_delivrance, "ordonnance")
        self.assertEqual(amoxicilline.chantrea_forme_id.name, "Capsule")
        self.assertEqual(str(amoxicilline.chantrea_visa_expiration), "2027-12-31")
        self.assertEqual(modele["label"], "Import template for medicines")
