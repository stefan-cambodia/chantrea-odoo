"""Calcul d'un formulaire fiscal de `l10n_kh` (T7001, WT003) d'après les écritures validées (D88, D89).

Odoo Community fournit les définitions des formulaires (`account.report`, ses lignes et leurs expressions) mais pas
leur calcul (module Enterprise). Ce moteur évalue les trois sortes d'expressions de ces formulaires :
- `tax_tags` : somme des soldes des lignes d'écriture portant l'étiquette de taxe (signe inversé si la formule
  commence par « - ») ;
- `aggregation` : formule sur d'autres cases (`CODE.libelle`), avec `if_above` / `if_below` / `if_between` ;
- `external` : valeur fournie par la déclaration (saisie ou proposée).

Les montants sont calculés en dollars (monnaie de la société) et en riels : chaque écriture est convertie au taux du
document s'il en a un (facture, chantrea_kh_facture), sinon au taux GDT de sa date (D89) ; arrondi au riel par
écriture et par case.
"""
import ast
import re
from collections import defaultdict

from odoo.exceptions import UserError
from odoo.tools import float_round

# Ventes : étiquette « assujetti » → « non assujetti » ; la vente est classée selon l'acheteur (D89).
VENTES_ASSUJETTI = {
    "T7 01 12": "T7 01 14", "T7 01 13": "T7 01 15",  # 10 %
    "T7 01 17": "T7 01 18",  # exonérées
    "T7 01 25": "T7 01 27", "T7 01 26": "T7 01 28",  # 10 % « State charge »
}
VENTES_NON_ASSUJETTI = {v: k for k, v in VENTES_ASSUJETTI.items()}
REFERENCE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\.([a-z_]+)\b")
SOUS_FORMULE = re.compile(r"^(if_above|if_below|if_between)\((.*)\)$")
SEUIL = re.compile(r"[A-Z]{3}\(\s*(-?[\d.]+)\s*\)")
# Lignes validées de la période portant une étiquette de taxe du pays, avec l'acheteur (partenaire de la ligne, sinon
# de l'écriture, ramené à sa société) ; paramètres : début, fin, sociétés, pays.
LIGNES_ETIQUETEES = """
          FROM account_move_line aml
          JOIN account_move m ON m.id = aml.move_id
          JOIN account_account_tag_account_move_line_rel rel ON rel.account_move_line_id = aml.id
          JOIN account_account_tag tag ON tag.id = rel.account_account_tag_id
          LEFT JOIN res_partner p ON p.id = COALESCE(aml.partner_id, m.partner_id)
          LEFT JOIN res_partner acheteur ON acheteur.id = COALESCE(p.commercial_partner_id, p.id)
         WHERE m.state = 'posted' AND aml.date BETWEEN %s AND %s AND aml.company_id IN %s
           AND tag.applicability = 'taxes' AND tag.country_id = %s
"""


def riel(valeur):
    return float_round(valeur, precision_rounding=1.0)


def etiquette_classee(etiquette, assujetti):
    """L'étiquette de vente qui correspond à l'acheteur : assujetti s'il a un numéro de TVA."""
    if assujetti:
        return VENTES_NON_ASSUJETTI.get(etiquette, etiquette)
    return VENTES_ASSUJETTI.get(etiquette, etiquette)


class Taux:
    """Taux USD/KHR des écritures : celui du document, sinon le taux GDT de la date (D89)."""

    def __init__(self, env, societe):
        self.env, self.societe, self.par_date = env, societe, {}

    def de_la_date(self, jour):
        if jour not in self.par_date:
            taux = self.env["res.currency.rate"].sudo()._chantrea_taux_a_la_date(jour, self.societe)
            if not taux:
                raise UserError(self.env._("No USD/KHR rate on or before %s: enter it before the tax return.", jour))
            self.par_date[jour] = taux._chantrea_valeur(self.societe)
        return self.par_date[jour]

    def de_l_ecriture(self, taux_document, jour):
        return taux_document or self.de_la_date(jour)


def mouvements_etiquetes(env, societes, debut, fin, pays):
    """Lignes validées de la période portant une étiquette de taxe du pays, regroupées par écriture et étiquette :
    [{etiquette, company_id, move_id, date, taux_document, assujetti, solde}]."""
    env.flush_all()  # requête directe : les écritures en attente d'abord
    env.cr.execute("""
        SELECT tag.name->>'en_US' AS etiquette, aml.company_id, aml.move_id, m.date,
               COALESCE(m.chantrea_taux_khr, 0) AS taux_document,
               COALESCE(NULLIF(acheteur.vat, ''), NULL) IS NOT NULL AS assujetti,
               SUM(aml.balance) AS solde
""" + LIGNES_ETIQUETEES + """         GROUP BY 1, 2, 3, 4, 5, 6
    """, (debut, fin, tuple(societes.ids), pays.id))
    return env.cr.dictfetchall()


