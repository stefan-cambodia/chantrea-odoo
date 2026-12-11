"""Rejeu de la file d'une caisse restée hors ligne (lot 23, D114, D115) : le serveur garde toute vente
payée, la revérifie et signale ce qui cloche ; une file rejouée ne crée ni doublon ni second mouvement de stock."""
import logging
import time
import uuid

from odoo.tests import tagged

from .common import VenteCaisseCase

_logger = logging.getLogger(__name__)


@tagged("post_install", "-at_install", "chantrea")
class TestHorsLigne(VenteCaisseCase):

    def envoyer(self, valeurs):
        """Envoi brut de commandes déjà construites, comme la caisse qui se reconnecte."""
        resultat = self.env["pos.order"].with_company(self.pp.company_id).sync_from_ui(valeurs)
        return self.env["pos.order"].browse([o["id"] for o in resultat["pos.order"]])

    def quantite_en_stock(self, produit, lot):
        return self.env["stock.quant"]._get_available_quantity(
            produit, self.pp.warehouse_id.lot_stock_id, lot_id=lot)

    def test_file_rejouee_deux_fois_sans_doublon(self):
        """La connexion saute pendant la réponse : la caisse renvoie la même file. Une vente, un mouvement."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        avant = self.quantite_en_stock(self.paracetamol, lot)
        commande = self.commande([self.ligne(self.paracetamol, lot, 2)])
        valeurs = {"uuid": commande.uuid, "name": commande.name, "session_id": self.session.id,
                   "user_id": self.env.uid, "pricelist_id": self.caisse.pricelist_id.id,
                   "date_order": str(commande.date_order), "state": "paid", "amount_total": 0.10,
                   "amount_tax": 0.0, "amount_paid": 0.10, "amount_return": 0.0,
                   "lines": [], "payment_ids": []}
        rejouee = self.envoyer([valeurs])
        self.assertEqual(rejouee, commande)
        self.assertEqual(self.env["pos.order"].search_count([("uuid", "=", commande.uuid)]), 1)
        self.assertEqual(len(commande.lines), 1)
        self.assertEqual(self.quantite_en_stock(self.paracetamol, lot), avant - 2)

    def test_file_melangee_chaque_vente_jugee_seule(self):
        """Trois ventes faites hors ligne, rejouées dans le désordre : seule la vente qui cloche est signalée."""
        propre = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        rappele = self.lots[(self.paracetamol, "PROCHE")]
        rappele.chantrea_rappele = True  # rappel lancé pendant la coupure
        a_signaler = self.commande([self.ligne(self.paracetamol, rappele)])
        perimee = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])])
        self.assertFalse(propre.chantrea_a_verifier, propre.chantrea_anomalie)
        self.assertIn("is recalled", a_signaler.chantrea_anomalie)
        self.assertIn("was expired", perimee.chantrea_anomalie)
        for commande in (propre, a_signaler, perimee):
            self.assertEqual(commande.state, "paid")
        self.assertFalse(self.activites(propre))

    def test_lot_epuise_pendant_la_coupure(self):
        """Deux caisses ont vendu le dernier lot : la seconde vente est gardée, le stock devient négatif
        et la vente est signalée plutôt que refusée."""
        lot = self.lots[(self.diazepam, "PROCHE")]
        quantite = self.quantite_en_stock(self.diazepam, lot)
        delivrance = self.delivrance()
        commande = self.commande(
            [self.ligne(self.diazepam, lot, quantite + 5, delivrance["uuid"])], [delivrance])
        self.assertEqual(commande.state, "paid")
        quants = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id", "=", self.pp.warehouse_id.lot_stock_id.id)])
        self.assertEqual(sum(quants.mapped("quantity")), -5, "stock négatif plutôt qu'une vente refusée")

    def test_stupefiant_sans_jeton_hors_ligne_signale(self):
        """Stupéfiant approuvé hors ligne par le PIN de la caisse : vente gardée, délivrance non vérifiée."""
        delivrance = self.delivrance(verifiee=False)
        commande = self.commande(
            [self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")], 1, delivrance["uuid"])], [delivrance])
        self.assertEqual(commande.state, "paid")
        self.assertFalse(commande.chantrea_delivrance_ids.validation_verifiee)
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertIn("delivrance", commande.chantrea_ecart_ids.mapped("cause"))

    def test_longue_file(self):
        """Une caisse revient avec 60 ventes d'un coup (D115) : aucune perdue, aucune en double, stock juste."""
        lot = self.lots[(self.paracetamol, "LOIN")]
        avant = self.quantite_en_stock(self.paracetamol, lot)
        total = 60
        debut = time.monotonic()
        commandes = self.env["pos.order"]
        for _i in range(total):
            commandes |= self.commande([self.ligne(self.paracetamol, lot)])
        duree = time.monotonic() - debut
        _logger.info("File de %s ventes rejouée en %.1f s (%.2f s par vente)", total, duree, duree / total)
        self.assertEqual(len(commandes), total)
        self.assertEqual(len(set(commandes.mapped("uuid"))), total)
        self.assertEqual(self.quantite_en_stock(self.paracetamol, lot), avant - total)
        self.assertLess(duree / total, 2.0, "plus de 2 s par vente rejouée")
