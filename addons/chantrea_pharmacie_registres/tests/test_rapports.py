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

    def test_valeur_du_stock_par_pharmacie(self):
        self.amoxicilline.standard_price = 0.06
        action = self.env.ref("chantrea_pharmacie_registres.action_valeur_stock")
        Quant = self.env["stock.quant"]
        domaine = safe_eval(action.domain)
        groupes = dict(Quant._read_group(domaine + [("product_id", "=", self.amoxicilline.id)],
                                         ["chantrea_pharmacie_id"], ["quantity:sum"]))
        self.assertEqual(groupes, {self.pp: 180})

    def test_tableau_de_bord(self):
        self.ouvrir_session()
        self.pp.invalidate_recordset()
        self.assertEqual(self.pp.nb_sessions_ouvertes, 1)
        self.assertEqual(self.pp.nb_lots_perimes, 3)
        self.assertEqual(self.pp.nb_lots_bientot_perimes, 3)
        self.assertEqual(self.sr.nb_lots_perimes, 0)
        vue = self.env.ref("chantrea_pharmacie_registres.pharmacie_view_kanban")
        self.assertIn("nb_lots_perimes", vue.arch)
