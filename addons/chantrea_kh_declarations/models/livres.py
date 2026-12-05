"""Livres des achats et des ventes du mois, en Excel (lot 18, D91).

Une ligne par écriture et par catégorie de la T7001 (catégories lues dans le formulaire de `l10n_kh`) : factures et
avoirs un par un, ventes de caisse par session (une écriture de clôture). Ventes classées selon l'acheteur (D89).
"""
import base64
import io
from collections import defaultdict

import xlsxwriter

from odoo import models

from . import formulaire

SECTIONS = {  # préfixe de code de ligne T7001 → feuille
    "KH_T7001_3_2_1": "achats", "KH_T7001_3_3_1": "achats",
    "KH_T7001_3_2_2": "ventes", "KH_T7001_3_3_2": "ventes",
}
ENTETES = [
    ("Date", "កាលបរិច្ឆេទ", 11), ("Number", "លេខ", 22), ("Reference", "យោង", 18), ("Partner", "ដៃគូ", 30),
    ("VATTIN", "លេខអត្តសញ្ញាណកម្ម អតប", 18), ("Category (T7001)", "ប្រភេទ", 44),
    ("Without VAT (USD)", "មិនរួមអាករ (ដុល្លារ)", 14), ("VAT (USD)", "អាករ (ដុល្លារ)", 12),
    ("Total (USD)", "សរុប (ដុល្លារ)", 14), ("Rate", "អត្រា", 9),
    ("Without VAT (KHR)", "មិនរួមអាករ (រៀល)", 16), ("VAT (KHR)", "អាករ (រៀល)", 14), ("Total (KHR)", "សរុប (រៀល)", 16),
]


