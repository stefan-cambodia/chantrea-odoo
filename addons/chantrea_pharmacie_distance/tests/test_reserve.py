"""Lot 34 (D150) : lots d'une commande à distance prête mis de côté jusqu'à la vente ou l'annulation ; la caisse
ne les propose plus aux autres ventes, la couverture du stock les déduit ; vente au comptoir qui en prend un
(caisse hors ligne) : à vérifier, commande avertie."""
from odoo.tests import tagged

from .test_distance import DistanceCase


@tagged("post_install", "-at_install", "chantrea")
class TestStockMisDeCote(DistanceCase):

    def lots_caisse(self, produit):
        lots = self.env["pos.order.line"].with_user(self.caissier_pp).with_company(self.pp.company_id) \
            .get_existing_lots(self.pp.company_id.id, self.caisse.id, produit.id)
        return {lot["name"]: lot["product_qty"] for lot in lots}

    def test_mis_de_cote_puis_vendu(self):
        loin = self.lots[(self.paracetamol, "LOIN")]
        self.assertEqual(self.lots_caisse(self.paracetamol)[loin.name], 100)
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)  # 10 du lot LOIN
        reserve = self.env["chantrea.stock.reserve"].search([("res_id", "=", commande.id)])
        self.assertEqual((reserve.lot_id, reserve.quantite, reserve.origine), (loin, 10, commande.name))
        self.assertEqual(self.lots_caisse(self.paracetamol)[loin.name], 90, "plus proposé aux autres ventes")
        # Instantané hors ligne de la caisse : déduit aussi.
        donnees = self.env["stock.lot"].sudo()._load_pos_data_read(loin, self.caisse)
        self.assertEqual(donnees[0]["_chantrea_quantite"], 90)
        # Couverture du stock (chantrea_pharmacie_registres, installé avec le profil pharmacie) : moins la réserve.
        if "chantrea.couverture.stock" in self.env:
            self.env.flush_all()
            couverture = self.env["chantrea.couverture.stock"].search(
                [("pharmacie_id", "=", self.pp.id), ("product_id", "=", self.paracetamol.id)])
            self.assertEqual(couverture.stock_vendable, 130 - 10, "PROCHE 30 + LOIN 100, moins 10 mis de côté")
        # Préparée de nouveau : la réserve est remplacée, pas ajoutée.
        commande.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 4, "price_unit": 0.05,
                                         "lot": loin.name}], self.caisse.id)
        self.assertEqual(self.lots_caisse(self.paracetamol)[loin.name], 96)
        # Vendue à la remise : réserve libérée, aucun écart pour sa propre vente.
        ligne, _d = self.ligne(self.paracetamol, loin, quantite=4)
        ligne.update(price_unit=0.05, price_subtotal=0.2, price_subtotal_incl=0.2)
        vente = self.commande([(ligne, None)], chantrea_commande_distance=commande.id)
        self.assertEqual(vente.chantrea_commande_distance_id, commande)
        self.assertFalse(self.env["chantrea.stock.reserve"].search([("res_id", "=", commande.id)]))
        self.assertFalse(vente.chantrea_ecart_ids.filtered(lambda e: e.cause == "distance"), vente.chantrea_anomalie)

    def test_annulee_puis_vente_au_comptoir_hors_ligne(self):
        proche = self.lots[(self.paracetamol, "PROCHE")]  # 30 en stock
        commande = self.commande_saisie()
        commande.action_preparer()
        commande.chantrea_caisse_prete([{"product_id": self.paracetamol.id, "qty": 25, "price_unit": 0.05,
                                         "lot": proche.name}], self.caisse.id)
        self.assertEqual(self.lots_caisse(self.paracetamol).get(proche.name), 5)
        # Caisse restée hors ligne : 10 du lot vendus au comptoir, il n'en reste que 20 pour 25 mis de côté.
        vente = self.commande([self.ligne(self.paracetamol, proche, 10)])
        textes = vente.chantrea_ecart_ids.filtered(lambda e: e.cause == "distance").mapped("texte")
        self.assertEqual(len(textes), 1, textes)
        self.assertIn(commande.name, textes[0])
        self.assertTrue(vente.chantrea_a_verifier)
        self.assertIn(proche.name, commande.activity_ids.summary)
        # Assez de stock au-delà de la réserve : rien à signaler.
        loin = self.lots[(self.paracetamol, "LOIN")]
        self.assertFalse(self.commande([self.ligne(self.paracetamol, loin, 5)]).chantrea_ecart_ids)
        # Annulée : lots remis en vente.
        commande.action_annuler("Patient left")
        self.assertFalse(self.env["chantrea.stock.reserve"].search([("res_id", "=", commande.id)]))

    def test_reserve_ecrite_par_le_serveur_seulement(self):
        from odoo.exceptions import AccessError
        commande = self.commande_saisie()
        self.preparer(commande, self.paracetamol)
        Reserve = self.env["chantrea.stock.reserve"].with_user(self.caissier_pp)
        self.assertEqual(len(Reserve.search([])), 1, "lue par le personnel")
        with self.assertRaises(AccessError):
            Reserve.search([]).unlink()
        with self.assertRaises(AccessError):
            Reserve.create({"pharmacie_id": self.pp.id, "product_id": self.paracetamol.id, "quantite": 1})
