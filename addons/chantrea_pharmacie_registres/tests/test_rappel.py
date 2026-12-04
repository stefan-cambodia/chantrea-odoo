"""Lot 10 : rappels de lots (D54 à D56)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase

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
        self.assertTrue(rappel.display_name.startswith("Draft"))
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
        vu_manager = rappel.with_env(self.env_manager)
        self.assertEqual(vu_manager.quantite_trouvee, 135)
        self.assertEqual(vu_manager.pharmacie_ids, self.pp | self.sr)
        self.assertEqual(rappel.stock_ids.filtered("deja_en_quarantaine").quantite, 5)
        # Une activité par personne à prévenir, avec ses pharmacies (ici la même pour les deux :
        # pas de pharmacien responsable, le premier manager des pharmacies).
        self.assertEqual(self.pp._destinataire_des_rappels(), self.sr._destinataire_des_rappels())
        self.assertEqual(len(rappel.activity_ids), 1)
        self.assertEqual(rappel.activity_ids.user_id, self.pp._destinataire_des_rappels())
        self.assertIn("RCL-A", rappel.activity_ids.summary)
        # Note dans la langue du destinataire (« : » ou « : » en français).
        self.assertRegex(str(rappel.activity_ids.note), r"Siem Reap \(test\)\s?: 30<", "quantité trouvée, pas celle d'après")
        self.assertRegex(str(rappel.activity_ids.note), r"Phnom Penh \(test\)\s?: 105<")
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
        self.assertEqual(rappel.with_env(self.env_manager).quantite_trouvee, 30)
        # Le pharmacien de Phnom Penh voit le rappel, mais seulement le stock de sa pharmacie.
        self.env.invalidate_all()
        vu = self.env_pharmacien["chantrea.rappel"].browse(rappel.id)
        self.assertEqual(vu.stock_ids.pharmacie_id, self.pp)
        self.assertEqual((vu.quantite_trouvee, vu.quantite_restante), (10, 10), "ses pharmacies seulement")
        self.assertEqual(rappel.with_env(self.env_manager).quantite_restante, 30)
        # Le caissier n'a pas accès aux rappels.
        with self.assertRaises(AccessError):
            self.env_caissier["chantrea.rappel"].browse(rappel.id).name

    def test_retours_destructions_et_cloture(self):
        """D56 : le stock en quarantaine sort par un retour ou une destruction, puis le rappel est clos."""
        lot = self.creer_lot("END-A")
        self.poser(self.pp, lot, 100)
        self.poser(self.sr, lot, 30)
        rappel = self.rappel(lot, partner_id=self.fournisseur.id)
        rappel.with_env(self.env_manager).action_lancer()
        self.assertEqual(rappel.with_env(self.env_manager).quantite_restante, 130)
        self.assertEqual(rappel.quantite_restante, 100, "le pharmacien PP : sa pharmacie")
        # Le pharmacien de Phnom Penh prépare le retour de sa pharmacie seulement.
        rappel.action_preparer_retours()
        retour = rappel.retour_ids
        self.assertEqual(len(retour), 1)
        self.assertEqual((retour.partner_id, retour.state), (self.fournisseur, "assigned"))
        self.assertIn(rappel.name, retour.origin)
        self.assertEqual(retour.move_line_ids.lot_id, lot)
        self.assertEqual(retour.move_line_ids.location_id, self.pp.quarantaine_location_id)
        self.assertEqual(sum(retour.move_line_ids.mapped("quantity")), 100)
        with self.assertRaisesRegex(UserError, "No recalled stock in quarantine"):
            rappel.action_preparer_retours()  # retour déjà en cours ; Siem Reap n'est pas sa pharmacie
        # Le manager fait détruire le stock de Siem Reap (Phnom Penh a déjà son retour).
        rappel.with_env(self.env_manager).action_preparer_destructions()
        destruction = rappel.with_env(self.env_manager).destruction_ids  # Siem Reap : pas visible du pharmacien PP
        self.assertEqual((destruction.pharmacie_id, destruction.state), (self.sr, "draft"))
        self.assertEqual((destruction.ligne_ids.lot_id, destruction.ligne_ids.quantite), (lot, 30))
        # Clôture refusée tant que du stock reste, sauf motif.
        with self.assertRaisesRegex(UserError, "still in the pharmacies"):
            rappel.with_env(self.env_manager).action_clore()
        with self.assertRaisesRegex(AccessError, "pharmacies manager"):
            rappel.action_clore()
        retour.button_validate()
        self.env.invalidate_all()
        self.assertEqual(rappel.with_env(self.env_manager).quantite_restante, 30)
        destruction.write({"temoin": "Witness (test)"})
        destruction.action_valider()
        self.env.invalidate_all()
        self.assertEqual(rappel.with_env(self.env_manager).quantite_restante, 0)
        html = str(self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.rappel", rappel.ids)[0])
        self.assertIn(retour.name, html)
        self.assertIn(destruction.name, html)
        rappel.with_env(self.env_manager).action_clore()
        self.assertEqual(rappel.state, "done")
        self.assertTrue(rappel.date_cloture)
        self.assertFalse(rappel.activity_ids, "rappels aux pharmaciens soldés")

    def test_cloture_avec_un_motif(self):
        lot = self.creer_lot("LEFT-A")
        self.poser(self.pp, lot, 10)
        rappel = self.rappel(lot)
        rappel.with_env(self.env_manager).action_lancer()
        with self.assertRaisesRegex(UserError, "Return to"):
            rappel.action_preparer_retours()  # fournisseur à choisir
        rappel.motif_cloture = "Supplier went out of business; stock kept sealed in quarantine."
        rappel.with_env(self.env_manager).action_clore()
        self.assertEqual((rappel.state, rappel.quantite_restante), ("done", 10))

    def test_brouillon_annule(self):
        rappel = self.rappel(self.creer_lot("DRAFT-1"))
        rappel.action_annuler()
        self.assertEqual(rappel.state, "cancel")
        rappel.unlink()


@tagged("post_install", "-at_install", "chantrea")
class TestRappelVentes(VenteCaisseCase):
    """D55 : ventes des lots rappelés, patients à prévenir, journal."""

    def test_ventes_et_patients_a_prevenir(self):
        loin, proche = self.lots[(self.amoxicilline, "LOIN")], self.lots[(self.amoxicilline, "PROCHE")]
        ordonnance = self.delivrance(patient_nom="Sok Dara (test)", patient_telephone="012 345 678")
        avec_ordonnance = self.commande([self.ligne(self.amoxicilline, loin, 3, ordonnance["uuid"])], [ordonnance])
        client = self.commande([self.ligne(self.amoxicilline, loin, 2)])
        client.partner_id = self.env["res.partner"].create({"name": "Chan Vanna (test)", "phone": "097 000 111"})
        self.commande([self.ligne(self.amoxicilline, loin, 1)])  # sans patient
        self.commande([self.ligne(self.amoxicilline, proche, 1)])  # autre lot : pas concerné
        rappel = self.en_tant_que(self.pharmacien_pp)["chantrea.rappel"].create({
            "product_id": self.amoxicilline.id, "lot_ids": [(6, 0, loin.ids)], "source": "manufacturer"})
        rappel.with_env(self.en_tant_que(self.manager)).action_lancer()
        self.assertEqual(rappel.nb_ventes, 3)
        self.assertEqual(rappel.quantite_vendue, 6)
        self.assertEqual((rappel.nb_a_prevenir, rappel.nb_sans_patient), (2, 1))
        sok = rappel.vente_ids.filtered(lambda v: v.order_id == avec_ordonnance)
        self.assertEqual((sok.patient, sok.telephone, sok.pharmacie_id), ("Sok Dara (test)", "012 345 678", self.pp))
        self.assertEqual(rappel.vente_ids.filtered(lambda v: v.order_id == client).telephone, "097 000 111")
        # Le pharmacien appelle le patient : qui et quand sont notés ; rien d'autre ne se modifie.
        vente = sok.with_env(self.en_tant_que(self.pharmacien_pp))
        vente.write({"prevenu": True, "note": "Will bring the box back"})
        self.assertEqual((vente.prevenu_par_id, bool(vente.date_prevenu)), (self.pharmacien_pp, True))
        self.assertEqual(rappel.nb_a_prevenir, 1)
        with self.assertRaisesRegex(AccessError, "patient was told"):
            vente.patient = "Someone else"
        # Une vente hors ligne du lot rappelé arrive après le lancement : elle rejoint le rappel.
        tardive = self.commande([self.ligne(self.amoxicilline, loin, 4)])
        self.assertIn("is recalled", tardive.chantrea_anomalie)
        self.assertEqual(rappel.nb_ventes, 4)
        self.assertIn(tardive, rappel.vente_ids.order_id)
        # Mise à jour à la main : pas de doublon.
        rappel.action_mettre_a_jour_ventes()
        self.assertEqual(rappel.nb_ventes, 4)
        # Journal : ventes et patients, sans les numéros de téléphone.
        html = str(self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.rappel", rappel.ids)[0])
        self.assertIn("Lot recall log", html)
        self.assertIn("Sok Dara (test)", html)
        self.assertNotIn("012 345 678", html)


@tagged("post_install", "-at_install", "chantrea")
class TestEffetIndesirable(RappelCase):
    """D57 : déclarations d'effets indésirables, réservées aux pharmaciens."""

    def declarer(self, env=None, **valeurs):
        return (env or self.env_pharmacien)["chantrea.effet.indesirable"].create({
            "pharmacie_id": self.pp.id, "patient_nom": "S. D. (test)", "patient_age": 34, "patient_sexe": "female",
            "product_id": self.medicament.id, "description": "Skin rash two hours after the first tablet.",
            **valeurs})

    def test_declaration_envoi_et_rappel(self):
        lot = self.creer_lot("ADR-1")
        effet = self.declarer(lot_id=lot.id, gravite="hospital", posologie="1 tablet a day")
        self.assertTrue(effet.name.startswith(f"ADR/TPP/{fields.Date.today().year}/"))
        self.assertTrue(effet.grave)
        self.assertEqual((effet.declarant_id, effet.nb_autres_sur_lot), (self.pharmacien_pp, 0))
        # Données de santé : ni le caissier, ni le pharmacien d'une autre pharmacie.
        with self.assertRaises(AccessError):
            self.env_caissier["chantrea.effet.indesirable"].browse(effet.id).description
        with self.assertRaises(AccessError):
            self.declarer(self.env_caissier)
        autre = self.declarer(self.env_manager, pharmacie_id=self.sr.id, lot_id=lot.id)
        self.assertFalse(self.env_pharmacien["chantrea.effet.indesirable"].search([("id", "=", autre.id)]))
        # Deuxième déclaration sur le lot : signalée ; le lot montre le nombre.
        self.assertEqual(effet.nb_autres_sur_lot, 1)
        self.assertEqual(lot.chantrea_nb_effets_indesirables, 2)
        # Envoi au Ministère : la date est obligatoire ; envoyée, la déclaration reste.
        with self.assertRaisesRegex(UserError, "date the report was sent"):
            effet.action_envoye()
        effet.write({"date_envoi": fields.Date.today(), "reference_autorite": "DDF-PV-2026-42"})
        effet.action_envoye()
        self.assertEqual(effet.state, "sent")
        with self.assertRaisesRegex(UserError, "cannot be cancelled"):
            effet.action_annuler()
        with self.assertRaisesRegex(UserError, "cannot be deleted"):
            effet.unlink()
        # Rappel préparé depuis la déclaration (brouillon, décision interne), une seule fois.
        action = effet.action_preparer_rappel()
        rappel = self.env["chantrea.rappel"].browse(action["res_id"])
        self.assertEqual((rappel.state, rappel.source, rappel.lot_ids, rappel.reference),
                         ("draft", "internal", lot, effet.name))
        self.assertEqual(effet.action_preparer_rappel()["res_id"], rappel.id)
        html = str(self.env["ir.actions.report"]._render_qweb_html(
            "chantrea_pharmacie_registres.effet_indesirable", effet.ids)[0])
        self.assertIn("Adverse drug reaction report", html)
        self.assertIn("DDF-PV-2026-42", html)

    def test_sans_lot_pas_de_rappel(self):
        effet = self.declarer()
        with self.assertRaisesRegex(UserError, "lot of the suspected medicine"):
            effet.action_preparer_rappel()
        effet.action_annuler()
        effet.unlink()
