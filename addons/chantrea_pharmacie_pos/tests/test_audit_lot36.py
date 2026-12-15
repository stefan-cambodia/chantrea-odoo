"""Sixième audit de sécurité (lot 36, D153) : âge, grossesse, allaitement du patient et accord pour un médicament
contre-indiqué (lot 34, D149, D151)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import new_test_user, tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot36Caisse(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ibuprofene = cls.env["product.template"].create({
            "name": "Ibuprofen 400 mg (audit 36)", "chantrea_medicament": True, "chantrea_dci": "Ibuprofen",
            "chantrea_grossesse": "contre_indique", "list_price": 0.06, "available_in_pos": True,
            "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-IB36",
        }).product_variant_id
        cls.lot_ibu = cls.env["stock.lot"].create({"name": "IBU-36", "product_id": cls.ibuprofene.id,
                                                   "expiration_date": fields.Datetime.now() + timedelta(days=400)})
        cls.env["stock.quant"]._update_available_quantity(
            cls.ibuprofene, cls.pp.warehouse_id.lot_stock_id, 50, lot_id=cls.lot_ibu)
        cls.patiente = cls.env["res.partner"].create({"name": "Chenda (patiente audit 36)",
                                                      "chantrea_consentement_sante": True})

    def test_s116_sante_lue_par_la_caisse_seulement(self):
        """Âge, grossesse et allaitement envoyés à la caisse : lisibles par tout utilisateur interne (comptable,
        employé sans caisse), comme l'historique des médicaments avant S24. Réservés aux utilisateurs de la caisse."""
        self.patiente.chantrea_terme_grossesse = fields.Date.today() + timedelta(days=90)
        interne = new_test_user(self.env, login="interne_36", groups="base.group_user",
                                company_id=self.pp.company_id.id)
        with self.assertRaises(AccessError):
            self.patiente.with_user(interne).read(["chantrea_sante_pos"])
        self.assertTrue(self.patiente.with_user(self.caissier_pp).read(["chantrea_sante_pos"])[0]
                        ["chantrea_sante_pos"]["enceinte"])

    def test_s121_grossesse_connue_pas_raccourcie_a_la_caisse(self):
        """Un caissier remplaçait le terme connu d'une grossesse par aujourd'hui : effacée le lendemain par la tâche,
        le médicament contre-indiqué passait ensuite sans accord ni écart. Un terme connu (comme une date de
        naissance) ne se change que sur la fiche ; l'allaitement ne se raccourcit pas."""
        terme = fields.Date.today() + timedelta(days=100)
        allaite = fields.Date.today() + timedelta(days=300)
        self.patiente.write({"chantrea_terme_grossesse": terme, "chantrea_allaitement_jusqu": allaite})
        Partenaire = self.env["res.partner"].with_user(self.caissier_pp).with_company(self.pp.company_id)
        Partenaire.chantrea_noter_sante(self.patiente.id, {"terme": fields.Date.to_string(fields.Date.today()),
                                                           "allaite": True})
        self.assertEqual(self.patiente.chantrea_terme_grossesse, terme)
        self.assertEqual(self.patiente.chantrea_allaitement_jusqu, allaite)
        # Terme passé (pas encore effacé par la tâche) : une nouvelle grossesse s'enregistre.
        self.patiente.chantrea_terme_grossesse = fields.Date.today() - timedelta(days=1)
        Partenaire.chantrea_noter_sante(self.patiente.id, {"terme": True})
        self.assertGreater(self.patiente.chantrea_terme_grossesse, fields.Date.today())

    def test_s122_accord_hors_ligne_d_un_pharmacien_seulement(self):
        """Codes non vérifiés par le serveur (réglage « non ») : un employé quelconque nommé par la caisse
        (le caissier lui-même) valait accord pour un médicament contre-indiqué. Il faut un pharmacien de la
        pharmacie, comme pour les délivrances et les remises."""
        self.pp.company_id.root_id.chantrea_validation_serveur = "non"
        self.patiente.chantrea_terme_grossesse = fields.Date.today() + timedelta(days=90)
        produits = str(self.ibuprofene.product_tmpl_id.id)

        def confirmee():
            valeurs, _d = self.ligne(self.ibuprofene, self.lot_ibu)
            valeurs["chantrea_controles"] = "grossesse"
            return [(valeurs, None)]

        par_le_caissier = self.commande(confirmee(), partner_id=self.patiente.id,
                                        chantrea_ci_employe_id=self.dara.id, chantrea_ci_produits=produits)
        self.assertTrue(par_le_caissier.chantrea_ecart_ids.filtered(lambda e: e.cause == "conseil"))
        autre_societe = self.env["hr.employee"].create({"name": "Pharmacien de Siem Reap (audit 36)",
                                                       "company_id": self.sr.company_id.id,
                                                       "chantrea_pharmacien": True})
        d_ailleurs = self.commande(confirmee(), partner_id=self.patiente.id,
                                   chantrea_ci_employe_id=autre_societe.id, chantrea_ci_produits=produits)
        self.assertTrue(d_ailleurs.chantrea_ecart_ids.filtered(lambda e: e.cause == "conseil"))
        par_sokha = self.commande(confirmee(), partner_id=self.patiente.id,
                                  chantrea_ci_employe_id=self.sokha.id, chantrea_ci_produits=produits)
        self.assertFalse(par_sokha.chantrea_ecart_ids.filtered(lambda e: e.cause == "conseil"),
                         par_sokha.chantrea_anomalie)

    def test_s123_consentement_retire_avec_les_donnees(self):
        """Consentement retiré : âge, grossesse et allaitement restaient sur la fiche (les allergies, elles, devaient
        être effacées d'abord)."""
        self.patiente.chantrea_date_naissance = fields.Date.today().replace(year=1990)
        with self.assertRaises(ValidationError):
            self.patiente.chantrea_consentement_sante = False
        self.patiente.write({"chantrea_date_naissance": False, "chantrea_consentement_sante": False})
