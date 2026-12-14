"""Lot 32 : déstockage des lots bientôt périmés (D139 à D145)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


class DestockageCase(VenteCaisseCase):
    """Crème solaire (parapharmacie, 10 $, coût 4 $) avec un lot à 100 jours de sa péremption, sans ventes : tout le
    lot périmera invendu ; paliers par défaut 120 / 90 / 60 jours → 20 / 35 / 50 %, arrêt à 30 jours."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere.write({"chantrea_destockage_jours_1": 120, "chantrea_destockage_remise_1": 20.0,
                        "chantrea_destockage_jours_2": 90, "chantrea_destockage_remise_2": 35.0,
                        "chantrea_destockage_jours_3": 60, "chantrea_destockage_remise_3": 50.0,
                        "chantrea_destockage_arret": 30, "chantrea_prix_arrondi": 0.05})
        Produit = cls.env["product.template"]
        cls.creme = Produit.create({"name": "Sunscreen SPF 50 (test)", "list_price": 10.0, "available_in_pos": True,
                                    "taxes_id": [(5, 0, 0)], "is_storable": True, "tracking": "lot",
                                    "use_expiration_date": True}).product_variant_id
        cls.creme.with_company(cls.pp.company_id).standard_price = 4.0
        cls.paracetamol.with_company(cls.pp.company_id).standard_price = 0.01
        cls.lot_creme = cls.creer_lot(cls.creme, "CREME-100", 100, 40)
        cls.lot_paracetamol = cls.creer_lot(cls.paracetamol, "PARA-70", 70, 200)
        cls.lot_amoxicilline = cls.creer_lot(cls.amoxicilline, "AMOX-70", 70, 200)
        cls.lot_diazepam = cls.creer_lot(cls.diazepam, "DIAZ-70", 70, 200)
        cls.Destockage = cls.env["chantrea.destockage"]
        cls.manager_sr = new_test_user(
            cls.env, login="manager_sr", groups="chantrea_pharmacie.groupe_manager",
            company_id=cls.sr.company_id.id, company_ids=[(6, 0, cls.sr.company_id.ids)])

    @classmethod
    def creer_lot(cls, produit, nom, jours, quantite):
        lot = cls.env["stock.lot"].create({"name": nom, "product_id": produit.id,
                                           "expiration_date": fields.Datetime.now() + timedelta(days=jours, hours=2)})
        cls.env["stock.quant"]._update_available_quantity(produit, cls.pp.warehouse_id.lot_stock_id, quantite,
                                                          lot_id=lot)
        return lot

    def nuit(self):
        self.env.flush_all()
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        return self.Destockage._chantrea_nuit()

    def de(self, lot, etat="proposee"):
        return self.Destockage.search([("lot_id", "=", lot.id), ("pharmacie_id", "=", self.pp.id),
                                       ("state", "=", etat)])

    def valider(self, destockage):
        destockage.with_env(self.en_tant_que(self.manager)).action_valider()

    def ligne_destockage(self, lot, remise, discount=None, produit=None):
        produit = produit or lot.product_id
        valeurs, delivrance = self.ligne(produit, lot)
        discount = remise if discount is None else discount
        paye = produit.list_price * (1 - discount / 100)
        valeurs.update(discount=discount, chantrea_destockage_remise=remise, price_subtotal=paye,
                       price_subtotal_incl=paye)
        return valeurs, delivrance


