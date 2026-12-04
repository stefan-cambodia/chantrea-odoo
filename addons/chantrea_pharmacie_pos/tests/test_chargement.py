"""Données chargées par la caisse d'une pharmacie à l'ouverture."""
from odoo.tests import tagged

from .common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestChargement(CaissePharmacieCase):

    def test_donnees_de_la_caisse(self):
        type_licence = self.env.ref("chantrea_pharmacie.type_licence_pharmacie")
        self.env["chantrea.pharmacie.licence"].create({
            "pharmacie_id": self.pp.id, "type_id": type_licence.id, "numero": "MoH-PP-1",
            "date_expiration": "2030-01-01"})
        self.pp.nom_km = "ឱសថស្ថាន"
        session = self.ouvrir_session()
        donnees = session.with_user(self.caissier_pp).with_company(self.pp.company_id).load_data([])
        config = donnees["pos.config"][0]
        self.assertEqual(config["chantrea_pharmacie_nom_km"], "ឱសថស្ថាន")
        self.assertEqual(config["chantrea_licence_numero"], "MoH-PP-1", "lu même par un caissier")
        self.assertEqual(config["chantrea_controle_visa"], "avertissement")
        self.assertEqual(config["chantrea_police_ticket"], "sans")
        self.assertEqual((config["chantrea_etiquettes"], config["chantrea_etiquette_largeur"]), ("ticket", 70),
                         "étiquettes de délivrance sur l'imprimante de tickets par défaut (D64)")
        self.assertIn("chantrea.delivrance", donnees)
        produits = {p["id"]: p for p in donnees["product.template"]}
        amox = produits[self.amoxicilline.product_tmpl_id.id]
        self.assertEqual(amox["chantrea_delivrance"], "ordonnance")
        self.assertEqual(amox["chantrea_etat_visa"], "valide")

    def test_instantane_des_lots_de_la_pharmacie(self):
        """Lots du stock de la caisse avec leur quantité, lisibles par un caissier (hors ligne)."""
        lot_sr = self.env["stock.lot"].create({"name": "SR-ONLY", "product_id": self.paracetamol.id})
        self.env["stock.quant"]._update_available_quantity(
            self.paracetamol, self.sr.warehouse_id.lot_stock_id, 10, lot_id=lot_sr)
        session = self.ouvrir_session()
        donnees = session.with_user(self.caissier_pp).with_company(self.pp.company_id).load_data(["stock.lot"])
        lots = {lot["name"]: lot for lot in donnees["stock.lot"]}
        self.assertNotIn("SR-ONLY", lots, "seulement le stock de la pharmacie de la caisse")
        proche = lots[self.lots[(self.paracetamol, "PROCHE")].name]
        self.assertEqual(proche["_chantrea_quantite"], 30)
        self.assertTrue(proche["expiration_date"])
        self.assertIn(self.lots[(self.paracetamol, "PERIME")].name, lots,
                      "le lot périmé est connu de la caisse, qui le refuse")

    def test_lot_rappele_connu_mais_jamais_propose(self):
        """D54 : un lot rappelé n'est plus proposé ; la caisse le connaît pour refuser une boîte restée
        sur l'étagère, même s'il n'a plus de stock (en quarantaine)."""
        loin, proche = self.lots[(self.amoxicilline, "LOIN")], self.lots[(self.amoxicilline, "PROCHE")]
        proche.chantrea_rappele = True
        vide = self.env["stock.lot"].create({"name": "RAPPELE-VIDE", "product_id": self.amoxicilline.id,
                                             "chantrea_rappele": True})
        lots = self.env["pos.order.line"].get_existing_lots(self.pp.company_id.id, self.caisse.id, self.amoxicilline.id)
        self.assertEqual([lot["name"] for lot in lots], [loin.name])
        session = self.ouvrir_session()
        donnees = session.with_user(self.caissier_pp).with_company(self.pp.company_id).load_data(["stock.lot"])
        charges = {lot["name"]: lot for lot in donnees["stock.lot"]}
        self.assertTrue(charges[proche.name]["chantrea_rappele"])
        self.assertTrue(charges[vide.name]["chantrea_rappele"])
        self.assertFalse(charges[loin.name]["chantrea_rappele"])

    def test_pharmaciens_reconnus_par_la_caisse(self):
        self.caisse.module_pos_hr = True
        session = self.ouvrir_session()
        donnees = session.with_company(self.pp.company_id).load_data(["hr.employee"])
        employes = {e["id"]: e for e in donnees["hr.employee"]}
        self.assertTrue(employes[self.sokha.id]["chantrea_pharmacien"])
        self.assertFalse(employes[self.dara.id]["chantrea_pharmacien"])
        self.assertTrue(employes[self.sokha.id]["_pin"], "empreinte du PIN pour la validation hors ligne")

    def test_lots_proposes_en_fefo_sans_les_perimes(self):
        lots = self.env["pos.order.line"].get_existing_lots(
            self.pp.company_id.id, self.caisse.id, self.amoxicilline.id)
        self.assertEqual([lot["name"] for lot in lots],
                         [self.lots[(self.amoxicilline, "PROCHE")].name, self.lots[(self.amoxicilline, "LOIN")].name])
        self.assertTrue(all(lot["expiration_date"] for lot in lots))

    def test_taux_des_riels_de_la_pharmacie(self):
        self.pp.write({"chantrea_taux_mode": "fixe", "chantrea_taux_fixe": 4050, "chantrea_arrondi_khr": 500})
        self.assertEqual(self.caisse.chantrea_taux_mode, "fixe")
        self.assertEqual(self.caisse.chantrea_taux_caisse, 4050)
        self.assertEqual(self.caisse.chantrea_arrondi_khr, 500)
        autre = self.env["pos.config"].browse(self.sr.action_nouvelle_caisse()["res_id"])
        self.assertEqual(autre.chantrea_taux_mode, "officiel", "chaque pharmacie a son taux")
        # Exception pour une caisse, gardée tant que la pharmacie ne change pas son réglage.
        self.caisse.chantrea_taux_fixe = 4100
        self.assertEqual(self.caisse.chantrea_taux_caisse, 4100)
        self.assertTrue(autre.module_pos_hr, "caisse de pharmacie connectée avec les employés")

    def test_police_du_ticket_choisie_par_l_administrateur(self):
        self.assertEqual(self.caisse.chantrea_police_ticket, "sans", "Noto Sans Khmer par défaut")
        self.env.company.root_id.chantrea_police_ticket = "serif"
        self.assertEqual(self.pp.company_id.chantrea_police_ticket, "serif", "recopié sur les branches")
        self.assertEqual(self.caisse.chantrea_police_ticket, "serif")
        reglages = self.env["res.config.settings"].create({})
        self.assertEqual(reglages.chantrea_police_ticket, "serif")

    def test_polices_embarquees_avec_leur_licence(self):
        from odoo.tools import file_path
        for fichier in ("NotoSansKhmer-Regular.ttf", "NotoSansKhmer-Bold.ttf", "NotoSerifKhmer-Regular.ttf",
                        "NotoSerifKhmer-Bold.ttf", "OFL.txt"):
            self.assertTrue(file_path(f"chantrea_pharmacie_pos/static/src/fonts/{fichier}"))
