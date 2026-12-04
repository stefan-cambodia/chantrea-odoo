"""Lot 11 : dépôts en banque et espèces à déposer (D62)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestDepotBanque(VenteCaisseCase):

    def test_especes_a_deposer_et_depot(self):
        self.mere.write({"chantrea_depots_depuis": fields.Date.today() - timedelta(days=1), "chantrea_depot_seuil": 10})
        # Session clôturée : 120 $ et 50 000 ៛ comptés, fond de 20 $ et 10 000 ៛.
        self.session.sudo().write({
            "state": "closed", "stop_at": fields.Datetime.now(), "chantrea_comptage_fait": True,
            "chantrea_fond_usd": 20, "chantrea_fond_khr": 10000, "chantrea_compte_usd": 120, "chantrea_compte_khr": 50000})
        self.assertEqual((self.pp.a_deposer_usd, self.pp.a_deposer_khr), (100, 40000))
        taux = self.caisse.chantrea_taux_caisse
        self.assertAlmostEqual(self.pp.a_deposer_valeur, 100 + (40000 / taux if taux else 0), places=2)
        # Rappel au pharmacien responsable au-delà du seuil, une seule fois.
        Pharmacie = self.env["chantrea.pharmacie"]
        Pharmacie._cron_rappel_depots()
        Pharmacie._cron_rappel_depots()
        rappels = self.pp.activity_ids.filtered(lambda a: "deposit" in (a.summary or ""))
        self.assertEqual((len(rappels), rappels.user_id), (1, self.pharmacien_pp))
        # Dépôt par la pharmacienne : bordereau obligatoire, numéroté à la validation.
        Depot = self.en_tant_que(self.pharmacien_pp)["chantrea.depot.banque"]
        depot = Depot.create({"pharmacie_id": self.pp.id, "montant_usd": 50, "montant_khr": 40000, "banque": "ABA"})
        with self.assertRaisesRegex(UserError, "deposit slip"):
            depot.action_valider()
        depot.reference = "ABA-123456"
        depot.action_valider()
        self.assertTrue(depot.name.startswith(f"DEP/TPP/{fields.Date.today().year}/"))
        self.pp.invalidate_recordset(["a_deposer_usd", "a_deposer_khr"])
        self.assertEqual((self.pp.a_deposer_usd, self.pp.a_deposer_khr), (50, 0))
        with self.assertRaisesRegex(UserError, "cannot be cancelled"):
            depot.action_annuler()
        # Le caissier n'a pas accès aux dépôts.
        with self.assertRaises(AccessError):
            self.en_tant_que(self.caissier_pp)["chantrea.depot.banque"].search([])
