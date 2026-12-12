"""Lot 25 : ventes à vérifier — causes (D119), vérification (D120), plus d'activité (D121), retard (D122)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged
from odoo.tools.safe_eval import safe_eval

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestVerification(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.autre_pharmacien = new_test_user(
            cls.env, login="pharmacien_pp_2", groups="chantrea_pharmacie.groupe_pharmacien",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)])
        cls.pharmacien_sr = new_test_user(
            cls.env, login="pharmacien_sr_lot25", groups="chantrea_pharmacie.groupe_pharmacien",
            company_id=cls.sr.company_id.id, company_ids=[(6, 0, cls.sr.company_id.ids)])

    def vente_lot_perime(self):
        """Vente du caissier (Dara) d'un lot périmé : cause « lot », sans accord d'un pharmacien."""
        return self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])],
                             employee_id=self.dara.id)

    def vente_approuvee_par_sokha(self):
        """Dérogation pour un stupéfiant, approuvée par Sokha (pharmacien responsable)."""
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        return self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")], 1,
                                         delivrance["uuid"])], [delivrance], employee_id=self.dara.id)

    def verifier(self, commandes, utilisateur, conclusion="justifiee", note="RAS"):
        commandes = commandes.with_user(utilisateur).with_context(allowed_company_ids=utilisateur.company_ids.ids)
        assistant = self.env["chantrea.verification.vente"].with_user(utilisateur).with_context(
            allowed_company_ids=utilisateur.company_ids.ids).create(
            {"order_ids": [(6, 0, commandes.ids)], "conclusion": conclusion, "note": note})
        return assistant.action_valider()

    # ------------------------------------------------------------------
    def test_causes_et_plus_d_activite(self):
        commande = self.vente_lot_perime()
        self.assertEqual(commande.chantrea_ecart_ids.mapped("cause"), ["lot"])
        self.assertEqual(commande.chantrea_ecart_ids.pharmacie_id, self.pp)
        self.assertFalse(self.activites(commande), "D121")
        approuvee = self.vente_approuvee_par_sokha()
        self.assertEqual(set(approuvee.chantrea_ecart_ids.mapped("cause")), {"delivrance"})

    def test_verification_jamais_venue_de_la_caisse(self):
        """La caisse renvoie tous les champs de la vente : vérification et causes venues d'elle sont ignorées."""
        commande = self.vente_lot_perime()
        en_caissier = commande.with_user(self.caissier_pp).with_context(
            allowed_company_ids=self.caissier_pp.company_ids.ids)
        en_caissier.write({"chantrea_verifiee": True, "chantrea_conclusion": "justifiee",
                           "chantrea_verifie_par_id": self.manager.id, "chantrea_ecart_ids": [(5, 0, 0)]})
        self.assertFalse(commande.chantrea_verifiee)
        self.assertEqual(commande.chantrea_ecart_ids.mapped("cause"), ["lot"])
        with self.assertRaises(AccessError):
            self.env["chantrea.vente.ecart"].with_user(self.caissier_pp).create(
                {"order_id": commande.id, "cause": "autre", "texte": "x"})

    def test_verification_par_le_responsable(self):
        commandes = self.vente_lot_perime() | self.vente_lot_perime()
        self.verifier(commandes, self.pharmacien_pp, "corrigee", "Lot sorti du rayon")
        for commande in commandes:
            self.assertTrue(commande.chantrea_verifiee)
            self.assertEqual(commande.chantrea_verifie_par_id, self.pharmacien_pp)
            self.assertEqual(commande.chantrea_conclusion, "corrigee")
            self.assertEqual(commande.chantrea_verification_note, "Lot sorti du rayon")
            self.assertTrue(commande.chantrea_ecart_ids.verifiee)
        self.assertIn("Lot sorti du rayon", commandes[0].message_ids[:1].body)
        with self.assertRaises(UserError):
            commandes.action_chantrea_verifier()  # plus rien à vérifier

    def test_personne_ne_verifie_son_propre_accord(self):
        approuvee = self.vente_approuvee_par_sokha()
        with self.assertRaises(AccessError):
            self.verifier(approuvee, self.pharmacien_pp)
        self.assertFalse(approuvee.chantrea_verifiee)
        self.verifier(approuvee, self.manager)
        self.assertTrue(approuvee.chantrea_verifiee)

    def test_ni_le_caissier_ni_un_autre_pharmacien(self):
        commande = self.vente_lot_perime()
        with self.assertRaises(AccessError):
            self.verifier(commande, self.caissier_pp)
        with self.assertRaises(AccessError):
            self.verifier(commande, self.autre_pharmacien)
        self.assertFalse(commande.chantrea_verifiee)

    def test_ventes_en_retard(self):
        commande = self.vente_lot_perime()
        Vente = self.env["pos.order"]
        self.assertFalse(commande.chantrea_en_retard)
        # Reçue il y a 4 jours (le retard se compte depuis la réception, audit du lot 31).
        self.env.flush_all()
        self.env.cr.execute("UPDATE pos_order SET create_date = %s WHERE id = %s",
                            [fields.Datetime.now() - timedelta(days=4), commande.id])
        commande.invalidate_recordset(["create_date", "chantrea_en_retard"])
        self.assertTrue(commande.chantrea_en_retard)
        self.assertIn(commande, Vente.search([("chantrea_en_retard", "=", True)]))
        self.assertNotIn(commande, Vente.search([("chantrea_en_retard", "=", False)]))
        self.assertTrue(self.env["chantrea.vente.ecart"].search([("order_id", "=", commande.id),
                                                                 ("en_retard", "=", True)]))
        self.env.company.root_id.chantrea_verification_delai = 0
        commande.invalidate_recordset(["chantrea_en_retard"])
        self.assertFalse(commande.chantrea_en_retard, "0 : jamais en retard")
        self.assertNotIn(commande, Vente.search([("chantrea_en_retard", "=", True)]))

    def test_liste_de_controle_cloisonnee(self):
        commande = self.vente_lot_perime()
        Ecart = self.env["chantrea.vente.ecart"]
        self.assertTrue(Ecart.with_env(self.en_tant_que(self.pharmacien_pp)).search([("order_id", "=", commande.id)]))
        self.assertFalse(Ecart.with_env(self.en_tant_que(self.pharmacien_sr)).search([("order_id", "=", commande.id)]),
                         "pharmacie d'une autre branche")

    # ------------------------------------------------------------------
    # D123 : tickets abandonnés
    # ------------------------------------------------------------------
    def test_ticket_abandonne_garde_et_compte(self):
        abandon = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 3)],
                                etat="cancel", employee_id=self.dara.id, chantrea_abandon=True,
                                chantrea_abandon_le=fields.Datetime.to_string(fields.Datetime.now()))
        self.assertEqual(abandon.state, "cancel")
        self.assertTrue(abandon.chantrea_abandon)
        self.assertFalse(abandon.picking_ids)
        self.assertFalse(abandon.chantrea_a_verifier, "pas de contrôle d'une vente annulée")
        action = self.env.ref("chantrea_pharmacie_registres.action_remises_retours", raise_if_not_found=False)
        if action:  # analyse « Discounts and refunds » (chantrea_pharmacie_registres)
            self.assertIn(abandon, self.env["pos.order"].search(safe_eval(action.domain)))

    def test_vente_payee_jamais_marquee_abandonnee(self):
        """« Ticket abandonné » ne cache pas une vente payée."""
        payee = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])],
                              chantrea_abandon=True)
        self.assertEqual(payee.state, "paid")
        self.assertFalse(payee.chantrea_abandon)
