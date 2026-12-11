"""Pharmacie de Phnom Penh avec une caisse, deux pharmaciens, un caissier et des médicaments en lots."""
import uuid
from datetime import timedelta

from odoo import fields

from odoo.addons.chantrea_pharmacie.tests.common import PharmacieCase
from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation


class CaissePharmacieCase(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.company.root_id.city = "Phnom Penh"  # ville du commerçant (KHQR)
        cls.caisse = cls.env["pos.config"].browse(cls.pp.action_nouvelle_caisse()["res_id"])
        Employe = cls.env["hr.employee"]
        cls.sokha = Employe.create({"name": "Sokha (pharmacien test)", "company_id": cls.pp.company_id.id,
                                    "chantrea_pharmacien": True, "pin": "1111", "user_id": cls.pharmacien_pp.id,
                                    "chantrea_code_validation": "135790"})
        cls.dara = Employe.create({"name": "Dara (caissier test)", "company_id": cls.pp.company_id.id,
                                   "pin": "2222", "user_id": cls.caissier_pp.id})
        cls.pp.pharmacien_responsable_id = cls.sokha
        if "hr.attendance" in cls.env:
            # Pharmacie en service : pharmacien et caissier pointés (lot 21, D103, D104, chantrea_pharmacie_equipes),
            # sinon la caisse bloque les médicaments et propose de pointer à la connexion.
            cls.pointage_sokha, cls.pointage_dara = cls.pointer(cls.sokha), cls.pointer(cls.dara)
        Produit = cls.env["product.template"]
        cls.paracetamol = Produit.create({"name": "Paracetamol 500 mg (test)", "chantrea_medicament": True,
                                          "list_price": 0.05, "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                          "chantrea_visa_numero": "V-1"}).product_variant_id
        cls.amoxicilline = Produit.create({"name": "Amoxicillin 500 mg (test)", "chantrea_medicament": True,
                                           "chantrea_delivrance": "ordonnance", "list_price": 0.10,
                                           "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                           "chantrea_visa_numero": "V-2"}).product_variant_id
        cls.diazepam = Produit.create({"name": "Diazepam 5 mg (test)", "chantrea_medicament": True,
                                       "chantrea_delivrance": "stupefiant", "list_price": 0.07,
                                       "available_in_pos": True, "taxes_id": [(5, 0, 0)],
                                       "chantrea_visa_numero": "V-3"}).product_variant_id
        maintenant = fields.Datetime.now()
        cls.lots = {}
        for produit in (cls.paracetamol, cls.amoxicilline, cls.diazepam):
            for nom, jours, quantite in (("PERIME", -5, 50), ("PROCHE", 20, 30), ("LOIN", 400, 100)):
                cle = f"{produit.default_code or produit.id}-{nom}"
                lot = cls.env["stock.lot"].create({"name": cle, "product_id": produit.id,
                                                   "expiration_date": maintenant + timedelta(days=jours)})
                cls.env["stock.quant"]._update_available_quantity(
                    produit, cls.pp.warehouse_id.lot_stock_id, quantite, lot_id=lot)
                cls.lots[(produit, nom)] = lot

    @classmethod
    def pointer(cls, employe):
        """Employé pointé (lot 21) : la caisse ne lui propose pas de pointer à la connexion."""
        if "hr.attendance" in cls.env:
            return cls.env["hr.attendance"].create({"employee_id": employe.id,
                                                   "check_in": fields.Datetime.now() - timedelta(hours=1)})

    def ouvrir_session(self):
        self.caisse.with_company(self.pp.company_id).open_ui()
        session = self.caisse.current_session_id
        session.set_opening_control(0, None)
        return session


class VenteCaisseCase(CaissePharmacieCase):
    """Ventes envoyées au serveur comme par la caisse (sync_from_ui), session ouverte."""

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

    def delivrance(self, verifiee=True, **valeurs):
        """Délivrance saisie à la caisse ; vérifiée = code du pharmacien vérifié par le serveur (jeton, D43)."""
        delivrance = {"uuid": str(uuid.uuid4()), "type": "ordonnance", "patient_nom": "Sok (test)",
                      "prescripteur_nom": "Dr Chan", "date_ordonnance": fields.Date.today(),
                      "numero_ordonnance": "RX-1", "employe_validateur_id": self.sokha.id,
                      "date_validation": fields.Datetime.now(), **valeurs}
        if verifiee:
            delivrance["jeton_validation"] = jeton_validation(
                self.env, delivrance["uuid"], delivrance["employe_validateur_id"])
        return delivrance

    def commande(self, lignes, delivrances=(), etat="paid", uuid_commande=None, **champs):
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
            **champs,
        }
        resultat = self.env["pos.order"].with_company(self.pp.company_id).sync_from_ui([valeurs])
        return self.env["pos.order"].browse(resultat["pos.order"][0]["id"])

    def activites(self, commande):
        """Rappels « vérifier la vente » sur la fiche de la pharmacie : il n'y en a plus depuis le lot 25 (D121)."""
        return self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
            ("summary", "ilike", commande.name)])
