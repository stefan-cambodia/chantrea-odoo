"""Lot 26 (D124) : sur une demande de prix, un transfert depuis une autre pharmacie plutôt qu'un achat."""
from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import AchatsCase


@tagged("post_install", "-at_install", "chantrea")
class TestTransfertPlutotQuAchat(AchatsCase):

    def setUp(self):
        super().setUp()
        self.medicament.with_company(self.pp.company_id).standard_price = 0.4
        self.medicament.with_company(self.sr.company_id).standard_price = 0.4

    def stock(self, pharmacie, quantite):
        self.env["stock.quant"]._update_available_quantity(self.medicament, pharmacie.warehouse_id.lot_stock_id,
                                                           quantite)

    def test_pharmacien_demande_le_manager_valide(self):
        # Siem Reap a 200 comprimés jamais vendus (dormants) ; Phnom Penh, reliée, en demande 10 boîtes de 30.
        self.pp.approvisionnee_par_ids = self.sr
        self.stock(self.sr, 200)
        commande = self.commande(self.grossiste_a, [(self.medicament, 10, 12.0, self.boite)],
                                 utilisateur=self.pharmacien_pp)
        ligne = commande.order_line
        self.assertEqual(ligne.chantrea_transfert_source_id, self.sr)
        self.assertEqual(ligne.chantrea_transfert_quantite, 200)
        self.assertTrue(commande.chantrea_transfert_possible)
        action = commande.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_transferer()
        # Le pharmacien de Phnom Penh ne voit pas la proposition (stock et ventes de Siem Reap, R6) : la demande de
        # prix se recharge, réduite.
        self.assertEqual(action["tag"], "soft_reload")
        proposition = commande.chantrea_equilibrage_ids
        self.assertEqual((proposition.source_id, proposition.destination_id), (self.sr, self.pp))
        self.assertEqual(proposition.state, "proposee", "le pharmacien demande, un manager valide")
        self.assertEqual(proposition.origine, "achat")
        self.assertEqual(proposition.ligne_ids.motif, "achat")
        self.assertEqual(proposition.ligne_ids.quantite, 200)
        # 300 comprimés demandés, 200 viendront de Siem Reap : reste 100, soit 3,33 boîtes.
        self.assertAlmostEqual(ligne.product_qty, 100 / 30, places=2)
        self.assertEqual(commande.chantrea_equilibrage_ids, proposition)
        # Le calcul du matin ne la supprime pas ; un refus prévient la demande de prix.
        self.env["chantrea.equilibrage"]._chantrea_recalculer()
        self.assertTrue(proposition.exists())
        proposition = proposition.with_env(self.en_tant_que(self.manager))
        proposition.motif_refus = "Siem Reap keeps it for the season"
        proposition.action_refuser()
        self.assertIn("must be bought again", commande.message_ids[0].body)

    def test_manager_valide_aussitot(self):
        self.sr.approvisionnee_par_ids = self.pp
        self.stock(self.pp, 50)
        commande = self.commande(self.grossiste_a, [(self.medicament, 20, 0.5, None)], pharmacie=self.sr,
                                 utilisateur=self.manager)
        action = commande.with_env(self.en_tant_que(self.manager)).action_chantrea_transferer()
        proposition = self.env["chantrea.equilibrage"].browse(action["domain"][0][2])
        self.assertEqual(proposition.state, "validee")
        self.assertTrue(proposition.picking_ids)
        self.assertFalse(commande.order_line, "20 demandés, 20 transférés : plus rien à acheter")
        # Déjà promis : la pharmacie source n'est plus proposée pour plus que ce qui lui reste.
        autre = self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)], pharmacie=self.sr)
        self.assertEqual(autre.order_line.chantrea_transfert_quantite, 30)

    def test_pas_de_transfert_sans_pharmacie_reliee(self):
        self.stock(self.sr, 200)
        commande = self.commande(self.grossiste_a, [(self.medicament, 10, 0.5, None)])
        self.assertFalse(commande.chantrea_transfert_possible)
        with self.assertRaises(UserError):
            commande.action_chantrea_transferer()