class ChantreaDeclarationFiscale(models.Model):
    _inherit = "chantrea.declaration.fiscale"

    def _categories_livres(self):
        """{étiquette: (feuille, catégorie, colonne « base » ou « tva », signe)} d'après le formulaire T7001."""
        categories = {}
        for expression in self.env.ref("l10n_kh.l10n_kh_t7001").line_ids.expression_ids:
            if expression.engine != "tax_tags":
                continue
            ligne = expression.report_line_id
            feuille = next((f for prefixe, f in SECTIONS.items() if ligne.code.startswith(prefixe)), None)
            if not feuille:
                continue
            nom = f"{ligne.parent_id.name.strip()} – {ligne.name.strip()}"
            if ligne.code.startswith("KH_T7001_3_3"):
                nom = f"State charge: {nom}"
            colonne = "base" if expression.label == "balance" else "tva"
            categories[expression.formula.lstrip("-")] = (feuille, nom, colonne,
                                                          -1.0 if expression.formula.startswith("-") else 1.0)
        return categories

    def _lignes_livres(self):
        """{"achats": [...], "ventes": [...]} : une ligne par écriture et catégorie."""
        self.ensure_one()
        societes = self._societes()
        taux = formulaire.Taux(self.env, self.company_id)
        categories = self._categories_livres()
        lignes = formulaire.mouvements_etiquetes(self.env, societes, self.date_debut, self.date_fin,
                                                 self.env.ref("l10n_kh.l10n_kh_t7001").country_id)
        regroupees = defaultdict(lambda: {"base": 0.0, "tva": 0.0})
        for ligne in lignes:
            etiquette = formulaire.etiquette_classee(ligne["etiquette"], ligne["assujetti"])
            if etiquette not in categories:
                continue
            feuille, nom, colonne, signe = categories[etiquette]
            regroupees[(feuille, ligne["move_id"], nom, taux.de_l_ecriture(ligne["taux_document"], ligne["date"]))][
                colonne] += signe * ligne["solde"]
        ecritures = self.env["account.move"].sudo().browse({cle[1] for cle in regroupees}).with_prefetch()
        resultat = {"achats": [], "ventes": []}
        for (feuille, move_id, nom, taux_ecriture), montants in regroupees.items():
            ecriture = ecritures.browse(move_id)
            partenaire = ecriture.partner_id.commercial_partner_id
            base, tva = round(montants["base"], 2), round(montants["tva"], 2)
            tva_khr = formulaire.riel(tva * taux_ecriture)
            total_khr = formulaire.riel((base + tva) * taux_ecriture)
            resultat[feuille].append({
                "date": ecriture.date, "numero": ecriture.name,
                "reference": ecriture.ref or ecriture.invoice_origin or "",
                "partenaire": partenaire.name or "", "tva_partenaire": partenaire.vat or "",
                "categorie": nom, "base": base, "tva": tva, "total": round(base + tva, 2), "taux": taux_ecriture,
                "base_khr": total_khr - tva_khr, "tva_khr": tva_khr, "total_khr": total_khr,
            })
        for feuille in resultat.values():
            feuille.sort(key=lambda l: (l["date"], l["numero"], l["categorie"]))
        return resultat

    def _fichier_livres(self):
        """Classeur Excel (octets) : feuilles « Purchases » et « Sales »."""
        tampon = io.BytesIO()
        # Textes écrits comme du texte : un nom de client « =HYPERLINK(…) » ne devient pas une formule (K5).
        classeur = xlsxwriter.Workbook(tampon, {"in_memory": True, "strings_to_formulas": False,
                                                "strings_to_urls": False})
        gras = classeur.add_format({"bold": True, "text_wrap": True, "valign": "top", "bg_color": "#EEEEEE",
                                    "border": 1})
        date_fmt = classeur.add_format({"num_format": "dd/mm/yyyy"})
        usd = classeur.add_format({"num_format": "#,##0.00"})
        khr = classeur.add_format({"num_format": "#,##0"})
        total_usd = classeur.add_format({"num_format": "#,##0.00", "bold": True, "top": 1})
        total_khr = classeur.add_format({"num_format": "#,##0", "bold": True, "top": 1})
        lignes = self._lignes_livres()
        for cle, titre in (("achats", "Purchases"), ("ventes", "Sales")):
            feuille = classeur.add_worksheet(titre)
            feuille.write(0, 0, f"{self.company_id.name} – {self.company_id.vat or ''} – {titre} "
                                f"{self.date_debut.strftime('%m/%Y')}", classeur.add_format({"bold": True}))
            for colonne, (anglais, khmer, largeur) in enumerate(ENTETES):
                feuille.write(2, colonne, f"{anglais}\n{khmer}", gras)
                feuille.set_column(colonne, colonne, largeur)
            feuille.set_row(2, 32)
            rang = 3
            for ligne in lignes[cle]:
                feuille.write_datetime(rang, 0, ligne["date"], date_fmt)
                for colonne, champ in enumerate(("numero", "reference", "partenaire", "tva_partenaire", "categorie"),
                                                start=1):
                    feuille.write(rang, colonne, ligne[champ])
                for colonne, champ in enumerate(("base", "tva", "total"), start=6):
                    feuille.write_number(rang, colonne, ligne[champ], usd)
                feuille.write_number(rang, 9, ligne["taux"], usd)
                for colonne, champ in enumerate(("base_khr", "tva_khr", "total_khr"), start=10):
                    feuille.write_number(rang, colonne, ligne[champ], khr)
                rang += 1
            if rang > 3:
                feuille.write(rang, 5, "Total", gras)
                for colonne in (6, 7, 8, 10, 11, 12):
                    lettre = xlsxwriter.utility.xl_col_to_name(colonne)
                    feuille.write_formula(rang, colonne, f"=SUM({lettre}4:{lettre}{rang})",
                                          total_khr if colonne >= 10 else total_usd)
            feuille.freeze_panes(3, 0)
        classeur.close()
        return tampon.getvalue()

    def action_livres(self):
        """Télécharge les livres des achats et des ventes du mois (pièce jointe de la déclaration)."""
        self.ensure_one()
        self._verifier_comptable()
        self._verifier_societes()
        piece = self.env["ir.attachment"].create({
            "name": f"Purchases-Sales {self.company_id.name} {self.date_debut.strftime('%Y-%m')}.xlsx",
            "datas": base64.b64encode(self._fichier_livres()),
            "res_model": self._name, "res_id": self.id,
            "mimetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        })
        return {"type": "ir.actions.act_url", "url": f"/web/content/{piece.id}?download=true", "target": "self"}
