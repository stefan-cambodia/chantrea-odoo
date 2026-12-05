"""T7001 et WT003 (lot 18, D88 à D92) : cases, ventes classées selon l'acheteur, riels, acompte, annexe par branche,
validation et verrouillage, crédit reporté, livres Excel, droits."""
import io
import zipfile
from datetime import date

from odoo import Command
from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, new_test_user, tagged

MOIS = date(2025, 3, 1)


class DeclarationsCase(TransactionCase):
    """Société, branche, taxes, partenaires et factures du mois (aussi pour tests/test_audit_lot20.py)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere = cls.env.company.root_id
        if cls.mere.chart_template != "kh":
            cls.skipTest(cls, "Société sans plan comptable cambodgien")
        cls.branche = cls.env["res.company"].create({"name": "Branche (test T7001)", "parent_id": cls.mere.id,
                                                   "country_id": cls.env.ref("base.kh").id})
        cls.env.user.company_ids |= cls.branche
        khr = cls.env.ref("base.KHR")
        for jour, taux in ((date(2025, 2, 25), 4000), (date(2025, 3, 31), 4020)):
            cls.env["res.currency.rate"].create({"currency_id": khr.id, "name": jour, "rate": taux,
                                                 "company_id": cls.mere.id, "chantrea_source": "gdt"})
        modele = cls.env["account.chart.template"].with_company(cls.mere)
        cls.tva_vente = modele.ref("l10n_kh_tax_sale_10_m_t")
        cls.tva_achat = modele.ref("l10n_kh_tax_purchase_10_m")
        cls.assujetti = cls.env["res.partner"].create({"name": "Clinique assujettie", "vat": "K001-901234567",
                                                       "is_company": True})
        cls.particulier = cls.env["res.partner"].create({"name": "Patient sans TVA"})
        # Branche créée à la main : pas de compte client par défaut (une pharmacie en reçoit un à sa création).
        cls.particulier.with_company(cls.branche).property_account_receivable_id = \
            cls.particulier.with_company(cls.mere).property_account_receivable_id
        cls.fournisseur = cls.env["res.partner"].create({"name": "Grossiste", "vat": "K002-100000001",
                                                         "is_company": True})

    def facture(self, partenaire, montant, taxe, type_="out_invoice", societe=None, jour=date(2025, 3, 10),
                taux=0.0):
        valeurs = {"move_type": type_, "partner_id": partenaire.id, "invoice_date": jour,
                   "invoice_date_due": jour,
                   "invoice_line_ids": [Command.create({"name": "Médicaments", "quantity": 1, "price_unit": montant,
                                                        "tax_ids": [Command.set(taxe.ids)]})]}
        if taux:
            valeurs["chantrea_taux_khr"] = taux
        facture = self.env["account.move"].with_company(societe or self.mere).create(valeurs)
        facture.action_post()
        return facture

    def declaration(self, mois=MOIS, type_="t7001"):
        declaration = self.env["chantrea.declaration.fiscale"].create({"type": type_, "mois": mois})
        declaration.action_calculer()
        return declaration

    def case(self, declaration, code, colonne="tax", branche=None):
        lignes = (declaration.annexe_ids if branche else declaration.ligne_ids)
        ligne = lignes.filtered(lambda l: l.code == code and (not branche or l.branche_id == branche))
        return getattr(ligne, f"{'taxe' if colonne == 'tax' else 'montant'}_khr") if ligne else 0.0

    def ventes_du_mois(self):
        # Même taxe « assujetti » partout : la case dépend de l'acheteur (D89).
        self.facture(self.assujetti, 100.0, self.tva_vente, taux=4050)  # taux saisi sur la facture : prioritaire
        self.facture(self.particulier, 50.0, self.tva_vente)
        self.facture(self.particulier, 30.0, self.tva_vente, societe=self.branche)
        # Facture fournisseur : Odoo la passe en comptabilité au dernier jour du mois (taux du 31/03 : 4 020).
        self.facture(self.fournisseur, 40.0, self.tva_achat, type_="in_invoice")



@tagged("post_install", "-at_install", "chantrea")
class TestDeclarations(DeclarationsCase):

    def test_t7001_cases_et_riels(self):
        self.ventes_du_mois()
        d = self.declaration()
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1A", "balance"), 405000)  # 100 $ × 4 050
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1A"), 40500)
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1B", "balance"), 320000)  # (50 + 30) $ × 4 000
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1B"), 32000)
        self.assertEqual(self.case(d, "KH_T7001_3_2_1_1A", "balance"), 160800)
        self.assertEqual(self.case(d, "KH_T7001_3_2_1_T"), 16080)
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_T"), 72500)
        self.assertEqual(self.case(d, "KH_T7001_3_2_TA"), 56420)  # TVA à payer
        self.assertEqual(self.case(d, "KH_T7001_3_2_TB"), 0)  # pas de crédit (if_above 0)
        self.assertEqual(self.case(d, "KH_T7001_2_1"), 56420)
        self.assertEqual(d.taux_fin, 4020)
        # Annexe : la branche seule.
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1B", "balance", branche=self.branche), 120000)
        self.assertFalse(d.annexe_ids.filtered(lambda l: l.code == "KH_T7001_3_2_2_1A" and l.branche_id == self.branche))
        # La société mère a aussi sa part de l'annexe (ses propres ventes).
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1A", "balance", branche=self.mere), 405000)
        # Détail d'une case : les lignes de la facture de la clinique seulement.
        detail = d.ligne_ids.filtered(lambda l: l.code == "KH_T7001_3_2_2_1A").action_detail()
        lignes = self.env["account.move.line"].search(detail["domain"])
        self.assertEqual(lignes.move_id.partner_id, self.assujetti)

    def test_numero_de_tva_ecrit_dans_la_transaction(self):
        """Le calcul (requête directe) voit un numéro de TVA écrit juste avant, sans enregistrement explicite."""
        self.facture(self.particulier, 50.0, self.tva_vente)
        self.particulier.vat = "K001-900000099"
        d = self.declaration()
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1A", "balance"), 200000)
        self.assertEqual(self.case(d, "KH_T7001_3_2_2_1B", "balance"), 0)

    def test_acompte_et_credit_reporte(self):
        self.ventes_du_mois()
        d = self.declaration()
        self.assertEqual((d.chiffre_affaires_usd, d.chiffre_affaires_khr), (180.0, 725000))
        self.assertEqual(d.acompte_taux, 1.0)
        self.assertEqual(d.acompte_khr, 7250)
        self.assertEqual(self.case(d, "KH_T7001_3_1_3"), 7250)
        self.assertEqual(self.case(d, "KH_T7001_2_3"), 7250)
        # Crédit du mois précédent saisi à la main (plus grand que l'acompte) : crédit reporté.
        d.credit_precedent_khr = 10000
        d.acompte_khr = 7000  # corrigé à la main : gardé au recalcul
        d.action_calculer()
        self.assertEqual(d.acompte_khr, 7000)
        self.assertEqual(self.case(d, "KH_T7001_3_1_4"), 3000)
        self.assertEqual(self.case(d, "KH_T7001_2_3"), 0)
        d.action_valider()
        self.assertEqual(d.state, "done")
        self.assertEqual(self.mere.tax_lock_date, date(2025, 3, 31))
        with self.assertRaises(UserError):
            d.autres_taxes_khr = 5
        suivante = self.env["chantrea.declaration.fiscale"].create({"type": "t7001", "mois": date(2025, 4, 1)})
        self.assertEqual(suivante.credit_precedent_khr, 3000)
        with self.assertRaises(UserError):
            d.unlink()
        d.action_brouillon()
        self.assertEqual(d.state, "draft")

    def test_une_par_mois_et_taux_manquant(self):
        self.declaration()
        with self.assertRaises(UserError), self.env.cr.savepoint():
            self.env["chantrea.declaration.fiscale"].create({"type": "t7001", "mois": date(2025, 3, 15)})
        # Aucun taux avant février 2025 dans ce test ? Il peut en exister d'autres dans la base : on vérifie la règle
        # sur une date antérieure à tout taux.
        premier = self.env["res.currency.rate"].search([("currency_id", "=", self.env.ref("base.KHR").id)],
                                                       order="name", limit=1).name
        avant = date(premier.year - 1, 1, 1)
        with self.assertRaises(UserError):
            self.declaration(mois=avant)

    def test_wt003_et_livres(self):
        self.ventes_du_mois()
        wt = self.declaration(type_="wt003")
        self.assertTrue(wt.ligne_ids)
        self.assertEqual(self.case(wt, "KH_WT003_WHT_1"), 0)
        d = self.declaration()
        livres = d._lignes_livres()
        self.assertEqual(len(livres["ventes"]), 3)
        self.assertEqual(len(livres["achats"]), 1)
        clinique = next(l for l in livres["ventes"] if l["partenaire"] == "Clinique assujettie")
        self.assertEqual((clinique["base"], clinique["tva"], clinique["tva_khr"], clinique["total_khr"]),
                         (100.0, 10.0, 40500, 445500))
        self.assertIn("Taxable Person", clinique["categorie"])
        patient = next(l for l in livres["ventes"] if l["partenaire"] == "Patient sans TVA")
        self.assertIn("Non-Taxable Person", patient["categorie"])
        fichier = d._fichier_livres()
        with zipfile.ZipFile(io.BytesIO(fichier)) as classeur:
            self.assertIn("xl/worksheets/sheet2.xml", classeur.namelist())
        action = d.action_livres()
        self.assertIn("/web/content/", action["url"])

    def test_droits(self):
        facturiere = new_test_user(self.env, login="facturiere_t7001", groups="account.group_account_invoice")
        with self.assertRaises(AccessError):
            self.env["chantrea.declaration.fiscale"].with_user(facturiere).create({"type": "t7001", "mois": MOIS})
        comptable = new_test_user(self.env, login="comptable_t7001", groups="account.group_account_manager")
        d = self.env["chantrea.declaration.fiscale"].with_user(comptable).create({"type": "t7001", "mois": MOIS})
        self.assertEqual(d.company_id, comptable.company_id.root_id)
        lecteur = new_test_user(self.env, login="lecteur_t7001", groups="account.group_account_readonly")
        with self.assertRaises(AccessError):
            d.with_user(lecteur).action_calculer()