@tagged("post_install", "-at_install", "chantrea")
class TestDestockage(DestockageCase):

    # ------------------------------------------------------------------
    # Propositions, exclusions et paliers (D139 à D141)
    # ------------------------------------------------------------------
    def test_propositions_et_exclusions(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        self.assertEqual((creme.palier, creme.remise_palier), (1, 20.0), "100 jours : premier palier")
        self.assertAlmostEqual(creme.prix_public, 10.0)
        self.assertAlmostEqual(creme.prix_reduit, 8.0)
        self.assertAlmostEqual(creme.remise, 20.0)
        self.assertFalse(creme.plafonne)
        para = self.de(self.lot_paracetamol)
        self.assertEqual(para.palier, 2, "70 jours : deuxième palier (35 %)")
        self.assertAlmostEqual(para.prix_reduit, 0.05, msg="0,05 × 65 % arrondi au pas supérieur de 0,05 $")
        self.assertFalse(self.de(self.lot_amoxicilline), "médicament sur ordonnance : jamais déstocké")
        self.assertFalse(self.de(self.lot_diazepam), "stupéfiant : jamais déstocké")
        self.assertFalse(self.de(self.lots[(self.paracetamol, "PROCHE")]), "20 jours : sous l'arrêt")
        # La nuit suivante ne double rien.
        self.nuit()
        self.assertEqual(len(self.de(self.lot_creme)), 1)

    def test_classe_exclue(self):
        classe = self.env["chantrea.pharmacie.classe"].create({"name": "Analgesics (test)"})
        enfant = self.env["chantrea.pharmacie.classe"].create({"name": "Paracetamol (test)", "parent_id": classe.id})
        self.paracetamol.chantrea_classe_id = enfant
        with self.assertRaises(AccessError):
            classe.with_env(self.en_tant_que(self.pharmacien_pp)).write({"chantrea_sans_destockage": True})
        classe.with_env(self.en_tant_que(self.manager)).write({"chantrea_sans_destockage": True})
        self.nuit()
        self.assertFalse(self.de(self.lot_paracetamol), "classe parente exclue")

    def test_jamais_sous_le_cout_sauf_force(self):
        self.creme.with_company(self.pp.company_id).standard_price = 9.0
        self.nuit()
        creme = self.de(self.lot_creme)
        self.assertTrue(creme.plafonne)
        self.assertAlmostEqual(creme.prix_reduit, 9.0, msg="gardé au coût")
        moi = creme.with_env(self.en_tant_que(self.manager))
        moi.prix_reduit = 7.5
        self.assertTrue(moi.sous_le_cout)
        with self.assertRaises(UserError):
            moi.action_valider()  # sans motif
        moi.motif_forcage = "Last boxes, the supplier will not take them back"
        moi.action_valider()
        self.assertEqual(creme.state, "en_cours")
        self.assertIn("Below cost", creme.message_ids[:1].body)

    def test_transfert_et_retour_prioritaires(self):
        self.env.flush_all()
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        self.env["chantrea.equilibrage"].sudo().create({
            "source_id": self.pp.id, "destination_id": self.sr.id,
            "ligne_ids": [(0, 0, {"motif": "peremption", "product_id": self.creme.id, "lot_id": self.lot_creme.id,
                                  "quantite": 40, "quantite_proposee": 40})]})
        self.Destockage._chantrea_proposer()
        self.assertFalse(self.de(self.lot_creme), "un transfert proposé sauve le lot : pas de remise")
        self.assertTrue(self.de(self.lot_paracetamol))

    def test_paliers_suivants_valides_ensemble(self):
        """Plusieurs paliers suivants validés d'un coup (base de charge, lot 33) : chaque remise en cours est
        remplacée avant que la suivante ne commence (une seule remise en cours par lot)."""
        self.nuit()
        premiers = self.de(self.lot_creme) | self.de(self.lot_paracetamol)
        self.assertEqual(len(premiers), 2)
        premiers.with_env(self.en_tant_que(self.manager)).action_valider()
        self.mere.write({"chantrea_destockage_jours_2": 110, "chantrea_destockage_jours_3": 105})  # dernier palier
        self.nuit()
        suivants = self.de(self.lot_creme) | self.de(self.lot_paracetamol)
        self.assertEqual(len(suivants), 2)
        suivants.with_env(self.en_tant_que(self.manager)).action_valider()
        self.env.flush_all()
        self.assertEqual(set(premiers.mapped("state")), {"remplacee"})
        self.assertEqual(set(suivants.mapped("state")), {"en_cours"})

    def test_validation_refus_et_palier_suivant(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        with self.assertRaises(AccessError):
            creme.with_env(self.en_tant_que(self.pharmacien_pp)).action_valider()
        with self.assertRaises(UserError):
            creme.with_env(self.en_tant_que(self.manager)).action_refuser()  # sans motif
        creme.with_env(self.en_tant_que(self.manager)).write({"motif_refus": "Still sells in the dry season"})
        creme.with_env(self.en_tant_que(self.manager)).action_refuser()
        self.assertEqual(creme.state, "refusee")
        self.nuit()
        self.assertFalse(self.de(self.lot_creme), "refusée : pas reproposée au même palier")
        self.mere.chantrea_destockage_jours_2 = 110  # le lot atteint le deuxième palier
        self.nuit()
        deuxieme = self.de(self.lot_creme)
        self.assertEqual(deuxieme.palier, 2)
        self.assertAlmostEqual(deuxieme.prix_reduit, 6.5)
        self.valider(deuxieme)
        self.mere.chantrea_destockage_jours_3 = 105  # troisième palier pendant la remise en cours
        self.nuit()
        troisieme = self.de(self.lot_creme)
        self.assertEqual((troisieme.palier, troisieme.precedente_id), (3, deuxieme))
        self.valider(troisieme)
        self.assertEqual(deuxieme.state, "remplacee")
        self.assertTrue(deuxieme.fin)
        self.assertEqual(troisieme.state, "en_cours")

    def test_arret_quarantaine_et_activite(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        self.valider(creme)
        para = self.de(self.lot_paracetamol)
        self.mere.chantrea_destockage_arret = 101
        self.nuit()
        self.assertEqual(creme.state, "arretee")
        self.assertFalse(para.exists(), "70 jours < arrêt : proposition en attente retirée")
        quants = self.env["stock.quant"].search([("lot_id", "=", self.lot_creme.id), ("quantity", ">", 0)])
        self.assertEqual(quants.location_id, self.pp.quarantaine_location_id)
        activite = self.lot_creme.activity_ids
        self.assertEqual(activite.user_id, self.pharmacien_pp, "pharmacien responsable")
        self.assertIn("return or destroy", activite.summary)

    def test_droits(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        with self.assertRaises(AccessError):
            self.Destockage.with_env(self.en_tant_que(self.manager)).create({
                "pharmacie_id": self.pp.id, "product_id": self.creme.id, "lot_id": self.lot_creme.id,
                "prix_reduit": 1.0})
        with self.assertRaises(AccessError):
            creme.with_env(self.en_tant_que(self.pharmacien_pp)).write({"prix_reduit": 1.0})
        with self.assertRaises(AccessError):
            creme.with_env(self.en_tant_que(self.manager)).write({"state": "en_cours"})
        # Manager d'une autre pharmacie : ne voit ni ne décide.
        with self.assertRaises(AccessError):
            creme.with_env(self.en_tant_que(self.manager_sr)).action_valider()
        with self.assertRaises(UserError):
            creme.with_env(self.en_tant_que(self.manager)).write({"prix_reduit": 12.0})  # au-dessus du prix normal

    # ------------------------------------------------------------------
    # Caisse (D142)
    # ------------------------------------------------------------------
    def test_vente_en_destockage(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        self.valider(creme)
        self.mere.chantrea_remise_max = 10.0
        commande = self.commande([self.ligne_destockage(self.lot_creme, 20.0)])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        self.assertEqual(commande.lines.chantrea_destockage_id, creme)
        self.assertEqual(commande.chantrea_remise_max_ligne, 0.0, "remise validée : hors du plafond de D61")
        self.assertAlmostEqual(creme.quantite_vendue, 1)
        self.assertAlmostEqual(creme.valeur_evitee, 4.0)
        self.assertAlmostEqual(creme.remise_accordee, 2.0)
        # Remise manuelle en plus, au-delà du plafond, sans accord : signalée (D61).
        commande = self.commande([self.ligne_destockage(self.lot_creme, 20.0, discount=35.0)])
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertEqual(set(commande.chantrea_ecart_ids.mapped("cause")), {"remise"})
        self.assertAlmostEqual(commande.chantrea_remise_max_ligne, 15.0)

    def test_attaques_caisse(self):
        self.nuit()
        self.valider(self.de(self.lot_creme))
        # Remise de déstockage sur un lot qui n'en a pas.
        commande = self.commande([self.ligne_destockage(self.lots[(self.paracetamol, "LOIN")], 50.0)])
        self.assertIn("destockage", commande.chantrea_ecart_ids.mapped("cause"))
        self.assertFalse(commande.lines.chantrea_destockage_id)
        # Remise plus forte que celle validée, annoncée comme du déstockage.
        commande = self.commande([self.ligne_destockage(self.lot_creme, 60.0)])
        self.assertIn("destockage", commande.chantrea_ecart_ids.mapped("cause"))
        # Lien posé à la main : refusé.
        with self.assertRaises(AccessError):
            commande.lines.with_env(self.en_tant_que(self.manager)).write(
                {"chantrea_destockage_id": self.de(self.lot_creme, "en_cours").id})

    def test_vente_avant_la_validation(self):
        """Une vente faite avant la validation (caisse hors ligne en avance) n'est pas couverte."""
        self.nuit()
        creme = self.de(self.lot_creme)
        valeurs = self.ligne_destockage(self.lot_creme, 20.0)
        hier = fields.Datetime.to_string(fields.Datetime.now() - timedelta(days=1))
        self.valider(creme)
        commande = self.commande([valeurs], date_order=hier)
        self.assertIn("destockage", commande.chantrea_ecart_ids.mapped("cause"))

    # ------------------------------------------------------------------
    # Pastilles et suivi (D144, D145)
    # ------------------------------------------------------------------
    def test_pastilles(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        self.valider(creme)
        moi = self.en_tant_que(self.pharmacien_pp)
        assistant = moi["chantrea.destockage.pastilles"].create({"destockage_ids": [(6, 0, creme.ids)]})
        action = assistant.action_imprimer()
        self.assertEqual(action["data"]["quantites"], {str(creme.id): 40}, "une par boîte")
        self.assertTrue(creme.pastilles_imprimees)
        html = self.env["ir.actions.report"].with_env(moi)._render_qweb_html(
            "chantrea_pharmacie_destockage.action_pastilles_planche", creme.ids, data=action["data"])[0].decode()
        self.assertIn("SHORT EXPIRY", html)
        self.assertIn("ជិតផុតកំណត់", html)
        self.assertEqual(html.count('class="chantrea-pastille"'), 40)
        # Vendue à l'unité dans des boîtes de 10 (conditionnement, lot 4) : une pastille par boîte.
        unite = self.env.ref("uom.product_uom_unit")
        boite = self.env["uom.uom"].create({"name": "Box of 10 (test)", "relative_factor": 10,
                                            "relative_uom_id": unite.id})
        self.creme.product_tmpl_id.uom_ids = boite
        action = moi["chantrea.destockage.pastilles"].create({"destockage_ids": [(6, 0, creme.ids)]}).action_imprimer()
        self.assertEqual(action["data"]["quantites"], {str(creme.id): 4})
        with self.assertRaises(AccessError):
            self.env(user=self.caissier_pp)["chantrea.destockage.pastilles"].create(
                {"destockage_ids": [(6, 0, creme.ids)]}).action_imprimer()

    def test_tableau_de_bord(self):
        self.nuit()
        creme = self.de(self.lot_creme)
        Pharmacie = self.env["chantrea.pharmacie"].with_env(self.en_tant_que(self.manager))
        points = Pharmacie.tableau_de_bord("month", 0, self.pp.id)["attention"]
        self.assertTrue(any("short-expiry discount(s) to validate" in p["texte"] for p in points))
        self.valider(creme)
        self.commande([self.ligne_destockage(self.lot_creme, 20.0)])
        self.env.flush_all()
        jour = Pharmacie._aujourd_hui_du_tableau()
        indicateurs = Pharmacie._indicateurs_periode(self.pp, jour, jour + timedelta(days=1))
        self.assertAlmostEqual(indicateurs[self.pp.id]["destockage"], 4.0)
        self.assertAlmostEqual(indicateurs[self.pp.id]["destockage_remises"], 2.0)
        donnees = Pharmacie.tableau_de_bord("month", 0, self.pp.id)
        tuile = next(t for t in donnees["indicateurs"] if t["cle"] == "destockage")
        self.assertAlmostEqual(tuile["valeur"], 4.0)
