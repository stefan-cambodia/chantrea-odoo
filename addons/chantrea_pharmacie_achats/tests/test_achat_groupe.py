"""Lot 15 : achat groupé pour plusieurs pharmacies (D76)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import AchatsCase


@tagged("post_install", "-at_install", "chantrea")
class TestAchatGroupe(AchatsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere.write({"chantrea_reappro_delai": 7, "chantrea_reappro_couverture": 30})
        modele = cls.medicament.product_tmpl_id
        # Tarif du grossiste A à la boîte de 30 : 15 $ ; 12 $ à partir de 4 boîtes.
        cls.env["product.supplierinfo"].create([
            {"partner_id": cls.grossiste_a.id, "product_tmpl_id": modele.id, "min_qty": 1, "price": 15.0,
             "product_uom_id": cls.boite.id},
            {"partner_id": cls.grossiste_a.id, "product_tmpl_id": modele.id, "min_qty": 4, "price": 12.0,
             "product_uom_id": cls.boite.id},
        ])
        # Phnom Penh : 70 en stock, 60 vendus (2 par jour) ; Siem Reap : 20 en stock, 18 vendus (0,6 par jour).
        cls.stock(cls.pp, "PP-INI", 70)
        cls.stock(cls.sr, "SR-INI", 20)
        cls.vente(cls.pp, 60)
        cls.vente(cls.sr, 18)

    @classmethod
    def stock(cls, pharmacie, lot, quantite):
        lot = cls.env["stock.lot"].create({"name": lot, "product_id": cls.medicament.id,
                                           "expiration_date": fields.Datetime.now() + timedelta(days=500)})
        cls.env["stock.quant"]._update_available_quantity(cls.medicament, pharmacie.warehouse_id.lot_stock_id,
                                                          quantite, lot_id=lot)

    @classmethod
    def vente(cls, pharmacie, quantite):
        mouvement = cls.env["stock.move"].with_company(pharmacie.company_id).create({
            "product_id": cls.medicament.id, "product_uom": cls.medicament.uom_id.id, "product_uom_qty": quantite,
            "location_id": pharmacie.warehouse_id.lot_stock_id.id, "company_id": pharmacie.company_id.id,
            "location_dest_id": cls.env.ref("stock.stock_location_customers").id})
        mouvement._action_confirm()
        mouvement._action_assign()
        mouvement.picked = True
        mouvement._action_done()

    def achat(self, livraison="repartie"):
        manager = self.en_tant_que(self.manager)
        achat = manager["chantrea.achat.groupe"].create({
            "partner_id": self.grossiste_a.id, "livraison": livraison, "pharmacie_ids": [(6, 0, (self.pp | self.sr).ids)],
            "pharmacie_reception_id": self.pp.id if livraison == "repartie" else False})
        self.env.flush_all()
        self.env.invalidate_all()
        achat.action_remplir()
        return achat

    def recevoir(self, commande, lots):
        """Valide la réception en attente de la commande avec des lots (nom, quantité, jours avant péremption)."""
        reception = commande.picking_ids.filtered(lambda p: p.state not in ("done", "cancel"))
        mouvement = reception.move_ids
        mouvement.move_line_ids.unlink()
        self.env["stock.move.line"].create([{
            "move_id": mouvement.id, "picking_id": reception.id, "product_id": self.medicament.id,
            "product_uom_id": self.medicament.uom_id.id, "quantity": quantite, "lot_name": nom,
            "expiration_date": fields.Datetime.now() + timedelta(days=jours),
            "location_id": mouvement.location_id.id, "location_dest_id": mouvement.location_dest_id.id,
        } for nom, quantite, jours in lots])
        mouvement.picked = True
        reception.with_context(skip_backorder=True).button_validate()
        self.assertEqual(reception.state, "done")
        return reception

    def test_besoins_de_chaque_pharmacie(self):
        achat = self.achat()
        lignes = {l.pharmacie_id: l for l in achat.ligne_ids}
        # Phnom Penh : maximum 2 × 37 = 74, stock 10 → 64, arrondi à 3 boîtes ; Siem Reap : 22,2 − 2 → 21 → 1 boîte.
        self.assertEqual((lignes[self.pp].besoin, lignes[self.pp].quantite), (90, 90))
        self.assertEqual((lignes[self.sr].besoin, lignes[self.sr].quantite), (30, 30))
        # Prix pour le total (4 boîtes) : 12 $ la boîte, 0,40 $ le comprimé.
        self.assertAlmostEqual(lignes[self.pp].prix_unite, 0.4)
        self.assertAlmostEqual(achat.montant, 48.0)
        # Une quantité changée à la main reste ; le besoin est mis à jour.
        lignes[self.pp].quantite = 120
        achat.action_remplir()
        self.assertEqual((lignes[self.pp].besoin, lignes[self.pp].quantite), (90, 120))
        self.assertEqual(len(achat.ligne_ids), 2)

    def test_reservee_aux_managers(self):
        with self.assertRaises(AccessError):
            self.en_tant_que(self.pharmacien_pp)["chantrea.achat.groupe"].create({"partner_id": self.grossiste_a.id})
        achat = self.achat()
        # Le pharmacien de Phnom Penh voit l'achat, sans pouvoir le commander.
        lu = self.en_tant_que(self.pharmacien_pp)["chantrea.achat.groupe"].browse(achat.id)
        self.assertEqual(lu.name, achat.name)
        with self.assertRaises(AccessError):
            lu.action_creer_commandes()

    def test_une_pharmacie_recoit_et_repartit(self):
        achat = self.achat()
        achat.action_creer_commandes()
        commande = achat.commande_ids
        self.assertEqual(len(commande), 1)
        self.assertEqual(commande.company_id, self.pp.company_id)
        self.assertEqual((commande.order_line.product_qty, commande.order_line.product_uom_id), (4, self.boite))
        self.assertAlmostEqual(commande.order_line.price_unit, 12.0)
        achat.action_confirmer_commandes()
        self.assertEqual(commande.state, "purchase")
        # 3 boîtes sur 4 : Siem Reap a droit à 30 × 90 / 120 = 22,5 → 22, le reste reste à Phnom Penh.
        self.recevoir(commande, [("AML-LOIN", 60, 400), ("AML-PROCHE", 30, 200)])
        lignes = {l.pharmacie_id: l for l in achat.ligne_ids}
        self.assertEqual((lignes[self.sr].quantite_recue, lignes[self.pp].quantite_recue), (22, 68))
        sortie = achat.transfert_ids.filtered(lambda t: t.picking_type_id.warehouse_id == self.pp.warehouse_id)
        self.assertEqual(len(sortie), 1)
        self.assertEqual([(ml.lot_id.name, ml.quantity) for ml in sortie.move_line_ids], [("AML-PROCHE", 22)])
        arrivee = sortie.move_ids.move_dest_ids
        self.assertEqual(arrivee.company_id, self.sr.company_id)
        self.assertAlmostEqual(arrivee.chantrea_prix_achat, 0.4)
        self.assertEqual(achat.state, "ordered")
        # La dernière boîte complète les parts.
        self.recevoir(commande, [("AML-DERNIER", 30, 400)])
        self.assertEqual((lignes[self.sr].quantite_recue, lignes[self.pp].quantite_recue), (30, 90))
        self.assertEqual(achat.state, "done")
        # Le transfert part de Phnom Penh et arrive à Siem Reap au prix d'achat.
        sorties = achat.transfert_ids.filtered(lambda t: t.picking_type_id.warehouse_id == self.pp.warehouse_id)
        self.assertEqual(len(sorties), 2)
        sortie.button_validate()
        entree = sortie.move_ids.move_dest_ids.picking_id
        entree.move_ids.picked = True
        entree.button_validate()
        self.assertEqual(entree.state, "done")
        self.assertAlmostEqual(entree.move_ids.value, 22 * 0.4)

    def test_une_commande_par_pharmacie(self):
        achat = self.achat("par_pharmacie")
        achat.action_creer_commandes()
        commandes = {c.company_id: c for c in achat.commande_ids}
        self.assertEqual(set(commandes), {self.pp.company_id, self.sr.company_id})
        # Chacune au prix obtenu sur le total (4 boîtes), même Siem Reap qui n'en prend qu'une.
        self.assertEqual(commandes[self.sr.company_id].order_line.product_qty, 1)
        self.assertAlmostEqual(commandes[self.sr.company_id].order_line.price_unit, 12.0)
        self.assertEqual(commandes[self.pp.company_id].picking_type_id, self.pp.warehouse_id.in_type_id)
        achat.action_confirmer_commandes()
        self.recevoir(commandes[self.sr.company_id], [("AML-SR", 30, 400)])
        lignes = {l.pharmacie_id: l for l in achat.ligne_ids}
        self.assertEqual(lignes[self.sr].quantite_recue, 30)
        self.assertFalse(achat.transfert_ids)
        self.assertEqual(achat.state, "ordered")
        self.recevoir(commandes[self.pp.company_id], [("AML-PP", 90, 400)])
        self.assertEqual(achat.state, "done")

    def test_marge_faible_acceptee_sur_l_achat(self):
        self.mere.chantrea_achat_marge_min = 70.0  # 0,40 $ pour 1 $ : 60 % de marge
        achat = self.achat()
        self.assertTrue(achat.alerte_marge)
        achat.action_creer_commandes()
        with self.assertRaisesRegex(UserError, "I accept the prices"):
            achat.action_confirmer_commandes()
        achat.prix_acceptes = True
        achat.action_confirmer_commandes()
        self.assertEqual(achat.commande_ids.state, "purchase")
        self.assertEqual(achat.commande_ids.chantrea_prix_acceptes_par, self.manager)
