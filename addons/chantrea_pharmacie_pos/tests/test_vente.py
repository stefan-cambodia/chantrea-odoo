"""Ventes reçues de la caisse : délivrances enregistrées, écarts signalés sans refuser la vente (D10)."""
import uuid

from odoo import fields
from odoo.tests import tagged

from .common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestVente(CaissePharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.especes = cls.caisse.payment_method_ids.filtered("is_cash_count")[:1]

    def setUp(self):
        super().setUp()
        self.session = self.ouvrir_session()

    def ligne(self, produit, lot, quantite=1, delivrance_uuid=None):
        valeurs = {"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": quantite,
                   "price_unit": produit.list_price, "price_subtotal": produit.list_price * quantite,
                   "price_subtotal_incl": produit.list_price * quantite, "tax_ids": [],
                   "pack_lot_ids": [[0, 0, {"lot_name": lot.name}]]}
        return valeurs, delivrance_uuid

    def delivrance(self, **valeurs):
        return {"uuid": str(uuid.uuid4()), "type": "ordonnance", "patient_nom": "Sok (test)",
                "prescripteur_nom": "Dr Chan", "date_ordonnance": fields.Date.today(),
                "numero_ordonnance": "RX-1", "employe_validateur_id": self.sokha.id,
                "date_validation": fields.Datetime.now(), **valeurs}

    def commande(self, lignes, delivrances=(), etat="paid", uuid_commande=None):
        total = sum(l["price_subtotal_incl"] for l, _d in lignes)
        correspondances = {l["uuid"]: {"chantrea_delivrance_id": d} for l, d in lignes if d}
        valeurs = {
            "uuid": uuid_commande or str(uuid.uuid4()), "name": "Commande test", "session_id": self.session.id,
            "user_id": self.env.uid, "pricelist_id": self.caisse.pricelist_id.id,
            "date_order": fields.Datetime.to_string(fields.Datetime.now()), "state": etat,
            "amount_total": total, "amount_tax": 0.0, "amount_paid": total if etat == "paid" else 0,
            "amount_return": 0.0,
            # Listes (et non tuples), comme le JSON envoyé par la caisse.
            "lines": [[0, 0, dict(l)] for l, _d in lignes],
            "payment_ids": [[0, 0, {"payment_method_id": self.especes.id, "amount": total,
                                    "name": fields.Datetime.now()}]] if etat == "paid" else [],
            "chantrea_delivrance_ids": [[0, 0, dict(d)] for d in delivrances],
            "relations_uuid_mapping": {"pos.order.line": correspondances} if correspondances else {},
        }
        resultat = self.env["pos.order"].with_company(self.pp.company_id).sync_from_ui([valeurs])
        return self.env["pos.order"].browse(resultat["pos.order"][0]["id"])

    def activites(self, commande):
        """Rappels « vérifier la vente » sur la fiche de la pharmacie."""
        return self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
            ("summary", "ilike", commande.name)])

    def test_vente_libre(self):
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PROCHE")])])
        self.assertEqual(commande.state, "paid")
        self.assertFalse(commande.chantrea_a_verifier)
        self.assertFalse(self.activites(commande))

    def test_vente_sur_ordonnance(self):
        delivrance = self.delivrance()
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "PROCHE")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        enregistree = commande.chantrea_delivrance_ids
        self.assertEqual(len(enregistree), 1)
        self.assertEqual(commande.lines.chantrea_delivrance_id, enregistree, "ligne reliée par son uuid")
        self.assertEqual(enregistree.employe_validateur_id, self.sokha)
        self.assertEqual(enregistree.pharmacie_id, self.pp)
        self.assertEqual(enregistree.company_id, self.pp.company_id)
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_ordonnance_facultative_par_defaut(self):
        """Au Cambodge, l'ordonnance n'est souvent pas présentée : par défaut, vente sans ordonnance
        acceptée sans écart (D33) ; les stupéfiants restent sur ordonnance."""
        self.assertEqual(self.env.company.root_id.chantrea_ordonnance_mode, "facultative")
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")])])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        self.assertIn("without a prescription", commande.chantrea_anomalie)

    def test_stupefiants_sans_controle_si_desactive(self):
        self.env.company.root_id.write({"chantrea_ordonnance_mode": "aucune", "chantrea_stupefiant_ordonnance": False})
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")])])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_ordonnance_manquante_signalee_sans_refuser_la_vente(self):
        """Ordonnance obligatoire, vente faite hors ligne sans ordonnance : enregistrée, mais signalée."""
        self.env.company.root_id.chantrea_ordonnance_mode = "obligatoire"
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")])])
        self.assertEqual(commande.state, "paid")
        self.assertTrue(commande.chantrea_a_verifier)
        self.assertIn("without a prescription", commande.chantrea_anomalie)
        activite = self.activites(commande)
        self.assertEqual(activite.user_id, self.pharmacien_pp, "pour le pharmacien responsable")
        self.assertIn("without a prescription", commande.message_ids[:1].body)

    def test_stupefiant_jamais_sur_derogation(self):
        delivrance = self.delivrance(type="derogation", motif_derogation="Patient connu")
        commande = self.commande([self.ligne(self.diazepam, self.lots[(self.diazepam, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertIn("narcotic or psychotropic sold on an exception", commande.chantrea_anomalie)

    def test_validation_par_un_non_pharmacien(self):
        delivrance = self.delivrance(employe_validateur_id=self.dara.id)
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertIn("not approved by a pharmacist", commande.chantrea_anomalie)

    def test_derogation_motivee_acceptee(self):
        delivrance = self.delivrance(type="derogation", motif_derogation="Renouvellement, patient suivi",
                                     numero_ordonnance=False, prescripteur_nom=False, date_ordonnance=False)
        commande = self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")],
                                             delivrance_uuid=delivrance["uuid"])], [delivrance])
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_lot_perime_signale(self):
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "PERIME")])])
        self.assertIn("was expired when sold", commande.chantrea_anomalie)

    def test_visa_en_blocage(self):
        self.env.company.root_id.chantrea_controle_visa = "blocage"
        self.paracetamol.chantrea_visa_numero = False
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        self.assertIn("valid Ministry registration", commande.chantrea_anomalie)

    def test_brouillon_renvoye_sans_doublon(self):
        """Commande brouillon synchronisée deux fois (hors ligne puis en ligne) : une seule délivrance."""
        delivrance = self.delivrance()
        ligne = self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], delivrance_uuid=delivrance["uuid"])
        uuid_commande = str(uuid.uuid4())
        self.commande([ligne], [delivrance], etat="draft", uuid_commande=uuid_commande)
        commande = self.commande([ligne], [dict(delivrance, numero_ordonnance="RX-2")], uuid_commande=uuid_commande)
        self.assertEqual(len(commande.chantrea_delivrance_ids), 1)
        self.assertEqual(commande.chantrea_delivrance_ids.numero_ordonnance, "RX-2")
        self.assertEqual(commande.state, "paid")
