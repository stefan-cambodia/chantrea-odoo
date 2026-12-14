"""Format du relevé CSV d'une banque (lot 30, D138) : colonnes, dates, montants. Réglé par un manager, un par
banque (ABA, ACLEDA, Wing…) ; un format type est fourni."""
import csv
import io
import math
from datetime import datetime

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

TAILLE_MAX = 5 * 1024 * 1024  # 5 Mo
LIGNES_MAX = 20000
DEBUTS_DE_FORMULE = ("=", "+", "-", "@", "\t", "\r")


def sans_formule(texte):
    """Texte venu du fichier de la banque : exporté vers Excel par Odoo, « =… » deviendrait une formule (audit du
    lot 33). Une apostrophe en tête le garde en texte."""
    return "'" + texte if texte.startswith(DEBUTS_DE_FORMULE) else texte


MONTANT_MAX = 1e12  # au-delà : pas un montant (riels compris)
TOLERANCE_MAX = 24 * 60  # minutes


class ChantreaReleveFormat(models.Model):
    _name = "chantrea.releve.format"
    _description = "Bank statement format"
    _order = "name"

    name = fields.Char(string="Bank", required=True)
    active = fields.Boolean(default=True)
    separateur = fields.Selection([(",", "Comma"), (";", "Semicolon"), ("\t", "Tab")], string="Separator",
                                  default=",", required=True)
    encodage = fields.Selection([("utf-8-sig", "UTF-8"), ("cp1252", "Windows (cp1252)"), ("latin-1", "Latin-1")],
                                string="Encoding", default="utf-8-sig", required=True)
    lignes_ignorees = fields.Integer(string="Lines before the header",
                                     help="Lines of the file to skip before the line with the column names.")
    col_date = fields.Char(string="Date column", required=True, default="Date")
    formats_date = fields.Char(
        string="Date formats", required=True, default="%d/%m/%Y %H:%M:%S|%d/%m/%Y %H:%M|%d/%m/%Y|%Y-%m-%d %H:%M:%S",
        help="Python formats tried in turn, separated by |. A format with an hour lets a payment be found by its "
             "time; without one, by its day.")
    col_montant = fields.Char(string="Amount column", required=True, default="Credit",
                              help="Money received. Lines with no amount, or a negative one (money out), are skipped.")
    col_devise = fields.Char(string="Currency column", default="Currency",
                             help="USD or KHR. Empty: every line is in the currency below.")
    devise_id = fields.Many2one("res.currency", string="Currency", help="Currency of the account when the file has "
                                "no currency column.")
    col_reference = fields.Char(string="Reference column", default="Reference",
                                help="Transaction reference: the Bakong reference (hash), or its first 8 characters, "
                                     "finds the payment for sure.")
    col_libelle = fields.Char(string="Description column", default="Description")
    separateur_decimal = fields.Selection([(".", "1,234.56"), (",", "1.234,56")], string="Numbers", default=".",
                                          required=True)
    tolerance_minutes = fields.Integer(string="Time difference allowed (minutes)", default=30,
                                       help="A payment and a bank line of the same amount match within this time.")

    @api.constrains("tolerance_minutes", "lignes_ignorees")
    def _check_positifs(self):
        for format_ in self:
            if format_.tolerance_minutes < 0 or format_.lignes_ignorees < 0:
                raise ValidationError(self.env._("These numbers cannot be negative."))
            if format_.tolerance_minutes > TOLERANCE_MAX:
                # Une tolérance de plusieurs jours apparierait n'importe quel paiement du même montant (audit du
                # lot 33) : un paiement absent du relevé ne serait plus signalé.
                raise ValidationError(self.env._("The time difference allowed is at most %s minutes (one day).",
                                                 TOLERANCE_MAX))

    def write(self, vals):
        self._chantrea_verifier_pharmacies()
        return super().write(vals)

    def unlink(self):
        self._chantrea_verifier_pharmacies()
        return super().unlink()

    def _chantrea_verifier_pharmacies(self):
        """Un format sert aux relevés de plusieurs pharmacies : seul un manager qui les a toutes le change (audit du
        lot 33 ; un manager d'une pharmacie élargissait la tolérance et cachait les absents d'une autre)."""
        if self.env.su:
            return
        societes = self.env["chantrea.releve"].sudo().search([("format_id", "in", self.ids)]).company_id
        if societes - self.env.user.company_ids:
            raise AccessError(self.env._("This bank format is used by the statements of pharmacies you do not "
                                         "manage: create your own format instead."))

    # ------------------------------------------------------------------
    # Lecture
    # ------------------------------------------------------------------
    def _montant(self, texte):
        texte = (texte or "").strip().replace(" ", "").replace(" ", "")
        for symbole in ("$", "USD", "KHR", "៛"):
            texte = texte.replace(symbole, "")
        if self.separateur_decimal == ",":
            texte = texte.replace(".", "").replace(",", ".")
        else:
            texte = texte.replace(",", "")
        if texte.startswith("(") and texte.endswith(")"):
            texte = "-" + texte[1:-1]
        montant = float(texte) if texte not in ("", "-", "+") else 0.0
        # « nan », « inf », 1e400 : float() les accepte (audit du lot 33).
        if not math.isfinite(montant) or abs(montant) > MONTANT_MAX:
            raise ValueError(texte)
        return montant

    def _date(self, texte):
        """(datetime naïf, a_heure) d'après les formats essayés tour à tour."""
        texte = (texte or "").strip()
        for motif in (self.formats_date or "").split("|"):
            motif = motif.strip()
            if not motif:
                continue
            try:
                return datetime.strptime(texte, motif), any(c in motif for c in ("%H", "%I"))
            except ValueError:
                continue
        raise ValueError(texte)

    def _lire(self, contenu):
        """Lignes de crédit du fichier : [{date, a_heure, montant, devise, reference, libelle}]."""
        self.ensure_one()
        _ = self.env._
        if len(contenu) > TAILLE_MAX:
            raise UserError(_("The file is too big (5 MB at most)."))
        texte = contenu.decode(self.encodage, errors="replace")
        lignes = texte.splitlines()[self.lignes_ignorees:]
        lecteur = csv.reader(io.StringIO("\n".join(lignes)), delimiter=self.separateur)
        entete = next(lecteur, None)
        if not entete:
            raise UserError(_("The file is empty."))
        colonnes = {nom.strip().lower(): i for i, nom in enumerate(entete)}

        def index(nom, obligatoire=False):
            if not nom:
                return None
            if nom.strip().lower() not in colonnes:
                if obligatoire:
                    raise UserError(_("Column « %(column)s » not found. Columns of the file: %(columns)s.",
                                      column=nom, columns=", ".join(c.strip() for c in entete)))
                return None
            return colonnes[nom.strip().lower()]

        i_date, i_montant = index(self.col_date, True), index(self.col_montant, True)
        i_devise, i_ref, i_libelle = index(self.col_devise), index(self.col_reference), index(self.col_libelle)
        devises = {d.name: d for d in self.env["res.currency"].with_context(active_test=False).search(
            [("name", "in", ("USD", "KHR"))])}
        resultat = []
        for numero, rangee in enumerate(lecteur, start=self.lignes_ignorees + 2):
            if not any(cellule.strip() for cellule in rangee):
                continue
            if len(resultat) >= LIGNES_MAX:
                raise UserError(_("Too many lines (%s at most): import the statement month by month.", LIGNES_MAX))

            def cellule(i):
                return rangee[i].strip() if i is not None and i < len(rangee) else ""

            try:
                montant = self._montant(cellule(i_montant))
            except ValueError:
                raise UserError(_("Line %(line)s: amount « %(value)s » not understood.", line=numero,
                                  value=cellule(i_montant))) from None
            if montant <= 0:
                continue  # argent sorti, ou ligne sans crédit
            try:
                date, a_heure = self._date(cellule(i_date))
            except ValueError:
                raise UserError(_("Line %(line)s: date « %(value)s » not understood (formats: %(formats)s).",
                                  line=numero, value=cellule(i_date), formats=self.formats_date)) from None
            code = cellule(i_devise).upper()
            devise = devises.get(code) if code else self.devise_id
            if not devise:
                raise UserError(_("Line %(line)s: currency « %(value)s » unknown (USD or KHR).", line=numero,
                                  value=code or "-"))
            resultat.append({"date": date, "a_heure": a_heure, "montant": montant, "devise": devise,
                             "reference": sans_formule(cellule(i_ref)[:200]),
                             "libelle": sans_formule(cellule(i_libelle)[:500])})
        return resultat
