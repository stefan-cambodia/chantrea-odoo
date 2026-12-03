"""Démarrage d'une pharmacie : import du catalogue de médicaments et du stock d'ouverture."""
import base64
from datetime import date
from pathlib import Path

from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tools.misc import file_path

from .common import PharmacieCase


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
        # Fournisseur créé s'il n'existe pas (case à cocher de l'écran d'import).
        options["name_create_enabled_fields"] = {"seller_ids/partner_id": True}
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
        fournisseur = amoxicilline.seller_ids
        self.assertEqual((fournisseur.partner_id.name, fournisseur.price, fournisseur.delay),
                         ("Phnom Penh Medical Wholesale", 0.04, 7), "fournisseur, prix d'achat et délai")
        self.assertEqual(modele["label"], "Import template for medicines")


@tagged("post_install", "-at_install", "chantrea")
class TestStockOuverture(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.paracetamol = cls.env["product.product"].create({
            "name": "Paracetamol 500 mg (ouverture)", "default_code": "TPARA", "chantrea_medicament": True})
        cls.thermometre = cls.env["product.product"].create({
            "name": "Thermometer (ouverture)", "barcode": "8850000000999", "is_storable": True, "type": "consu"})

    def assistant(self, contenu, utilisateur=None):
        env = self.en_tant_que(utilisateur or self.manager)
        action = env["chantrea.pharmacie"].browse(self.pp.id).action_stock_ouverture()
        assistant = env["chantrea.stock.ouverture"].browse(action["res_id"])
        assistant.fichier = base64.b64encode(contenu.encode())
        assistant.action_lire()
        return assistant

    def test_lecture_et_erreurs(self):
        assistant = self.assistant(
            "product;lot;expiration_date;quantity;unit_cost\n"
            "TPARA;L1;06/2027;100;0,02\n"           # point-virgule, fin de mois, virgule décimale
            "TPARA;L2;2020-01-31;10;\n"              # périmé : quarantaine
            "TPARA;;2027-01-01;10;\n"                # lot manquant
            "TPARA;L3;31-12-2027;10;\n"              # date illisible
            "INCONNU;L4;2027-01-01;10;\n"            # produit inconnu
            "TPARA;L5;2027-01-01;0;\n"               # quantité nulle
            "8850000000999;;;5;3.5\n")               # par code-barres, sans lot
        lignes = assistant.ligne_ids
        self.assertEqual(lignes[0].peremption, date(2027, 6, 30))
        self.assertAlmostEqual(lignes[0].cout, 0.02)
        self.assertTrue(lignes[1].perime)
        self.assertFalse(lignes[1].erreur)
        self.assertIn("lot number required", lignes[2].erreur)
        self.assertIn("unreadable expiry date", lignes[3].erreur)
        self.assertIn("unknown product", lignes[4].erreur)
        self.assertIn("quantity", lignes[5].erreur)
        self.assertEqual(lignes[6].product_id, self.thermometre)
        self.assertFalse(lignes[6].erreur)
        self.assertEqual(assistant.nb_erreurs, 4)
        with self.assertRaises(UserError):
            assistant.action_appliquer()

    def test_stock_d_ouverture_par_inventaire(self):
        assistant = self.assistant(
            "product,lot,expiration_date,quantity,unit_cost\n"
            "TPARA,L1,2027-06-30,100,0.02\n"
            "TPARA,L1,2027-06-30,50,0.04\n"          # même lot deux fois : additionné
            "TPARA,L2,2020-01-31,10,\n"
            "Thermometer (ouverture),,,5,3.5\n")
        self.assertFalse(assistant.nb_erreurs)
        assistant.action_appliquer()
        stock = self.pp.warehouse_id.lot_stock_id
        Quant = self.env["stock.quant"]
        l1 = self.env["stock.lot"].search([("name", "=", "L1"), ("product_id", "=", self.paracetamol.id)])
        self.assertEqual(l1.expiration_date.date(), date(2027, 6, 30))
        self.assertEqual(Quant._get_available_quantity(self.paracetamol, stock, lot_id=l1, strict=True), 150)
        l2 = self.env["stock.lot"].search([("name", "=", "L2")])
        quarantaine = Quant.search([("lot_id", "=", l2.id), ("quantity", ">", 0)])
        self.assertEqual(quarantaine.location_id, self.pp.quarantaine_location_id, "lot périmé en quarantaine")
        self.assertEqual(Quant._get_available_quantity(self.thermometre, stock), 5)
        # Par inventaire : mouvements validés depuis l'emplacement d'inventaire (registres justes).
        mouvements = self.env["stock.move"].search([("product_id", "=", self.paracetamol.id), ("state", "=", "done")])
        self.assertEqual(set(mouvements.location_id.mapped("usage")), {"inventory"})
        self.assertTrue(all("Opening stock" in m.reference or "Opening stock" in (m.name or "") for m in mouvements),
                        mouvements.mapped("reference"))
        # Coût moyen pondéré posé dans la branche de la pharmacie.
        self.assertAlmostEqual(self.paracetamol.with_company(self.pp.company_id).standard_price,
                               (100 * 0.02 + 50 * 0.04) / 150, places=4)
        # Relancé avec le même lot et une autre date : refusé.
        autre = self.assistant("product,lot,expiration_date,quantity\nTPARA,L1,2028-01-01,10\n")
        self.assertIn("already exists", autre.ligne_ids.erreur)

    def test_reserve_aux_managers(self):
        with self.assertRaises(AccessError):
            self.assistant("product,quantity\nTPARA,1\n", utilisateur=self.pharmacien_pp)


@tagged("post_install", "-at_install", "chantrea")
class TestMiseEnService(PharmacieCase):

    def test_liste_de_mise_en_service(self):
        pharmacie = self.Pharmacie.with_env(self.en_tant_que(self.manager)).browse(self.sr.id)
        self.assertGreaterEqual(pharmacie.nb_points_mise_en_service, 4)
        for texte in ("responsible pharmacist", "licence", "Pharmacist", "till", "opening stock"):
            self.assertIn(texte, pharmacie.mise_en_service)
        # Tout est fait : plus rien à signaler.
        employe = self.env["hr.employee"].create({"name": "Pharmacien SR", "company_id": self.sr.company_id.id,
                                                  "chantrea_pharmacien": True})
        self.sr.pharmacien_responsable_id = employe
        type_licence = self.env["chantrea.pharmacie.type.licence"].search([], limit=1)
        self.env["chantrea.pharmacie.licence"].create({
            "pharmacie_id": self.sr.id, "type_id": type_licence.id, "numero": "L-SR",
            "date_emission": date(2026, 1, 1), "date_expiration": date(2030, 1, 1)})
        self.sr.action_nouvelle_caisse()
        produit = self.env["product.product"].create({"name": "Gauze (test)", "is_storable": True, "type": "consu"})
        self.env["stock.quant"]._update_available_quantity(produit, self.sr.warehouse_id.lot_stock_id, 5)
        self.sr.invalidate_recordset()
        # Points ajoutés par chantrea_pharmacie_pos (connexion par employés, code de validation) : à part.
        restants = [p for p in self.sr._points_mise_en_service()
                    if "Log in with Employees" not in p and "validation code" not in p]
        self.assertEqual(restants, [])
