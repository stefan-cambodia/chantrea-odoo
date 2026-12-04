"""Lot 10 : rappels de lots (D54 à D56)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .test_inventaire import InventaireCase


class RappelCase(InventaireCase):
    """Lots d'un médicament dans les deux pharmacies, une fiche de rappel préparée par le pharmacien."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env_manager = cls.en_tant_que(cls.manager)

    def creer_lot(self, nom, produit=None):
        return self.env["stock.lot"].create({
            "name": nom, "product_id": (produit or self.medicament).id, "company_id": False,
            "expiration_date": fields.Datetime.now() + timedelta(days=400)})

    def poser(self, pharmacie, lot, quantite, emplacement=None):
        """Stock d'un lot dans une pharmacie (inventaire)."""
        self.env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
            "product_id": lot.product_id.id, "lot_id": lot.id, "inventory_quantity": quantite,
            "location_id": (emplacement or pharmacie.warehouse_id.lot_stock_id).id,
        }).action_apply_inventory()

    def quantite(self, lot, emplacement):
        return sum(self.env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id", "=", emplacement.id)])
                   .mapped("quantity"))

    def rappel(self, lots=None, **valeurs):
        return self.env_pharmacien["chantrea.rappel"].create({
            "product_id": self.medicament.id, "lot_ids": [(6, 0, lots.ids)] if lots else [],
            "source": "ministry", "reference": "MoH/DDF/2026/123", **valeurs})


@tagged("post_install", "-at_install", "chantrea")
class TestRappel(RappelCase):

    def test_lancement_quarantaine_partout(self):
        lot_a, lot_b = self.creer_lot("RCL-A"), self.creer_lot("RCL-B")
        self.poser(self.pp, lot_a, 100)
        self.poser(self.pp, lot_a, 5, self.pp.quarantaine_location_id)
        self.poser(self.sr, lot_a, 30)
        self.poser(self.pp, lot_b, 50)
        rappel = self.rappel(lot_a)
        self.assertEqual(rappel.state, "draft")
        # Le pharmacien prépare, seul un manager lance : le rappel touche toutes les pharmacies.
        with self.assertRaisesRegex(AccessError, "pharmacies manager"):
            rappel.action_lancer()
        rappel.with_env(self.env_manager).action_lancer()
        self.assertEqual(rappel.state, "active")
        self.assertTrue(rappel.name.startswith(f"RCL/{fields.Date.today().year}/"))
        self.assertEqual(rappel.lance_par_id, self.manager)
        self.assertTrue(lot_a.chantrea_rappele)
        self.assertFalse(lot_b.chantrea_rappele)
        # Tout le stock du lot est en quarantaine, dans les deux pharmacies ; l'autre lot ne bouge pas.
        for pharmacie, attendu in ((self.pp, 105), (self.sr, 30)):
            self.assertEqual(self.quantite(lot_a, pharmacie.warehouse_id.lot_stock_id), 0)
            self.assertEqual(self.quantite(lot_a, pharmacie.quarantaine_location_id), attendu)
        self.assertEqual(self.quantite(lot_b, self.pp.warehouse_id.lot_stock_id), 50)
        self.assertEqual(len(rappel.quarantaine_ids), 2)
        self.assertEqual(set(rappel.quarantaine_ids.mapped("origin")), {rappel.name})
        self.assertEqual(set(rappel.quarantaine_ids.mapped("state")), {"done"})
        # Stock trouvé au lancement, figé.
        self.assertEqual(rappel.quantite_trouvee, 135)
        self.assertEqual(rappel.pharmacie_ids, self.pp | self.sr)
        self.assertEqual(rappel.stock_ids.filtered("deja_en_quarantaine").quantite, 5)
        # Une activité par personne à prévenir, avec ses pharmacies (ici la même pour les deux :
        # pas de pharmacien responsable, le premier manager des pharmacies).
        self.assertEqual(self.pp._destinataire_des_rappels(), self.sr._destinataire_des_rappels())
        self.assertEqual(len(rappel.activity_ids), 1)
        self.assertEqual(rappel.activity_ids.user_id, self.pp._destinataire_des_rappels())
        self.assertIn("RCL-A", rappel.activity_ids.summary)
        self.assertIn(self.sr.name, str(rappel.activity_ids.note))
        # Lancé : ni lots changés, ni annulation, ni suppression.
        with self.assertRaisesRegex(UserError, "cannot be changed"):
            rappel.with_env(self.env_manager).lot_ids = [(4, lot_b.id)]
        with self.assertRaisesRegex(UserError, "cannot be cancelled"):
            rappel.action_annuler()
        with self.assertRaisesRegex(UserError, "can be deleted"):
            rappel.with_env(self.env_manager).unlink()
        with self.assertRaisesRegex(UserError, "already been launched"):
            rappel.with_env(self.env_manager).action_lancer()

    def test_tous_les_lots_et_cloisonnement(self):
        lot_a, lot_b = self.creer_lot("ALL-A"), self.creer_lot("ALL-B")
        autre = self.creer_lot("OTHER-1", self.morphine)
        self.poser(self.pp, lot_a, 10)
        self.poser(self.sr, lot_b, 20)
        self.poser(self.pp, autre, 3)
        rappel = self.rappel()
        with self.assertRaisesRegex(UserError, "Choose the recalled lots"):
            rappel.with_env(self.env_manager).action_lancer()
        rappel.tous_les_lots = True
        rappel.with_env(self.env_manager).action_lancer()
        self.assertEqual(rappel.lot_ids, self.env["stock.lot"].search([("product_id", "=", self.medicament.id)]))
        self.assertFalse(autre.chantrea_rappele)
        self.assertEqual(rappel.quantite_trouvee, 30)
        # Le pharmacien de Phnom Penh voit le rappel, mais seulement le stock de sa pharmacie.
        self.env.invalidate_all()
        vu = self.env_pharmacien["chantrea.rappel"].browse(rappel.id)
        self.assertEqual(vu.stock_ids.pharmacie_id, self.pp)
        # Le caissier n'a pas accès aux rappels.
        with self.assertRaises(AccessError):
            self.env_caissier["chantrea.rappel"].browse(rappel.id).name

    def test_brouillon_annule(self):
        rappel = self.rappel(self.creer_lot("DRAFT-1"))
        rappel.action_annuler()
        self.assertEqual(rappel.state, "cancel")
        rappel.unlink()
