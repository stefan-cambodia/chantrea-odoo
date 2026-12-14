"""Lot 26 : équilibrage du stock entre pharmacies (D124 à D127)."""
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


class EquilibrageCase(VenteCaisseCase):
    """Deux pharmacies reliées et les outils des tests de l'équilibrage (repris par l'audit du lot 31)."""

    def setUp(self):
        super().setUp()
        self.sr.approvisionnee_par_ids = self.pp  # Siem Reap peut recevoir de Phnom Penh
        for produit in (self.paracetamol, self.amoxicilline, self.diazepam):
            produit.with_company(self.pp.company_id).standard_price = 0.5
        self.Equilibrage = self.env["chantrea.equilibrage"]

    # ------------------------------------------------------------------
    # Outils
    # ------------------------------------------------------------------
    def historique(self, produit, quantite, pharmacie, jours=5):
        """Ventes d'il y a quelques jours (dans les 30 jours de la moyenne) : une vraie vente de la caisse de
        Phnom Penh, dont le mouvement est redaté et, au besoin, déplacé dans l'autre pharmacie."""
        commande = self.commande([self.ligne(produit, self.lots[(produit, "LOIN")], 1)])
        mouvement = commande.picking_ids.move_ids
        self.env.flush_all()
        self.env.cr.execute(
            "UPDATE stock_move SET product_uom_qty = %s, product_qty = %s, location_id = %s, "
            "date = (now() AT TIME ZONE 'UTC') - %s * interval '1 day' WHERE id = %s",
            [quantite, quantite, pharmacie.warehouse_id.lot_stock_id.id, jours, mouvement.id])
        self.env.invalidate_all()

    def stock(self, produit, pharmacie, quantite, lot=None):
        self.env["stock.quant"]._update_available_quantity(
            produit, pharmacie.warehouse_id.lot_stock_id, quantite, lot_id=lot)

    def recalculer(self):
        self.env.flush_all()
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        return self.Equilibrage._chantrea_recalculer()

    def proposition(self):
        return self.Equilibrage.search([("source_id", "=", self.pp.id), ("destination_id", "=", self.sr.id),
                                        ("state", "=", "proposee")])

    def faire(self, transferts):
        """Sortie chez la source puis réception chez la destination, comme les pharmaciens."""
        for picking in transferts.sorted(lambda p: p.company_id != self.pp.company_id):
            picking = picking.with_context(allowed_company_ids=picking.company_id.ids)
            picking.action_assign()
            picking.move_ids.picked = True
            picking.button_validate()

    def vendre_a_siem_reap(self, produit, lot, quantite):
        stock, client = self.sr.warehouse_id.lot_stock_id, self.env.ref("stock.stock_location_customers")
        mouvement = self.env["stock.move"].with_company(self.sr.company_id).create({
            "product_id": produit.id, "product_uom_qty": quantite, "product_uom": produit.uom_id.id,
            "location_id": stock.id, "location_dest_id": client.id, "company_id": self.sr.company_id.id})
        mouvement._action_confirm()
        mouvement.move_line_ids.unlink()
        self.env["stock.move.line"].create({
            "move_id": mouvement.id, "product_id": produit.id, "product_uom_id": produit.uom_id.id,
            "lot_id": lot.id, "quantity": quantite, "location_id": stock.id, "location_dest_id": client.id})
        mouvement.picked = True
        mouvement._action_done()

    def amoxicilline_a_equilibrer(self):
        """Phnom Penh vend 1 amoxicilline par jour et en a 128 vendables (PROCHE 30 à 20 jours, LOIN 98 : les
        deux ventes de la caisse qui servent à l'historique) ; Siem Reap en vend 2 par jour sans stock : à commander."""
        self.historique(self.amoxicilline, 30, self.pp)
        self.historique(self.amoxicilline, 60, self.sr)


