"""Rapports : ventes par pharmacie (marge), valeur du stock, délivrances, tableau de bord."""
from odoo.tests import tagged
from odoo.tools.safe_eval import safe_eval

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestRapports(VenteCaisseCase):

    def test_ventes_par_pharmacie(self):
        self.paracetamol.standard_price = 0.02
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite=10)])
        self.env.flush_all()
        groupes = self.env["report.pos.order"]._read_group(
            [("chantrea_pharmacie_id", "!=", False)], ["chantrea_pharmacie_id"], ["price_total:sum", "product_qty:sum"])
        self.assertEqual(len(groupes), 1)
        pharmacie, total, quantite = groupes[0]
        self.assertEqual(pharmacie, self.pp)
        self.assertAlmostEqual(total, 0.5)
        self.assertEqual(quantite, 10)
        action = self.env.ref("chantrea_pharmacie_registres.action_ventes_pharmacies")
        self.assertIn("margin", action.context)

    def test_analyse_des_medicaments_et_heures(self):
        """Ordonnance, dérogation ou sans ordonnance ; antibiotiques ; heure et jour à l'heure de la pharmacie."""
        self.amoxicilline.product_tmpl_id.chantrea_classe_id = self.env.ref("chantrea_pharmacie.classe_atc_j01")
        self.pp.company_id.partner_id.tz = "Asia/Phnom_Penh"
        amox = self.lots[(self.amoxicilline, "LOIN")]
        ordonnance = self.delivrance()
        derogation = self.delivrance(type="derogation", motif_derogation="Renouvellement")
        commande = self.commande([
            self.ligne(self.amoxicilline, amox, 2, ordonnance["uuid"]),
            self.ligne(self.amoxicilline, amox, 3, derogation["uuid"]),
            self.ligne(self.amoxicilline, amox, 5),
            self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 4),
        ], delivrances=[ordonnance, derogation])
        commande.date_order = "2026-11-30 02:30:00"  # lundi, 9 h 30 à Phnom Penh
        self.env.flush_all()
        Rapport = self.env["report.pos.order"]
        domaine = [("order_id", "=", commande.id)]
        modes = dict(Rapport._read_group(domaine + [("chantrea_antibiotique", "=", True)],
                                         ["chantrea_mode_delivrance"], ["product_qty:sum"]))
        self.assertEqual(modes, {"ordonnance": 2, "derogation": 3, "sans": 5})
        classes = dict(Rapport._read_group(domaine, ["chantrea_classe_id"], ["product_qty:sum"]))
        self.assertEqual(classes[self.amoxicilline.chantrea_classe_id], 10)
        lignes = Rapport.search(domaine)
        self.assertEqual(set(lignes.mapped("chantrea_heure")), {"09"})
        self.assertEqual(set(lignes.mapped("chantrea_jour")), {"1"})
        self.assertEqual(set(lignes.filtered(lambda l: l.product_id == self.paracetamol).mapped("chantrea_mode_delivrance")),
                         {"sans"})
        for xmlid in ("action_ventes_medicaments", "action_heures_affluence"):
            action = self.env.ref(f"chantrea_pharmacie_registres.{xmlid}")
            self.assertTrue(Rapport.search_count(safe_eval(action.domain) + domaine))

    def test_valeur_du_stock_par_pharmacie(self):
        self.amoxicilline.standard_price = 0.06
        action = self.env.ref("chantrea_pharmacie_registres.action_valeur_stock")
        Valeur = self.env[action.res_model]
        domaine = safe_eval(action.domain) + [("product_id", "=", self.amoxicilline.id)]
        groupes = {pharmacie: (quantite, valeur) for pharmacie, quantite, valeur in Valeur._read_group(
            domaine, ["pharmacie_id"], ["quantite:sum", "valeur:sum"])}
        self.assertEqual(set(groupes), {self.pp})
        quantite, valeur = groupes[self.pp]
        self.assertEqual(quantite, 180)
        # Même valeur que le calcul d'Odoo (quant par quant), en une requête (lot 16).
        quants = self.env["stock.quant"].search([("product_id", "=", self.amoxicilline.id),
                                                 ("chantrea_pharmacie_id", "=", self.pp.id),
                                                 ("location_id.usage", "=", "internal")])
        self.assertAlmostEqual(valeur, sum(quants.mapped("value")), places=2)

    def test_tableau_de_bord(self):
        self.ouvrir_session()
        self.pp.invalidate_recordset()
        self.assertEqual(self.pp.nb_sessions_ouvertes, 1)
        self.assertEqual(self.pp.nb_lots_perimes, 3)
        self.assertEqual(self.pp.nb_lots_bientot_perimes, 3)
        self.assertEqual(self.sr.nb_lots_perimes, 0)
        vue = self.env.ref("chantrea_pharmacie_registres.pharmacie_view_kanban")
        self.assertIn("nb_lots_perimes", vue.arch)
