"""CamInv (lot 18, D94), contre un faux serveur : inactif sans connexion, connexion (état anti-falsification),
facture et avoir UBL, envoi, refus, jeton renouvelé, statuts relevés, pas de retour en brouillon, QR sur la facture."""
import base64
from datetime import timedelta
from unittest.mock import patch

from lxml import etree

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.chantrea_kh_caminv.models.client import ClientCamInv

NS = {"cbc": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
      "cac": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"}


class FauxCamInv:
    """Répond comme CamInv d'après la documentation ; garde les appels."""

    def __init__(self):
        self.appels, self.documents, self.refuser, self.statuts, self.releve = [], [], False, {}, []

    def __call__(self, client, methode, chemin, entetes, json=None, params=None):
        self.appels.append((methode, chemin, entetes.get("Authorization", "").split(" ")[0], json, params))
        if chemin == "/api/v1/configure/configure-redirect-url":
            return 200, {"message": "ok"}
        if chemin == "/api/v1/auth/authorize/connect":
            if json["auth_token"] != "jeton-portail":
                return 401, {"message": "invalid auth token"}
            return 200, {"access_token": "acces-1", "refresh_token": "renouv-1", "business_info": {
                "endpoint_id": "KHUID00000017", "tin": "K001-900000017", "company_name_en": "Test Pharmacy"}}
        if chemin == "/api/v1/auth/token":
            return 200, {"token": "acces-2", "token_type": "Bearer", "expire_in": 900}
        if chemin == "/api/v1/document":
            valides, refuses = [], []
            for index, doc in enumerate(json["documents"]):
                self.documents.append((doc["document_type"], base64.b64decode(doc["document"])))
                if self.refuser:
                    refuses.append({"index": index, "message": "Invalid TaxTotal"})
                else:
                    numero = f"doc-{len(self.documents)}"
                    valides.append({"index": index, "document_id": numero,
                                    "verification_link": f"https://verify.example/verification?data={numero}"})
            return 200, {"valid_documents": valides, "failed_documents": refuses}
        if chemin == "/api/v1/document/poll":
            return 200, self.releve
        if chemin.startswith("/api/v1/document/"):
            numero = chemin.rsplit("/", 1)[1]
            return 200, {"document_id": numero, "status": self.statuts.get(numero, "VALID")}
        return 404, {"message": "not found"}


class CamInvCase(TransactionCase):
    """Société, taxe, clients et faux serveur CamInv (aussi pour tests/test_audit_lot20.py)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.societe = cls.env.company.root_id
        cls.societe.write({"chantrea_caminv_client_id": "client-test", "chantrea_caminv_client_secret": "secret-test",
                           "chantrea_caminv_url": "https://caminv.test"})
        khr = cls.env.ref("base.KHR")
        cls.env["res.currency.rate"].create({"currency_id": khr.id, "name": "2026-11-01", "rate": 4100,
                                             "company_id": cls.societe.id, "chantrea_source": "gdt"})
        cls.taxe = cls.env["account.tax"].create({"name": "TVA 10 % (test CamInv)", "amount": 10.0,
                                                  "amount_type": "percent", "type_tax_use": "sale",
                                                  "company_id": cls.societe.id})
        cls.clinique = cls.env["res.partner"].create({"name": "Clinique (test CamInv)", "vat": "K001-900000042",
                                                      "is_company": True, "city": "Kampot"})
        cls.patient = cls.env["res.partner"].create({"name": "Patient (test CamInv)"})

    def setUp(self):
        super().setUp()
        self.faux = FauxCamInv()
        self.patch = patch.object(ClientCamInv, "_appel", new=lambda client, *a, **k: self.faux(client, *a, **k))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def connecter(self):
        self.societe.write({"chantrea_caminv_endpoint_id": "KHUID00000017", "chantrea_caminv_tin": "K001-900000017",
                            "chantrea_caminv_renouvellement": "renouv-1", "chantrea_caminv_jeton": "acces-1",
                            "chantrea_caminv_jeton_expire": fields.Datetime.now() + timedelta(minutes=10)})

    def facture(self, client, prix=100.0, quantite=2, type_="out_invoice", valider=True):
        facture = self.env["account.move"].create({
            "move_type": type_, "partner_id": client.id, "invoice_date": "2026-11-21",
            "invoice_line_ids": [(0, 0, {"name": "Saline 0.9 %", "quantity": quantite, "price_unit": prix,
                                         "tax_ids": [(6, 0, self.taxe.ids)]})]})
        if valider:
            facture.action_post()
        return facture

    def xml(self, index=-1):
        return etree.fromstring(self.faux.documents[index][1])


@tagged("post_install", "-at_install", "chantrea")
class TestCamInv(CamInvCase):

    def test_inactif_sans_connexion(self):
        facture = self.facture(self.clinique)
        self.assertFalse(facture.chantrea_caminv_etat)
        self.env["account.move"]._chantrea_caminv_cron()
        self.assertFalse(self.faux.appels)

    def test_connexion(self):
        action = self.societe.action_chantrea_caminv_connecter()
        self.assertEqual(self.faux.appels[0][:3], ("POST", "/api/v1/configure/configure-redirect-url", "Basic"))
        self.assertIn("/chantrea_caminv/retour", self.faux.appels[0][3]["white_list_redirect_urls"][0])
        self.assertIn("https://caminv.test/connect?client_id=client-test", action["url"])
        etat = self.societe.chantrea_caminv_etat_connexion
        with self.assertRaises(UserError):
            self.societe._chantrea_caminv_retour("jeton-portail", "faux-etat")
        self.assertFalse(self.societe.chantrea_caminv_actif)
        self.societe._chantrea_caminv_retour("jeton-portail", etat)
        self.assertTrue(self.societe.chantrea_caminv_actif)
        self.assertEqual((self.societe.chantrea_caminv_endpoint_id, self.societe.chantrea_caminv_nom),
                         ("KHUID00000017", "Test Pharmacy"))
        with self.assertRaises(UserError):  # état à usage unique
            self.societe._chantrea_caminv_retour("jeton-portail", etat)

    def test_envoi_facture_ubl(self):
        self.connecter()
        facture = self.facture(self.clinique)
        sans_tva = self.facture(self.patient)
        self.assertEqual(facture.chantrea_caminv_etat, "a_envoyer")
        self.assertFalse(sans_tva.chantrea_caminv_etat, "client sans numéro de TVA : pas concerné (B2C)")
        self.societe.chantrea_caminv_jeton_expire = fields.Datetime.now()  # jeton expiré : renouvelé
        self.env["account.move"]._chantrea_caminv_cron()
        renouvellement = next(a for a in self.faux.appels if a[1] == "/api/v1/auth/token")
        self.assertEqual((renouvellement[2], renouvellement[3]), ("Basic", {"refresh_token": "renouv-1"}))
        envoi = next(a for a in self.faux.appels if a[1] == "/api/v1/document")
        self.assertEqual(envoi[2], "Bearer")
        self.assertEqual(len(self.faux.documents), 1)
        self.assertEqual((facture.chantrea_caminv_etat, facture.chantrea_caminv_statut), ("envoye", "VALID"))
        self.assertEqual(facture.chantrea_caminv_document_id, "doc-1")
        self.assertTrue(self.env["ir.attachment"].search_count([("res_model", "=", "account.move"),
                                                                ("res_id", "=", facture.id),
                                                                ("name", "like", "_caminv.xml")]))
        xml = self.xml()
        self.assertEqual(etree.QName(xml).localname, "Invoice")
        self.assertEqual(xml.findtext("cbc:ID", namespaces=NS), facture.name)
        self.assertEqual(xml.findtext("cbc:InvoiceTypeCode", namespaces=NS), "388")
        self.assertEqual(xml.findtext("cbc:DocumentCurrencyCode", namespaces=NS), "USD")
        self.assertTrue(facture.chantrea_taux_khr)
        self.assertEqual(xml.findtext("cac:TaxExchangeRate/cbc:CalculationRate", namespaces=NS),
                         f"{facture.chantrea_taux_khr:g}")
        self.assertEqual(xml.findtext("cac:AccountingSupplierParty/cac:Party/cbc:EndpointID", namespaces=NS),
                         "KHUID00000017")
        self.assertEqual(xml.findtext("cac:AccountingCustomerParty/cac:Party/cac:PartyTaxScheme/cbc:CompanyID",
                                      namespaces=NS), "K001-900000042")
        self.assertEqual(xml.findtext("cac:TaxTotal/cbc:TaxAmount", namespaces=NS), "20.00")
        self.assertEqual(xml.findtext("cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/cbc:ID", namespaces=NS), "S")
        self.assertEqual(xml.findtext("cac:LegalMonetaryTotal/cbc:PayableAmount", namespaces=NS), "220.00")
        ligne = xml.find("cac:InvoiceLine", namespaces=NS)
        self.assertEqual(ligne.findtext("cbc:InvoicedQuantity", namespaces=NS), "2")
        self.assertEqual(ligne.findtext("cac:Price/cbc:PriceAmount", namespaces=NS), "100.0000")
        # Ordre UBL : fournisseur avant client, totaux avant les lignes.
        ordre = [etree.QName(e).localname for e in xml]
        self.assertLess(ordre.index("AccountingSupplierParty"), ordre.index("AccountingCustomerParty"))
        self.assertLess(ordre.index("TaxExchangeRate"), ordre.index("TaxTotal"))
        self.assertLess(ordre.index("LegalMonetaryTotal"), ordre.index("InvoiceLine"))
        # Envoyée : plus de retour en brouillon ; QR de vérification sur la facture imprimée.
        with self.assertRaises(UserError):
            facture.button_draft()
        html = self.env["ir.actions.report"]._render_qweb_html("account.account_invoices", facture.ids)[0].decode()
        self.assertIn("barcode_type=QR", html)
        self.assertIn("verify.example", html)

    def test_avoir_reference_la_facture(self):
        self.connecter()
        facture = self.facture(self.clinique)
        facture.action_chantrea_caminv_envoyer()
        avoir = facture._reverse_moves([{"ref": "Damaged boxes"}])
        avoir.action_post()
        self.assertEqual(avoir.chantrea_caminv_etat, "a_envoyer")
        avoir.action_chantrea_caminv_envoyer()
        xml = self.xml()
        self.assertEqual(etree.QName(xml).localname, "CreditNote")
        self.assertEqual(self.faux.documents[-1][0], "CREDIT_NOTE")
        self.assertEqual(xml.findtext("cbc:Note", namespaces=NS), "Damaged boxes")
        reference = "cac:BillingReference/cac:InvoiceDocumentReference/"
        self.assertEqual(xml.findtext(reference + "cbc:ID", namespaces=NS), facture.name)
        self.assertEqual(xml.findtext(reference + "cbc:UUID", namespaces=NS), "doc-1")
        self.assertTrue(xml.findall("cac:CreditNoteLine", namespaces=NS))

    def test_refus_puis_renvoi(self):
        self.connecter()
        facture = self.facture(self.clinique)
        self.faux.refuser = True
        facture.action_chantrea_caminv_envoyer()
        self.assertEqual((facture.chantrea_caminv_etat, facture.chantrea_caminv_message),
                         ("refuse", "Invalid TaxTotal"))
        self.assertFalse(facture.chantrea_caminv_document_id)
        self.faux.refuser = False
        facture.action_chantrea_caminv_envoyer()
        self.assertEqual(facture.chantrea_caminv_etat, "envoye")
        self.assertFalse(facture.chantrea_caminv_message)

    def test_statuts_releves(self):
        self.connecter()
        facture = self.facture(self.clinique)
        facture.action_chantrea_caminv_envoyer()
        self.faux.releve = [{"document_id": "doc-1", "updated_at": "2026-11-22T08:00:00", "type": "SEND"}]
        self.faux.statuts["doc-1"] = "ACCEPTED"
        self.env["account.move"]._chantrea_caminv_cron()
        self.assertEqual(facture.chantrea_caminv_statut, "ACCEPTED")
        self.assertTrue(self.societe.chantrea_caminv_derniere_releve)
        self.faux.statuts["doc-1"] = "PAID"
        facture.action_chantrea_caminv_statut()
        self.assertEqual(facture.chantrea_caminv_statut, "PAID")

    def test_deconnexion(self):
        self.connecter()
        self.societe.action_chantrea_caminv_deconnecter()
        self.assertFalse(self.societe.chantrea_caminv_actif)
        self.assertFalse(self.facture(self.clinique).chantrea_caminv_etat)
