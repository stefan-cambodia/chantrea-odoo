"""Tableau de bord du gérant : accès (D72), indicateurs (D73), résumé hebdomadaire (D74), page (D71)."""
from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import HttpCase, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase, VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestTableau(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Coût de la branche (le coût d'un produit dépend de la société).
        cls.paracetamol.with_company(cls.pp.company_id).standard_price = 0.02
        for utilisateur in (cls.manager, cls.pharmacien_pp, cls.caissier_pp):
            utilisateur.email = f"{utilisateur.login}@example.com"

    def tableau(self, utilisateur, **options):
        return self.env["chantrea.pharmacie"].with_env(self.en_tant_que(utilisateur)).tableau_de_bord(**options)

    @staticmethod
    def tuile(donnees, cle, liste="indicateurs"):
        return next(t for t in donnees[liste] if t["cle"] == cle)

    def test_acces(self):
        """Manager : toutes ses pharmacies ; pharmacien responsable : la sienne ; les autres : refusé."""
        self.assertEqual({p["id"] for p in self.tableau(self.manager)["pharmacies"]}, {self.pp.id, self.sr.id})
        donnees = self.tableau(self.pharmacien_pp)
        self.assertEqual([p["id"] for p in donnees["pharmacies"]], [self.pp.id])
        self.assertEqual(donnees["par_pharmacie"], [], "une seule pharmacie : pas de tableau par pharmacie")
        with self.assertRaises(AccessError):
            self.tableau(self.pharmacien_pp, pharmacie_id=self.sr.id)
        with self.assertRaises(AccessError):
            self.tableau(self.caissier_pp)
        self.pp.pharmacien_responsable_id = False
        with self.assertRaises(AccessError):
            self.tableau(self.pharmacien_pp)

    def test_ventes_marge_et_panier_compares(self):
        ligne = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)
        self.commande([ligne])
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)])
        retour = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=-2)])
        self.assertLess(retour.amount_total, 0)
        mois_dernier = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=4)])
        mois_dernier.date_order = fields.Datetime.now() - relativedelta(months=1)
        an_dernier = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=20)])
        an_dernier.date_order = fields.Datetime.now() - relativedelta(years=1)

        donnees = self.tableau(self.manager, pharmacie_id=self.pp.id)
        ca = self.tuile(donnees, "ca")
        self.assertAlmostEqual(ca["valeur"], 0.9, msg="2 × 10 comprimés à 0,05 $, moins le retour de 2")
        self.assertAlmostEqual(ca["precedente"], 0.2)
        self.assertAlmostEqual(ca["an_dernier"], 1.0)
        self.assertAlmostEqual(self.tuile(donnees, "marge")["valeur"], 0.9 - 18 * 0.02)
        self.assertAlmostEqual(self.tuile(donnees, "taux_marge")["valeur"], 60.0)
        self.assertEqual(self.tuile(donnees, "ventes")["valeur"], 2, "le retour n'est pas une vente")
        self.assertAlmostEqual(self.tuile(donnees, "panier")["valeur"], 0.45)
        action = ca["action"]
        self.assertEqual(action["res_model"], "report.pos.order")
        self.assertIn(("chantrea_pharmacie_id", "in", [self.pp.id]), action["domain"])
        self.assertEqual(self.env["report.pos.order"].search_count(action["domain"]), 3, "les lignes du mois")
        self.assertEqual(sum(donnees["graphique"]["series"][0]["valeurs"]), 2.1, "13 mois : l'an dernier compris")
        self.assertEqual(len(donnees["graphique"]["mois"]), 13)
        self.assertEqual(len(donnees["libelles"]["mois"]), 13)
        annee = self.tableau(self.manager, periode="year")
        self.assertFalse(annee["libelles"]["precedente"], "l'année n'a que l'an dernier")
        self.assertEqual(annee["libelles"]["periode"], str(fields.Date.today().year))

    def test_graphique_mois_finis_gardes(self):
        """Lot 20 : les mois finis depuis plus d'un mois sont gardés, le mois en cours et le précédent relus."""
        an_dernier = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=20)])
        an_dernier.date_order = fields.Datetime.now() - relativedelta(years=1)
        premier = self.tableau(self.manager, pharmacie_id=self.pp.id)["graphique"]
        gardes = self.env["chantrea.tableau.mois"].search([("pharmacie_id", "=", self.pp.id)])
        self.assertEqual(len(gardes), 11, "13 mois moins le mois en cours et le précédent")
        self.assertAlmostEqual(sum(gardes.mapped("montant")), 1.0)
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)])
        second = self.tableau(self.manager, pharmacie_id=self.pp.id)["graphique"]
        self.assertEqual(second["series"][0]["valeurs"][:-1], premier["series"][0]["valeurs"][:-1])
        self.assertAlmostEqual(second["series"][0]["valeurs"][-1] - premier["series"][0]["valeurs"][-1], 0.5,
                               msg="le mois en cours est relu")
        self.assertEqual(len(self.env["chantrea.tableau.mois"].search([("pharmacie_id", "=", self.pp.id)])), 11)
        # Une vente arrivée en retard dans un mois gardé (caisse restée hors ligne) : le mois est relu.
        tardive = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)])
        tardive.date_order = an_dernier.date_order
        troisieme = self.tableau(self.manager, pharmacie_id=self.pp.id)["graphique"]
        self.assertAlmostEqual(sum(troisieme["series"][0]["valeurs"]) - sum(second["series"][0]["valeurs"]), 0.5)

    def test_pertes_ecarts_de_caisse_et_consolide(self):
        destruction = self.env["chantrea.destruction"].create({
            "pharmacie_id": self.pp.id, "temoin": "Témoin",
            "ligne_ids": [(0, 0, {"product_id": self.paracetamol.id, "lot_id": self.lots[(self.paracetamol, "PERIME")].id,
                                  "location_id": self.pp.warehouse_id.lot_stock_id.id, "quantite": 50})]})
        destruction.action_valider()
        self.session.write({"state": "closed", "stop_at": fields.Datetime.now(), "chantrea_comptage_fait": True,
                            "chantrea_ecart_valeur": -3.0, "chantrea_ecart_signale": True})
        donnees = self.tableau(self.manager)
        self.assertAlmostEqual(self.tuile(donnees, "pertes")["valeur"], 50 * 0.02)
        caisse = self.tuile(donnees, "ecart_caisse")
        self.assertEqual(caisse["valeur"], -3.0)
        self.assertIn("1", caisse["detail"])
        self.assertEqual([ligne["id"] for ligne in donnees["par_pharmacie"]], [self.pp.id, self.sr.id])
        self.assertTrue(any("cash closing" in point["texte"] for point in donnees["attention"]))

    def test_gains_de_l_equilibrage(self):
        """Lot 26 (D127) : péremption évitée à la pharmacie source, achat évité à celle qui reçoit ; propositions
        à décider dans les points d'attention de la pharmacie qui recevrait."""
        Equilibrage = self.env["chantrea.equilibrage"].sudo()
        recue = Equilibrage.create({
            "source_id": self.pp.id, "destination_id": self.sr.id, "state": "recue",
            "date_recue": fields.Datetime.now(),
            "ligne_ids": [(0, 0, {"motif": "peremption", "product_id": self.paracetamol.id, "quantite": 10,
                                  "quantite_proposee": 10, "cout": 0.5, "quantite_recue": 10, "perte_evitee": 3.0}),
                          (0, 0, {"motif": "surstock", "product_id": self.amoxicilline.id, "quantite": 20,
                                  "quantite_proposee": 20, "cout": 0.5, "quantite_recue": 20, "achat_evite": 10.0})]})
        self.assertEqual(recue.ligne_ids.mapped("gain"), [3.0, 10.0])
        Equilibrage.create({"source_id": self.pp.id, "destination_id": self.sr.id, "ligne_ids": [
            (0, 0, {"motif": "surstock", "product_id": self.amoxicilline.id, "quantite": 50, "quantite_proposee": 50,
                    "cout": 0.5})]})
        donnees = self.tableau(self.manager)
        tuile = self.tuile(donnees, "equilibrage")
        self.assertAlmostEqual(tuile["valeur"], 13.0)
        self.assertEqual(tuile["action"]["res_model"], "chantrea.equilibrage.ligne")
        self.assertIn("saved from expiry", tuile["detail"])
        self.assertTrue(any("stock transfer(s) from another pharmacy to decide" in p["texte"] and p["pharmacie"]
                            == self.sr.name for p in donnees["attention"]))
        # Par pharmacie : la péremption évitée revient à Phnom Penh, l'achat évité à Siem Reap.
        self.assertAlmostEqual(self.tuile(self.tableau(self.manager, pharmacie_id=self.pp.id), "equilibrage")["valeur"],
                               3.0)
        self.assertAlmostEqual(self.tuile(self.tableau(self.manager, pharmacie_id=self.sr.id), "equilibrage")["valeur"],
                               10.0)

    def test_valeur_du_stock_avec_un_produit_fifo(self):
        """Lot 20 : valeur lue dans la vue « Stock value by pharmacy », sauf les produits au coût FIFO (calcul
        d'Odoo) ; le total reste celui d'Odoo, quant par quant."""
        categorie = self.env["product.category"].create({"name": "FIFO (test)"})
        categorie.with_company(self.pp.company_id).property_cost_method = "fifo"
        self.paracetamol.categ_id = categorie
        donnees = self.tableau(self.manager, pharmacie_id=self.pp.id)
        quants = self.env["stock.quant"].with_company(self.pp.company_id).search([
            ("chantrea_pharmacie_id", "=", self.pp.id), ("location_id.usage", "=", "internal"),
            ("quantity", "!=", 0)])
        self.assertTrue(quants.filtered(lambda q: q.product_id == self.paracetamol))
        self.assertAlmostEqual(self.tuile(donnees, "valeur_stock", "instantanes")["valeur"],
                               sum(quants.mapped("value")), places=2)

    def test_au_jour_et_points_attention(self):
        donnees = self.tableau(self.pharmacien_pp)
        self.assertEqual(self.tuile(donnees, "perimes", "instantanes")["valeur"], 3)
        self.assertEqual(self.tuile(donnees, "perimes", "instantanes")["alerte"], "danger")
        self.assertEqual(self.tuile(donnees, "bientot_perimes", "instantanes")["valeur"], 3)
        self.assertEqual(self.tuile(donnees, "valeur_stock", "instantanes")["action"]["res_model"], "chantrea.valeur.stock")
        # Valeur du stock calculée par regroupement (lot 16) : la même que celle d'Odoo, quant par quant.
        quants = self.env["stock.quant"].search([("chantrea_pharmacie_id", "=", self.pp.id),
                                                 ("location_id.usage", "=", "internal"), ("quantity", "!=", 0)])
        self.assertAlmostEqual(self.tuile(donnees, "valeur_stock", "instantanes")["valeur"], sum(quants.mapped("value")),
                               places=2)
        self.assertEqual(donnees["attention"][0]["niveau"], "danger")
        self.assertIn("expired", donnees["attention"][0]["texte"])
        self.assertIn("Narcotics", " ".join(p["texte"] for p in donnees["attention"]), "diazépam jamais compté")
        # Rupture : un médicament vendu ces 90 jours sans stock vendable.
        self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], quantite=100),
                       self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "PROCHE")], quantite=30)])
        self.env["stock.quant"].search([("product_id", "=", self.amoxicilline.id),
                                        ("lot_id", "=", self.lots[(self.amoxicilline, "PERIME")].id)]).sudo().unlink()
        ruptures = self.tuile(self.tableau(self.pharmacien_pp), "ruptures", "instantanes")
        self.assertEqual(ruptures["valeur"], 1)
        self.assertEqual(self.env["chantrea.couverture.stock"].search(ruptures["action"]["domain"]).product_id,
                         self.amoxicilline)

    def test_resume_hebdomadaire(self):
        Mail = self.env["mail.mail"]
        avant = Mail.search([])
        self.env["chantrea.pharmacie"]._cron_resume_hebdomadaire()
        courriels = Mail.search([]) - avant
        pour_manager = courriels.filtered(lambda m: self.manager.partner_id in m.recipient_ids)
        pour_pharmacien = courriels.filtered(lambda m: self.pharmacien_pp.partner_id in m.recipient_ids)
        self.assertEqual((len(pour_manager), len(pour_pharmacien)), (1, 1))
        self.assertFalse(courriels.filtered(lambda m: self.caissier_pp.partner_id in m.recipient_ids))
        self.assertIn("By pharmacy", pour_manager.body_html)
        self.assertIn(self.sr.name, pour_manager.body_html)
        self.assertNotIn(self.sr.name, pour_pharmacien.body_html, "le pharmacien ne reçoit que sa pharmacie")
        self.assertIn("/odoo/pharmacy-dashboard", pour_pharmacien.body_html)
        self.assertTrue(pour_pharmacien.subject.startswith("Pharmacies: "))
        # Réglage : plus de résumé.
        self.env.company.root_id.chantrea_resume_hebdo = False
        avant = Mail.search([])
        self.env["chantrea.pharmacie"]._cron_resume_hebdomadaire()
        self.assertFalse(Mail.search([]) - avant)


@tagged("post_install", "-at_install", "chantrea")
class TestToursTableau(CaissePharmacieCase, HttpCase):

    def test_page_du_tableau_de_bord(self):
        self.start_tour("/odoo/pharmacy-dashboard", "chantrea_pharmacie_tableau_page", login=self.manager.login)