@tagged("post_install", "-at_install", "chantrea")
class TestEquilibrage(EquilibrageCase):

    # ------------------------------------------------------------------
    # Propositions (D124, D126)
    # ------------------------------------------------------------------
    def test_peremption_puis_surstock(self):
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        proposition = self.proposition()
        self.assertEqual(len(proposition), 1, "une proposition par paire de pharmacies")
        lignes = {l.motif: l for l in proposition.ligne_ids}
        # PROCHE : 30 en stock, 20 vendus avant la péremption ici → 10 perdus ; Siem Reap en vendra 40 d'ici là.
        self.assertEqual(lignes["peremption"].lot_id, self.lots[(self.amoxicilline, "PROCHE")])
        self.assertEqual(lignes["peremption"].quantite, 10)
        # Besoin de Siem Reap : 2 par jour × (7 jours de délai + 30 jours à garder) = 74, dont 10 déjà envoyés ;
        # Phnom Penh garde 30 jours de ventes : 128 − 30 − 10 = 88 disponibles.
        self.assertEqual(lignes["surstock"].quantite, 64)
        self.assertFalse(lignes["surstock"].lot_id)
        self.assertAlmostEqual(proposition.valeur, 74 * 0.5)
        # Recalcul : la proposition est refaite, jamais en double.
        self.recalculer()
        self.assertEqual(len(self.proposition()), 1)

    def test_stock_dormant_vers_une_pharmacie_qui_vend(self):
        thermometre = self.env["product.product"].create({
            "name": "Thermometer (test)", "is_storable": True, "standard_price": 2.0})
        thermometre.with_company(self.pp.company_id).standard_price = 2.0
        self.stock(thermometre, self.pp, 20)  # jamais vendu à Phnom Penh
        self.stock(thermometre, self.sr, 10)
        mouvement = self.env["stock.move"].with_company(self.sr.company_id).create({
            "product_id": thermometre.id, "product_uom_qty": 30, "product_uom": thermometre.uom_id.id,
            "location_id": self.sr.warehouse_id.lot_stock_id.id,
            "location_dest_id": self.env.ref("stock.stock_location_customers").id,
            "company_id": self.sr.company_id.id})
        mouvement._action_confirm()
        mouvement.quantity = 30
        mouvement.picked = True
        mouvement._action_done()  # Siem Reap : 30 vendus en 30 jours, stock 10 − 30 (négatif accepté)
        self.stock(thermometre, self.sr, 30)  # stock remis à 10 : pas « à commander » (10 ≥ 7 jours)
        self.recalculer()
        ligne = self.proposition().ligne_ids.filtered(lambda l: l.product_id == thermometre)
        self.assertEqual(ligne.motif, "dormant")
        # 1 par jour × 37 jours − 10 en stock = 27, mais Phnom Penh n'en a que 20.
        self.assertEqual(ligne.quantite, 20)

    def test_garde_fous(self):
        self.amoxicilline_a_equilibrer()
        self.historique(self.diazepam, 60, self.sr)
        # Pharmacies non reliées : rien.
        self.sr.approvisionnee_par_ids = False
        self.recalculer()
        self.assertFalse(self.Equilibrage.search([]))
        self.sr.approvisionnee_par_ids = self.pp
        self.recalculer()
        self.assertNotIn(self.diazepam, self.proposition().ligne_ids.product_id, "stupéfiants jamais proposés")
        # Sous le seuil de valeur (réglage de la société mère, recopié sur les branches) : rien.
        self.pp.company_id.root_id.chantrea_equilibrage_seuil = 1000
        self.recalculer()
        self.assertFalse(self.proposition())
        # Garder plus de jours à la source : moins de surstock (19 $ en tout : seuil abaissé à 5 $).
        self.pp.company_id.root_id.write({"chantrea_equilibrage_seuil": 5, "chantrea_equilibrage_garde": 90})
        self.recalculer()
        self.assertEqual(self.proposition().ligne_ids.filtered(lambda l: l.motif == "surstock").quantite,
                         128 - 90 - 10)

    def test_refus_motive_et_pas_repropose(self):
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        proposition = self.proposition().with_env(self.en_tant_que(self.manager))
        with self.assertRaises(UserError):
            proposition.action_refuser()  # motif exigé
        proposition.motif_refus = "Road closed this week"
        proposition.action_refuser()
        self.assertEqual(proposition.state, "refusee")
        self.recalculer()
        self.assertFalse(self.proposition(), "refusée : pas reproposée avant 30 jours")

    # ------------------------------------------------------------------
    # Validation par un manager (D125), transfert et gains (D127)
    # ------------------------------------------------------------------
    def test_lots_mis_de_cote_pas_envoyes(self):
        """Lot 34 (D150) : 25 boîtes du lot PROCHE mises de côté pour une commande à distance prête ne partent pas
        avec le transfert ; le lot périmé non plus."""
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        proposition = self.proposition()
        proche = self.lots[(self.amoxicilline, "PROCHE")]
        self.env["chantrea.stock.reserve"]._reserver(proposition, self.pp, [(self.amoxicilline, proche, 25)])
        du_manager = proposition.with_env(self.en_tant_que(self.manager))
        du_manager.ligne_ids.filtered(lambda l: l.motif == "surstock").quantite = 40
        du_manager.action_valider()
        sortie = proposition.picking_ids.filtered(lambda p: p.company_id == self.pp.company_id)
        lots = {}
        for ligne in sortie.move_line_ids:
            lots[ligne.lot_id.name] = lots.get(ligne.lot_id.name, 0) + ligne.quantity
        self.assertEqual(lots.get(proche.name), 5, lots)
        self.assertNotIn("PERIME", " ".join(lots), lots)
        self.assertEqual(sum(lots.values()), 50)

    def test_validation_transfert_et_gains(self):
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        proposition = self.proposition()
        # Le pharmacien de Phnom Penh seulement ne voit pas la proposition (stock et ventes de Siem Reap, R6, audit
        # du lot 31) ; il ne la valide pas et n'en change pas les quantités.
        du_pharmacien = proposition.with_env(self.en_tant_que(self.pharmacien_pp))
        self.assertFalse(self.Equilibrage.with_env(du_pharmacien.env).search([("id", "=", proposition.id)]))
        with self.assertRaises(AccessError):
            du_pharmacien.action_valider()
        with self.assertRaises(AccessError):
            proposition.ligne_ids[0].with_env(du_pharmacien.env).quantite = 1
        with self.assertRaises(AccessError):
            self.env(user=self.caissier_pp)["chantrea.equilibrage"].search([])
        # Le manager réduit le surstock à 40 puis valide.
        du_manager = proposition.with_env(self.en_tant_que(self.manager))
        du_manager.ligne_ids.filtered(lambda l: l.motif == "surstock").quantite = 40
        du_manager.action_valider()
        self.assertEqual(proposition.state, "validee")
        self.assertEqual(proposition.validee_par_id, self.manager)
        sortie = proposition.picking_ids.filtered(lambda p: p.company_id == self.pp.company_id)
        reception = proposition.picking_ids - sortie
        self.assertTrue(sortie and reception)
        self.assertEqual(sortie.activity_ids.user_id, self.pharmacien_pp, "le pharmacien responsable prépare l'envoi")
        lots = {}
        for ligne in sortie.move_line_ids:
            lots[ligne.lot_id] = lots.get(ligne.lot_id, 0) + ligne.quantity
        self.assertEqual(lots[self.lots[(self.amoxicilline, "PROCHE")]], 30,
                         "les 10 à risque, puis le reste en FEFO (PROCHE d'abord)")
        self.assertEqual(sum(lots.values()), 50)
        self.recalculer()
        self.assertFalse(self.proposition(), "transfert en route : pas reproposé")
        # Envoi et réception : achats évités ; puis 4 boîtes du lot sauvé vendues à Siem Reap.
        self.faire(proposition.picking_ids)
        self.assertEqual(proposition.state, "recue")
        self.assertAlmostEqual(proposition.achat_evite, 40 * 0.5)
        self.assertEqual(proposition.perte_evitee, 0)
        self.vendre_a_siem_reap(self.amoxicilline, self.lots[(self.amoxicilline, "PROCHE")], 4)
        proposition._chantrea_suivre()
        self.assertAlmostEqual(proposition.perte_evitee, 4 * 0.5)
        gains = self.env["chantrea.equilibrage.ligne"].search([("equilibrage_id", "=", proposition.id)])
        self.assertAlmostEqual(sum(gains.mapped("gain")), 22.0)

    def test_quantite_d_un_lot_a_risque_bornee(self):
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        ligne = self.proposition().ligne_ids.filtered("lot_id").with_env(self.en_tant_que(self.manager))
        with self.assertRaises(UserError):
            ligne.quantite = 11
        ligne.quantite = 0  # pas envoyé
        self.assertEqual(ligne.valeur, 0)

    def test_manager_d_une_seule_pharmacie(self):
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        from odoo.tests import new_test_user
        manager_pp = new_test_user(self.env, login="manager_pp", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        with self.assertRaises(AccessError):
            self.proposition().with_env(self.en_tant_que(manager_pp)).action_valider()

    def test_champs_tenus_par_l_application(self):
        """Audit du lot 16 : ni l'état, ni les pharmacies, ni le coût ne s'écrivent à la main, même par un manager."""
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        proposition = self.proposition().with_env(self.en_tant_que(self.manager))
        self.assertTrue(proposition.peut_decider)
        for valeurs in ({"state": "recue"}, {"destination_id": self.pp.id}, {"validee_par_id": self.manager.id}):
            with self.assertRaises(AccessError):
                proposition.write(valeurs)
        with self.assertRaises(AccessError):
            proposition.ligne_ids[0].cout = 0.01
        with self.assertRaises(AccessError):
            proposition.with_env(self.en_tant_que(self.pharmacien_pp)).motif_refus = "No"
        # Quantité changée depuis le formulaire (commande sur les lignes) : acceptée avant la validation.
        ligne = proposition.ligne_ids.filtered(lambda l: l.motif == "surstock")
        proposition.write({"ligne_ids": [(1, ligne.id, {"quantite": 5})]})
        self.assertEqual(ligne.quantite, 5)
