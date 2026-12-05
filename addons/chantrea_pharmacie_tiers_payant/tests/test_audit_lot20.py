"""Troisième audit de sécurité (lot 20, D101) : une attaque par test contre le tiers payant (constats T1 à T10 de
docs/pharmacy/AUDIT_SECURITE.md) et les points vérifiés en plus (refus d'une créance en partie payée, vente en
tiers payant et à crédit, paiement du tiers sans patient, plafond par vente contourné)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import new_test_user, tagged

from .common import TiersCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot20TiersPayant(TiersCase):

    def ligne_paracetamol(self, quantite, **champs):
        ligne, _d = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite)
        ligne.update(champs)
        return ligne

    def test_t1_vente_antidatee(self):
        """Une vente envoyée avec une date d'avant la session : carte expirée acceptée sans signalement."""
        self.carte.date_fin = fields.Date.today() - timedelta(days=1)
        il_y_a_deux_jours = fields.Datetime.to_string(fields.Datetime.now() - timedelta(days=2))
        commande = self.vente_tiers(0.8, date_order=il_y_a_deux_jours)
        self.assertIn("outside its session", commande.chantrea_anomalie)
        self.assertIn("more than the 0.0 covered", commande.chantrea_anomalie)
        prise = commande.chantrea_prise_ids
        self.assertTrue(prise.a_verifier)
        self.assertEqual(prise.date, fields.Date.today())

    def test_t2_t6_retour_d_une_vente_en_tiers_payant(self):
        """Une vente en tiers payant rendue en espèces : l'organisme la payait quand même, sans signalement."""
        vente = self.vente_tiers(0.8)
        self.commande([(self.ligne_paracetamol(-20, price_subtotal=-1.0, price_subtotal_incl=-1.0,
                                               refunded_orderline_id=vente.lines.id), None)],
                      partner_id=self.patient.id)
        # sync_from_ui renvoie aussi la vente remboursée : le retour se cherche.
        retour = self.env["pos.order"].search([("lines.refunded_orderline_id", "=", vente.lines.id)])
        self.assertIn(f"Refund of third-party sale {vente.name}", retour.chantrea_anomalie)
        prise = vente.chantrea_prise_ids
        self.assertTrue(prise.a_verifier)
        self.cloturer()
        Bordereau = self.env["chantrea.tiers.bordereau"]
        self.assertFalse(Bordereau._preparer(fields.Date.today()), "retenue jusqu'à sa vérification")
        with self.assertRaises(AccessError):
            prise.with_user(self.pharmacien_pp).action_marquer_verifiee()
        prise.with_user(self.manager).action_marquer_verifiee()
        self.assertEqual(Bordereau._preparer(fields.Date.today()).prise_ids, prise)

    def test_t3_plafond_de_la_carte(self):
        """Plafond d'une carte relevé par un pharmacien, carte supprimée puis refaite pour remettre le compteur à zéro."""
        Carte = self.env["chantrea.adhesion"]
        with self.assertRaises(AccessError):
            self.carte.with_user(self.pharmacien_pp).write({"plafond_annuel": 1e9})
        self.tiers.plafond_annuel = 1.0
        with self.assertRaises(ValidationError):
            self.carte.with_user(self.manager).write({"plafond_annuel": 1e9})
        self.vente_tiers(0.8)
        with self.assertRaises(UserError):
            self.carte.with_user(self.pharmacien_pp).unlink()
        self.carte.with_user(self.pharmacien_pp).active = False
        nouvelle = Carte.with_user(self.pharmacien_pp).create({
            "partner_id": self.patient.id, "tiers_id": self.tiers.id, "numero": "AI-0001-BIS"})
        part = nouvelle.with_user(self.caissier_pp).chantrea_part_tiers(
            [{"product_id": self.paracetamol.id, "montant": 1.0, "ordonnance": False}], self.caisse.id)
        self.assertAlmostEqual(part["montant"], 0.2, msg="le plafond suit le patient, pas la fiche de la carte")

    def test_t4_carte_changee_apres_la_vente(self):
        """La carte d'une vente changée avant la clôture : la créance part sur un autre organisme."""
        commande = self.vente_tiers(0.8)
        autre_assureur = self.env["res.partner"].create({"name": "Autre assureur (test)", "is_company": True})
        autre = self.env["chantrea.tiers.payant"].create({"name": "Autre (test)", "partner_id": autre_assureur.id,
                                                          "taux": 50})
        autre_carte = self.env["chantrea.adhesion"].create({"partner_id": self.patient.id, "tiers_id": autre.id,
                                                            "numero": "B-1"})
        for carte in (autre_carte.id, False):
            with self.assertRaises(AccessError):
                commande.with_user(self.caissier_pp).write({"chantrea_adhesion_id": carte})
        commande.sudo().chantrea_adhesion_id = autre_carte  # par un défaut ancien : la clôture suit la prise en charge
        self.cloturer()
        self.assertEqual(commande.chantrea_prise_ids.ligne_id.partner_id, self.assureur)

    def test_t5_echange_a_zero(self):
        """+20 et -20 boîtes (total 0) : 0,80 payés par l'organisme, 0,80 sortis de la caisse."""
        lignes = [(self.ligne_paracetamol(20), None),
                  (self.ligne_paracetamol(-20, price_subtotal=-1.0, price_subtotal_incl=-1.0, uuid="retour-t5"), None)]
        commande = self.commande(lignes, partner_id=self.patient.id, chantrea_carte=self.carte.id, payment_ids=[
            [0, 0, {"payment_method_id": self.methode_tiers.id, "amount": 0.8, "name": fields.Datetime.now()}],
            [0, 0, {"payment_method_id": self.especes.id, "amount": -0.8, "name": fields.Datetime.now()}]])
        self.assertIn("more than the 0.0 covered", commande.chantrea_anomalie)
        self.assertTrue(commande.chantrea_prise_ids.a_verifier)

    def test_t8_photo_et_depenses_des_patients(self):
        """Un caissier lit la photo des cartes et les dépenses de santé de l'année de chaque patient."""
        Carte = self.env["chantrea.adhesion"].with_user(self.caissier_pp)
        for champ in ("photo", "consomme_annee", "reste_annee"):
            with self.assertRaises(AccessError):
                Carte.browse(self.carte.id).read([champ])
        part = self.carte.with_user(self.caissier_pp).chantrea_part_tiers(
            [{"product_id": self.paracetamol.id, "montant": 1.0, "ordonnance": False}], self.caisse.id)
        self.assertNotIn("reste", part)
        employe = new_test_user(self.env, login="employe_lot20", groups="base.group_user")
        with self.assertRaises(AccessError):
            self.patient.with_user(employe).read(["chantrea_adhesions_pos"])

    def test_t9_bordereau_par_ses_boutons(self):
        """Bordereau annulé sans libérer ses ventes, déplacé, ou envoyé à un autre organisme."""
        self.vente_tiers(0.8)
        self.cloturer()
        bordereau = self.env["chantrea.tiers.bordereau"]._preparer(fields.Date.today()).with_user(self.manager)
        autre_assureur = self.env["res.partner"].create({"name": "Autre assureur (test)", "is_company": True})
        autre = self.env["chantrea.tiers.payant"].create({"name": "Autre (test)", "partner_id": autre_assureur.id,
                                                          "taux": 50})
        for valeurs in ({"state": "cancel"}, {"pharmacie_id": self.sr.id}, {"tiers_id": autre.id},
                        {"date_echeance": fields.Date.today()}):
            with self.assertRaises(AccessError):
                bordereau.write(valeurs)

    def test_t10_organisme_partage(self):
        """Un manager d'une seule pharmacie détourne les bordereaux de toutes vers son adresse."""
        manager_pp = new_test_user(self.env, login="manager_pp_lot20", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=self.pp.company_id.ids)
        tiers = self.tiers.with_user(manager_pp)
        for valeurs in ({"email": "attaquant@example.com"}, {"taux": 100}):
            with self.assertRaises(AccessError):
                tiers.write(valeurs)
        tiers.write({"note": "Contact: Mr Dara"})
        self.tiers.with_user(self.manager).write({"email": "claims2@insurance.test"})

    def test_refus_d_une_creance_en_partie_payee(self):
        """Refus après un paiement partiel : le patient ne doit que le reste, l'organisme plus rien."""
        commande = self.vente_tiers(0.8)
        self.cloturer()
        prise = commande.chantrea_prise_ids
        paiement = self.env["account.payment"].with_company(self.pp.company_id).create({
            "payment_type": "inbound", "partner_type": "customer", "partner_id": self.assureur.id, "amount": 0.5,
            "company_id": self.pp.company_id.id})
        paiement.action_post()
        (paiement.move_id.line_ids.filtered(lambda l: l.account_id == prise.ligne_id.account_id)
         | prise.ligne_id).reconcile()
        self.env["chantrea.tiers.refus"].with_user(self.manager).create({
            "prise_ids": [(6, 0, prise.ids)], "type": "patient", "motif": "Partly covered"}).action_refuser()
        du_patient = prise.refus_move_id.line_ids.filtered(lambda l: l.partner_id == self.patient)
        self.assertAlmostEqual(du_patient.balance, 0.3)
        self.assertTrue(prise.ligne_id.reconciled)

    def test_tiers_payant_et_credit_jamais_factures(self):
        """Vente en tiers payant et à crédit, facturation « par vente » : la facture réclamait au patient la part
        de l'organisme."""
        self.mere.chantrea_credit_facturation = "vente"
        lignes = [(self.ligne_paracetamol(20), None)]
        commande = self.commande(lignes, partner_id=self.patient.id, chantrea_carte=self.carte.id, payment_ids=[
            [0, 0, {"payment_method_id": self.methode_tiers.id, "amount": 0.8, "name": fields.Datetime.now()}],
            [0, 0, {"payment_method_id": self.compte_client.id, "amount": 0.2, "name": fields.Datetime.now()}]])
        self.assertFalse(commande.to_invoice)
        self.assertFalse(commande.account_move)

    def test_paiement_du_tiers_sans_patient_ni_carte(self):
        """Ni patient ni carte : la clôture de la session restait bloquée."""
        with self.assertRaises(UserError):
            self.commande([(self.ligne_paracetamol(20), None)], payment_ids=[
                [0, 0, {"payment_method_id": self.methode_tiers.id, "amount": 1.0, "name": fields.Datetime.now()}]])

    def test_plafond_par_vente_coupe_en_deux(self):
        """Une vente coupée en deux pour passer sous le plafond par vente."""
        self.tiers.plafond_vente = 0.5
        premiere = self.vente_tiers(0.5)
        self.assertFalse(premiere.chantrea_a_verifier, premiere.chantrea_anomalie)
        seconde = self.vente_tiers(0.5)
        self.assertIn("Several third-party sales", seconde.chantrea_anomalie)
        self.assertTrue(seconde.chantrea_prise_ids.a_verifier)

    def test_r11_carte_changee_par_une_autre_pharmacie(self):
        """R11 : la carte, commune aux pharmacies, changée par un pharmacien d'une autre pharmacie que celle qui s'en
        sert : managers prévenus, vente suivante à vérifier, puis plus rien."""
        self.vente_tiers(0.8)  # la carte sert à Phnom Penh
        pharmacien_sr = new_test_user(self.env, login="pharmacien_sr_r11", groups="chantrea_pharmacie.groupe_pharmacien",
                                      company_id=self.sr.company_id.id, company_ids=self.sr.company_id.ids)
        self.carte.with_user(self.pharmacien_pp).write({"note": "Seen"})
        self.assertFalse(self.carte.signalement, "une note ne change pas la carte")
        self.carte.with_user(pharmacien_sr).write({"date_fin": self.carte.date_fin})
        self.assertFalse(self.carte.signalement, "même valeur : rien")
        self.carte.with_user(pharmacien_sr).write({"date_fin": fields.Date.today() + timedelta(days=400)})
        self.assertIn(self.pp.name, self.carte.signalement)
        activite = self.env["mail.activity"].search([("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
                                                     ("summary", "=", "Third-party card changed by another pharmacy")])
        self.assertTrue(activite)
        with self.assertRaises(AccessError):
            self.carte.with_user(pharmacien_sr).write({"signalement": False})
        suivante = self.vente_tiers(0.8)
        self.assertIn("changed", suivante.chantrea_anomalie)
        self.assertTrue(suivante.chantrea_prise_ids.a_verifier)
        self.assertFalse(self.carte.signalement)
        troisieme = self.vente_tiers(0.8)
        self.assertFalse(troisieme.chantrea_prise_ids.a_verifier, troisieme.chantrea_anomalie)
