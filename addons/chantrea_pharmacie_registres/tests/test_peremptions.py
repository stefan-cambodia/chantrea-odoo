"""Rappels de péremption (seuils, une fois par lot), vues, quarantaine manuelle et automatique."""
from datetime import timedelta

from odoo import fields
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestPeremptions(CaissePharmacieCase):

    def activites(self, lot):
        return self.env["mail.activity"].search([("res_model", "=", "stock.lot"), ("res_id", "=", lot.id)])

    def quants(self, lot, pharmacie=None):
        quants = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id.usage", "=", "internal"),
                                                 ("chantrea_pharmacie_id", "=", (pharmacie or self.pp).id)])
        self.assertFalse(quants.filtered(lambda q: q.quantity < 0), [(q.location_id.name, q.quantity) for q in quants])
        return quants.filtered("quantity")

    def test_rappels_aux_seuils_une_seule_fois(self):
        Pharmacie = self.env["chantrea.pharmacie"]
        Pharmacie._cron_peremptions()
        proche = self.lots[(self.paracetamol, "PROCHE")]  # 20 jours : sous le second seuil (30)
        perime = self.lots[(self.paracetamol, "PERIME")]
        loin = self.lots[(self.paracetamol, "LOIN")]
        self.assertEqual(len(self.activites(proche)), 1)
        self.assertEqual(self.activites(proche).user_id, self.pharmacien_pp, "pharmacien responsable")
        self.assertIn("Expired", self.activites(perime).summary)
        self.assertFalse(self.activites(loin))
        Pharmacie._cron_peremptions()
        self.assertEqual(len(self.activites(proche)), 1, "pas de second rappel au même seuil")

    def test_seuils_reglables(self):
        self.env.company.root_id.write({"chantrea_peremption_seuil_1": 500, "chantrea_peremption_seuil_2": 0})
        self.env["chantrea.pharmacie"]._cron_peremptions()
        self.assertTrue(self.activites(self.lots[(self.paracetamol, "LOIN")]), "400 jours < 500")

    def test_vues_et_compteurs(self):
        proches = self.env["stock.quant"].search(self.env["stock.quant"]._chantrea_action_peremption("proches")["domain"])
        perimes = self.env["stock.quant"].search(self.env["stock.quant"]._chantrea_action_peremption("perimes")["domain"])
        self.assertIn(self.lots[(self.amoxicilline, "PROCHE")], proches.lot_id)
        self.assertNotIn(self.lots[(self.amoxicilline, "LOIN")], proches.lot_id)
        self.assertIn(self.lots[(self.amoxicilline, "PERIME")], perimes.lot_id)
        self.assertEqual(self.pp.nb_lots_perimes, 3)
        self.assertEqual(self.pp.nb_lots_bientot_perimes, 3)
        self.assertEqual(perimes[:1].chantrea_jours_restants, -5)

    def test_mise_en_quarantaine(self):
        perime = self.lots[(self.diazepam, "PERIME")]
        transfert = self.quants(perime).action_chantrea_quarantaine()
        self.assertEqual(transfert.state, "done")
        quant = self.quants(perime)
        self.assertEqual(quant.location_id, self.pp.quarantaine_location_id)
        self.assertTrue(quant.chantrea_en_quarantaine)
        self.assertEqual(quant.quantity, 50)
        self.pp.invalidate_recordset(["nb_lots_perimes"])
        self.assertEqual(self.pp.nb_lots_perimes, 2, "le lot en quarantaine n'est plus compté")

    def test_quarantaine_automatique(self):
        self.env.company.root_id.chantrea_quarantaine_auto = True
        self.env["chantrea.pharmacie"]._cron_peremptions()
        for produit in (self.paracetamol, self.amoxicilline, self.diazepam):
            self.assertEqual(self.quants(self.lots[(produit, "PERIME")]).location_id, self.pp.quarantaine_location_id)
            self.assertNotEqual(self.quants(self.lots[(produit, "PROCHE")]).location_id,
                                self.pp.quarantaine_location_id, "seulement les lots périmés")

    def test_rappels_lances_par_un_manager(self):
        """« Exécuter manuellement » par un manager (et non par la tâche planifiée)."""
        manager = self.env["chantrea.pharmacie"].with_user(self.manager).with_context(
            allowed_company_ids=self.manager.company_ids.ids)
        manager._cron_peremptions()
        self.assertTrue(self.activites(self.lots[(self.paracetamol, "PROCHE")]))
