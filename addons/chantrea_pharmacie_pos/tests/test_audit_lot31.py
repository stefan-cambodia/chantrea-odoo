"""Quatrième audit de sécurité (lot 31, D132) : ce que les lots 21 à 27 ont changé à la caisse (ventes à vérifier,
tickets abandonnés, caisse hors ligne) et la délivrance d'une vente. Une attaque par test, jouée avec les droits de
l'attaquant (appel direct des méthodes publiques, ou vente fabriquée envoyée à sync_from_ui)."""
import uuid
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Caisse(VenteCaisseCase):

    def caissier(self, enregistrements):
        return enregistrements.with_env(self.en_tant_que(self.caissier_pp))

    def vente_sur_ordonnance(self):
        delivrance = self.delivrance()
        return self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], 1,
                                         delivrance["uuid"])], [delivrance], employee_id=self.dara.id)

    def test_s78_delivrance_d_une_autre_vente(self):
        """Une vente fabriquée réutilisait l'ordonnance vérifiée d'une autre vente pour un stupéfiant (lien par
        identifiant, ou par uuid pendant la synchronisation) : aucun écart. Le lien d'une vente payée se changeait
        aussi par un appel direct (registre des stupéfiants faussé)."""
        premiere = self.vente_sur_ordonnance()
        ancienne = premiere.chantrea_delivrance_ids
        self.assertFalse(premiere.chantrea_a_verifier)
        # 1. Par identifiant, dans la ligne envoyée par la caisse : signalée.
        ligne, _d = self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])
        ligne["chantrea_delivrance_id"] = ancienne.id
        vente = self.commande([(ligne, None)])
        self.assertIn("delivrance", vente.chantrea_ecart_ids.mapped("cause"))
        self.assertIn("another sale", vente.chantrea_anomalie)
        self.assertEqual(ancienne.order_id, premiere)
        # 2. Par uuid (correspondances de la synchronisation) : ni la délivrance ni la ligne ne changent de vente.
        ligne, _d = self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])
        uuid_vente = str(uuid.uuid4())
        vente = self.commande([(ligne, ancienne.uuid)], uuid_commande=uuid_vente, relations_uuid_mapping={
            "pos.order.line": {ligne["uuid"]: {"chantrea_delivrance_id": ancienne.uuid}},
            "chantrea.delivrance": {ancienne.uuid: {"order_id": uuid_vente}}})
        self.assertEqual(ancienne.order_id, premiere)
        self.assertFalse(vente.lines.chantrea_delivrance_id)
        self.assertIn("delivrance", vente.chantrea_ecart_ids.mapped("cause"), "stupéfiant sans délivrance")
        # 3. Une ligne d'une autre vente, retrouvée par son uuid, ne reçoit pas la délivrance de cette vente.
        nouvelle = self.delivrance()
        ligne, _d = self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")])
        self.commande([(ligne, nouvelle["uuid"])], [nouvelle], relations_uuid_mapping={"pos.order.line": {
            ligne["uuid"]: {"chantrea_delivrance_id": nouvelle["uuid"]},
            premiere.lines.uuid: {"chantrea_delivrance_id": nouvelle["uuid"]}}})
        self.assertEqual(premiere.lines.chantrea_delivrance_id, ancienne)
        # 4. Appel direct sur une vente payée.
        with self.assertRaises(AccessError):
            self.caissier(premiere.lines).write({"chantrea_delivrance_id": False})
        with self.assertRaises(AccessError):
            ancienne.with_env(self.en_tant_que(self.pharmacien_pp)).order_id = vente

    def test_s79_jamais_sa_propre_vente_meme_refaite_au_nom_d_un_autre(self):
        """Le pharmacien responsable réécrivait le vendeur ou l'approbateur de sa vente à vérifier, puis la vérifiait
        lui-même."""
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        vente = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")], 1, delivrance["uuid"])],
                              [delivrance], employee_id=self.sokha.id, user_id=self.pharmacien_pp.id)
        self.assertTrue(vente.chantrea_a_verifier)
        du_pharmacien = vente.with_env(self.en_tant_que(self.pharmacien_pp))
        for valeurs in ({"employee_id": self.dara.id}, {"user_id": self.caissier_pp.id},
                        {"chantrea_accord_employe_id": False}, {"date_order": fields.Datetime.now()}):
            with self.assertRaises(AccessError):
                du_pharmacien.write(valeurs)
        # Même si la vente était refaite (par le serveur), les impliqués vus au contrôle restent.
        vente.sudo().write({"employee_id": self.dara.id, "user_id": self.caissier_pp.id})
        with self.assertRaises(AccessError):
            du_pharmacien._chantrea_marquer_verifiees("justifiee", "RAS")

    def test_s80_ticket_abandonne_ni_efface_ni_reecrit(self):
        """Un caissier supprimait un ticket abandonné, effaçait sa marque, ou vidait la liste des lignes effacées
        d'une vente payée."""
        abandon = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 3)],
                                etat="cancel", employee_id=self.dara.id, chantrea_abandon=True,
                                chantrea_abandon_le=fields.Datetime.to_string(fields.Datetime.now()),
                                chantrea_lignes_effacees='[{"product": "Paracetamol", "qty": 2}]')
        self.assertTrue(abandon.chantrea_abandon)
        with self.assertRaises(AccessError):
            self.caissier(abandon).write({"chantrea_abandon": False})
        with self.assertRaises(UserError):
            self.caissier(abandon).unlink()
        with self.assertRaises(UserError):
            self.caissier(abandon.lines).unlink()
        payee = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])],
                              chantrea_lignes_effacees='[{"product": "Amoxicillin", "qty": 1}]')
        with self.assertRaises(AccessError):
            self.caissier(payee).write({"chantrea_lignes_effacees": "[]"})
        self.assertEqual(payee.chantrea_nb_lignes_effacees, 1)

    def test_s81_date_a_venir_et_retard(self):
        """Une vente datée de 2099 n'était jamais « en retard » (jamais dans le résumé des managers)."""
        vente = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])],
                              date_order="2099-01-01 08:00:00")
        self.assertIn("autre", vente.chantrea_ecart_ids.mapped("cause"))
        self.env.flush_all()
        self.env.cr.execute("UPDATE pos_order SET create_date = %s WHERE id = %s",
                            [fields.Datetime.now() - timedelta(days=10), vente.id])
        vente.invalidate_recordset(["create_date", "chantrea_en_retard"])
        self.assertTrue(vente.chantrea_en_retard, "retard compté depuis la réception")

    def test_s82_vente_verifiee_une_seule_fois(self):
        """Une vente déjà vérifiée (« signalée » par un manager) se revérifiait, sa conclusion écrasée."""
        vente = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])],
                              employee_id=self.dara.id)
        vente.with_env(self.en_tant_que(self.manager))._chantrea_marquer_verifiees("signalee", "Ministère prévenu")
        with self.assertRaises(UserError):
            vente.with_env(self.en_tant_que(self.pharmacien_pp))._chantrea_marquer_verifiees("justifiee", "RAS")
        self.assertEqual(vente.chantrea_conclusion, "signalee")

    def test_s83_vente_payee_hors_de_la_caisse(self):
        """Une vente créée « payée » par un appel direct, ou passée de brouillon à payée, échappait aux contrôles."""
        Vente = self.env["pos.order"].with_env(self.en_tant_que(self.caissier_pp))
        valeurs = {"session_id": self.session.id, "amount_tax": 0, "amount_total": 0.1, "amount_paid": 0.1,
                   "amount_return": 0, "lines": [(0, 0, {"product_id": self.diazepam.id, "qty": 1,
                                                         "price_unit": 0.1, "price_subtotal": 0.1,
                                                         "price_subtotal_incl": 0.1})]}
        with self.assertRaises(AccessError):
            Vente.create(dict(valeurs, state="paid"))
        brouillon = Vente.create(valeurs)
        with self.assertRaises(AccessError):
            brouillon.write({"state": "paid"})
        # Payée par le bouton de paiement du back-office : contrôlée comme une vente de la caisse.
        self.env["pos.payment"].create({"pos_order_id": brouillon.id, "payment_method_id": self.especes.id,
                                        "amount": 0.1})
        brouillon.action_pos_order_paid()
        self.assertTrue(brouillon.chantrea_a_verifier, "stupéfiant sans délivrance, signalé")