def lignes_des_etiquettes(env, societes, debut, fin, pays, etiquettes):
    """Lignes d'écriture validées dont l'étiquette, classée selon l'acheteur, est dans `etiquettes` (détail d'une
    case : les mêmes lignes que le calcul)."""
    env.flush_all()  # requête directe : les écritures en attente d'abord
    env.cr.execute("""
        SELECT aml.id, tag.name->>'en_US' AS etiquette,
               COALESCE(NULLIF(acheteur.vat, ''), NULL) IS NOT NULL AS assujetti
""" + LIGNES_ETIQUETEES + """    """, (debut, fin, tuple(societes.ids), pays.id))
    return [ligne["id"] for ligne in env.cr.dictfetchall()
            if etiquette_classee(ligne["etiquette"], ligne["assujetti"]) in etiquettes]


def totaux_par_etiquette(lignes, taux):
    """{(etiquette classée, company_id): {"usd", "khr"}} ; ventes classées selon l'acheteur."""
    totaux = defaultdict(lambda: {"usd": 0.0, "khr": 0.0})
    for ligne in lignes:
        etiquette = etiquette_classee(ligne["etiquette"], ligne["assujetti"])
        valeur = totaux[(etiquette, ligne["company_id"])]
        valeur["usd"] += ligne["solde"]
        valeur["khr"] += riel(ligne["solde"] * taux.de_l_ecriture(ligne["taux_document"], ligne["date"]))
    return totaux


def appliquer_sous_formule(valeur, sous_formule):
    """`if_above(KHR(0))` : la valeur si elle est au-dessus du seuil, sinon 0 (idem if_below, if_between)."""
    trouve = SOUS_FORMULE.match((sous_formule or "").replace(" ", ""))
    if not trouve:
        return valeur
    seuils = [float(s) for s in SEUIL.findall(trouve.group(2))]
    if trouve.group(1) == "if_above":
        return valeur if valeur > seuils[0] else 0.0
    if trouve.group(1) == "if_below":
        return valeur if valeur < seuils[0] else 0.0
    return valeur if seuils[0] < valeur < seuils[1] else 0.0


def evaluer_expression_arithmetique(texte):
    """Évalue « 12.5 - 3 + (4) » : nombres, +, -, parenthèses seulement."""
    def noeud(n):
        if isinstance(n, ast.Expression):
            return noeud(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            return -noeud(n.operand) if isinstance(n.op, ast.USub) else noeud(n.operand)
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
            gauche, droite = noeud(n.left), noeud(n.right)
            return gauche + droite if isinstance(n.op, ast.Add) else gauche - droite
        raise ValueError(f"Formule non prise en charge : {texte}")
    return noeud(ast.parse(texte, mode="eval"))


def evaluer(rapport, totaux, externes, company_ids):
    """Valeurs des cases du formulaire pour les sociétés `company_ids` :
    {(code de ligne, libellé de l'expression): {"usd", "khr"}}.
    `externes` : {(code, libellé): {"usd", "khr"}} (cases saisies)."""
    expressions = {(e.report_line_id.code, e.label): e for e in rapport.line_ids.expression_ids}
    resultats = {}

    def valeur(cle, pile=()):
        if cle in resultats:
            return resultats[cle]
        if cle in pile:
            raise ValueError(f"Formule circulaire : {cle}")
        expression = expressions.get(cle)
        if expression is None:
            resultat = {"usd": 0.0, "khr": 0.0}
        elif expression.engine == "tax_tags":
            signe = -1.0 if expression.formula.startswith("-") else 1.0
            etiquette = expression.formula.lstrip("-")
            resultat = {devise: signe * sum(totaux.get((etiquette, c), {}).get(devise, 0.0) for c in company_ids)
                        for devise in ("usd", "khr")}
        elif expression.engine == "external":
            resultat = dict(externes.get(cle) or {"usd": 0.0, "khr": 0.0})
        elif expression.engine == "aggregation":
            resultat = {}
            for devise in ("usd", "khr"):
                texte = REFERENCE.sub(lambda t: repr(valeur((t.group(1), t.group(2)), pile + (cle,))[devise]),
                                      expression.formula)
                resultat[devise] = appliquer_sous_formule(evaluer_expression_arithmetique(texte),
                                                          expression.subformula)
        else:
            raise ValueError(f"Moteur non pris en charge : {expression.engine}")
        resultats[cle] = resultat
        return resultat

    for cle in expressions:
        valeur(cle)
    return resultats
