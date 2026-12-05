"""Déclaration fiscale mensuelle de la société (T7001, WT003) — lot 18, D88 à D92.

Une déclaration pour la société mère et toutes ses branches (D89), calculée d'après les écritures validées du mois
par le moteur de `formulaire.py`, avec une annexe par branche. Validée, elle est figée et le mois est verrouillé pour
les taxes (`tax_lock_date` de la société mère, qui vaut pour ses branches).
"""
import logging
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

from . import formulaire

_logger = logging.getLogger(__name__)
COMPTABLES = "account.group_account_manager"
FORMULAIRES = {"t7001": "l10n_kh.l10n_kh_t7001", "wt003": "l10n_kh.l10n_kh_wt003"}
# Cases saisies de la T7001 (moteur « external ») et le champ de la déclaration qui les porte.
CASE_AUTRES_TAXES = ("KH_T7001_2_7", "tax")
CASE_ACOMPTE = ("KH_T7001_3_1_1", "tax")
CASE_CREDIT_PRECEDENT = ("KH_T7001_3_1_2", "tax")
CASE_CREDIT_REPORTE = ("KH_T7001_3_1_4", "tax")
# Écrits par le calcul et la validation seulement (audit du lot 20, K2) : une déclaration « validée » à la main,
# jamais calculée, au nom d'un autre, est refusée.
CHAMPS_SERVEUR = {"state", "calcule_le", "valide_le", "valide_par_id", "taux_fin", "chiffre_affaires_usd",
                  "chiffre_affaires_khr", "ligne_ids", "annexe_ids"}


class ChantreaDeclarationFiscale(models.Model):
    _name = "chantrea.declaration.fiscale"
    _description = "Cambodian tax return"
    _inherit = ["mail.thread"]
    _order = "date_debut desc, type"

    name = fields.Char(string="Name", compute="_compute_name", store=True)
    type = fields.Selection([("t7001", "T7001 – Monthly tax return"), ("wt003", "WT003 – Withholding tax")],
                            string="Form", required=True, default="t7001")
    company_id = fields.Many2one("res.company", string="Company", required=True, readonly=True, index=True,
                                 default=lambda self: self.env.company.root_id,
                                 help="The company that files the return, for itself and all its branches.")
    mois = fields.Date(string="Month", required=True,
                       default=lambda self: fields.Date.context_today(self).replace(day=1) - relativedelta(months=1),
                       help="Any day of the month declared.")
    date_debut = fields.Date(string="From", compute="_compute_dates", store=True)
    date_fin = fields.Date(string="To", compute="_compute_dates", store=True)
    state = fields.Selection([("draft", "Draft"), ("done", "Validated")], string="Status", default="draft",
                             readonly=True, tracking=True)
    calcule_le = fields.Datetime(string="Computed on", readonly=True)
    valide_le = fields.Datetime(string="Validated on", readonly=True)
    valide_par_id = fields.Many2one("res.users", string="Validated by", readonly=True)
    ligne_ids = fields.One2many("chantrea.declaration.ligne", "declaration_id", string="Boxes",
                                domain=[("branche_id", "=", False)])
    annexe_ids = fields.One2many("chantrea.declaration.ligne", "declaration_id", string="Branches",
                                 domain=[("branche_id", "!=", False)])
    taux_fin = fields.Float(string="Rate at month end", digits=(12, 2), readonly=True,
                            help="USD/KHR rate on the last day of the month: dollar equivalent of the boxes entered "
                                 "in riels.")
    # Cases saisies (T7001), en riels.
    autres_taxes_khr = fields.Float(string="Other taxes (KHR)", digits=(16, 0), tracking=True)
    chiffre_affaires_usd = fields.Float(string="Turnover (USD)", digits=(16, 2), readonly=True,
                                        help="Sales of the month without VAT (income accounts), all branches.")
    chiffre_affaires_khr = fields.Float(string="Turnover (KHR)", digits=(16, 0), readonly=True)
    acompte_taux = fields.Float(string="Prepayment rate (%)", digits=(5, 2), tracking=True,
                                default=lambda self: self.env.company.root_id.chantrea_acompte_taux,
                                help="Prepayment of tax on income: share of the turnover of the month (settings).")
    acompte_khr = fields.Float(string="Prepayment of the month (KHR)", digits=(16, 0), tracking=True,
                               compute="_compute_acompte", store=True, readonly=False,
                               help="Proposed: rate × turnover. Can be changed before validation.")
    credit_precedent_khr = fields.Float(string="Prepayment credit of last month (KHR)", digits=(16, 0),
                                        tracking=True, compute="_compute_credit_precedent", store=True,
                                        readonly=False,
                                        help="Prepayment credit carried forward by the return of the previous month.")
    note = fields.Text(string="Notes")

    @api.depends("type", "date_debut", "company_id")
    def _compute_name(self):
        libelles = dict(self._fields["type"]._description_selection(self.env))
        for declaration in self:
            mois = declaration.date_debut and declaration.date_debut.strftime("%m/%Y") or ""
            declaration.name = f"{(libelles.get(declaration.type) or '').split(' –')[0]} {mois}".strip()

    @api.depends("mois")
    def _compute_dates(self):
        for declaration in self:
            debut = declaration.mois and declaration.mois.replace(day=1)
            declaration.date_debut = debut
            declaration.date_fin = debut and debut + relativedelta(months=1, days=-1)

    @api.depends("chiffre_affaires_khr", "acompte_taux")
    def _compute_acompte(self):
        for declaration in self:
            declaration.acompte_khr = formulaire.riel(declaration.chiffre_affaires_khr * declaration.acompte_taux / 100)

    @api.depends("company_id", "date_debut", "type")
    def _compute_credit_precedent(self):
        for declaration in self:
            precedente = declaration._precedente()
            ligne = precedente.ligne_ids.filtered(lambda l: (l.code, "tax") == CASE_CREDIT_REPORTE)
            declaration.credit_precedent_khr = ligne[:1].taxe_khr

    def _precedente(self):
        self.ensure_one()
        if not self.date_debut:
            return self.browse()
        return self.search([("company_id", "=", self.company_id.id), ("type", "=", self.type),
                            ("state", "=", "done"),
                            ("date_debut", "=", self.date_debut - relativedelta(months=1))], limit=1)

    @api.constrains("company_id", "type", "date_debut")
    def _check_unique(self):
        for declaration in self:
            if self.search_count([("id", "!=", declaration.id), ("company_id", "=", declaration.company_id.id),
                                  ("type", "=", declaration.type), ("date_debut", "=", declaration.date_debut)]):
                raise ValidationError(self.env._("There is already a %(form)s return for %(month)s.",
                                           form=declaration.type.upper(),
                                           month=declaration.date_debut.strftime("%m/%Y")))

    @api.constrains("acompte_taux", "acompte_khr", "credit_precedent_khr", "autres_taxes_khr")
    def _check_montants(self):
        for declaration in self:
            if min(declaration.acompte_taux, declaration.acompte_khr, declaration.credit_precedent_khr,
                   declaration.autres_taxes_khr) < 0 or declaration.acompte_taux > 100:
                raise ValidationError(self.env._("The amounts entered cannot be negative, nor the prepayment rate "
                                                 "above 100 %."))

    @api.model_create_multi
    def create(self, vals_list):
        self._verifier_comptable()
        for vals in vals_list:
            if not self.env.su and CHAMPS_SERVEUR & set(vals):
                raise AccessError(self.env._("Status, figures and validation of a return are written by its "
                                             "buttons only."))
            if vals.get("company_id"):
                vals["company_id"] = self.env["res.company"].browse(vals["company_id"]).root_id.id
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su and (CHAMPS_SERVEUR | {"company_id"}) & set(vals):
            raise AccessError(self.env._("Status, figures and validation of a return are written by its buttons "
                                         "only."))
        if self.filtered(lambda d: d.state == "done") and set(vals) - {"note", "message_main_attachment_id"}:
            raise UserError(self.env._("A validated return cannot be changed. Reset it to draft first."))
        return super().write(vals)

    def unlink(self):
        if self.filtered(lambda d: d.state == "done"):
            raise UserError(self.env._("A validated return cannot be deleted."))
        return super().unlink()

    def _verifier_comptable(self):
        if not (self.env.su or self.env.user.has_group(COMPTABLES)):
            raise AccessError(self.env._("Only an accounting administrator can prepare a tax return."))

    def _verifier_societes(self):
        """Calculer, valider, imprimer, sortir les livres, ouvrir le détail : réservé à qui a la société et toutes
        ses branches (K3, K4) — un comptable d'une seule branche ne voit pas les chiffres des autres ni ne verrouille
        leur mois."""
        if self.env.su:
            return
        for declaration in self:
            manquantes = declaration._societes().filtered("active") - self.env.user.company_ids
            if manquantes:
                raise AccessError(self.env._("%(name)s covers companies you do not have access to: %(companies)s.",
                                             name=declaration.name,
                                             companies=", ".join(manquantes.mapped("name"))))

    # ------------------------------------------------------------------
    # Calcul
    # ------------------------------------------------------------------
    def _societes(self):
        """La société qui déclare et toutes ses branches (D89)."""
        self.ensure_one()
        return self.env["res.company"].sudo().with_context(active_test=False).search(
            [("id", "child_of", self.company_id.id)])

    def _rapport(self):
        return self.env.ref(FORMULAIRES[self.type])

    def _externes(self):
        """Cases saisies de la T7001, en riels (dollars au taux de fin de mois, pour information)."""
        if self.type != "t7001":
            return {}
        taux = self.taux_fin or 1.0

        def montant(khr):
            return {"khr": khr, "usd": round(khr / taux, 2)}
        return {CASE_AUTRES_TAXES: montant(self.autres_taxes_khr), CASE_ACOMPTE: montant(self.acompte_khr),
                CASE_CREDIT_PRECEDENT: montant(self.credit_precedent_khr)}

    def _chiffre_affaires(self, societes, taux):
        """Ventes hors TVA du mois (comptes de produits), en dollars et en riels (D90)."""
        self.env.flush_all()  # requête directe : les écritures en attente d'abord
        self.env.cr.execute("""
            SELECT m.date, COALESCE(m.chantrea_taux_khr, 0) AS taux_document, -SUM(aml.balance) AS montant
              FROM account_move_line aml
              JOIN account_move m ON m.id = aml.move_id
              JOIN account_account a ON a.id = aml.account_id
             WHERE m.state = 'posted' AND aml.date BETWEEN %s AND %s AND aml.company_id IN %s
               AND a.account_type = 'income'
             GROUP BY m.id, m.date, m.chantrea_taux_khr
        """, (self.date_debut, self.date_fin, tuple(societes.ids)))
        usd = khr = 0.0
        for ligne in self.env.cr.dictfetchall():
            usd += ligne["montant"]
            khr += formulaire.riel(ligne["montant"] * taux.de_l_ecriture(ligne["taux_document"], ligne["date"]))
        return round(usd, 2), khr

    def action_calculer(self):
        """Calcule (ou recalcule) les cases d'après les écritures validées du mois."""
        self._verifier_comptable()
        self._verifier_societes()
        for declaration in self:
            if declaration.state == "done":
                raise UserError(self.env._("A validated return cannot be computed again."))
            declaration._calculer()
        return True

    def _calculer(self):
        self.ensure_one()
        societes = self._societes()
        taux = formulaire.Taux(self.env, self.company_id)
        rapport = self._rapport()
        lignes = formulaire.mouvements_etiquetes(self.env, societes, self.date_debut, self.date_fin,
                                                 rapport.country_id)
        totaux = formulaire.totaux_par_etiquette(lignes, taux)
        valeurs_entete = {"taux_fin": taux.de_la_date(self.date_fin), "calcule_le": fields.Datetime.now()}
        if self.type == "t7001":
            usd, khr = self._chiffre_affaires(societes, taux)
            valeurs_entete.update(chiffre_affaires_usd=usd, chiffre_affaires_khr=khr)
            precedente = self._precedente()
            if precedente:  # crédit reporté par la déclaration validée du mois précédent
                ligne = precedente.ligne_ids.filtered(lambda l: (l.code, "tax") == CASE_CREDIT_REPORTE)
                valeurs_entete["credit_precedent_khr"] = ligne[:1].taxe_khr
        # Seulement ce qui change : réécrire le chiffre d'affaires recalculerait l'acompte corrigé à la main.
        self.sudo().write({k: v for k, v in valeurs_entete.items() if self[k] != v or k == "calcule_le"})
        externes = self._externes()
        valeurs = formulaire.evaluer(rapport, totaux, externes, societes.ids)
        commandes = [(5, 0, 0)]
        commandes += [(0, 0, vals) for vals in self._valeurs_lignes(rapport, valeurs, False)]
        # Annexe : chaque branche qui a des écritures étiquetées, sans les cases saisies (déclarées pour la société).
        for branche in societes.filtered(lambda s: any(c == s.id for _e, c in totaux)):
            valeurs_branche = formulaire.evaluer(rapport, totaux, {}, [branche.id])
            commandes += [(0, 0, vals) for vals in self._valeurs_lignes(rapport, valeurs_branche, branche)
                          if any(vals[k] for k in ("montant_usd", "taxe_usd", "montant_khr", "taxe_khr"))]
        self.sudo().write({"ligne_ids": commandes})
        _logger.info("Déclaration %s de %s calculée : %d ligne(s) d'écriture étiquetées.", self.name,
                     self.company_id.name, len(lignes))

    def _valeurs_lignes(self, rapport, valeurs, branche):
        resultat = []
        for sequence, ligne in enumerate(rapport.line_ids, start=1):
            libelles = set(ligne.expression_ids.mapped("label"))
            montant = valeurs.get((ligne.code, "balance"), {})
            taxe = valeurs.get((ligne.code, "tax"), {})
            resultat.append({
                "sequence": sequence, "branche_id": branche and branche.id, "report_line_id": ligne.id,
                "code": ligne.code, "niveau": ligne.hierarchy_level,
                "a_montant": "balance" in libelles, "a_taxe": "tax" in libelles,
                "montant_usd": montant.get("usd", 0.0), "montant_khr": montant.get("khr", 0.0),
                "taxe_usd": taxe.get("usd", 0.0), "taxe_khr": taxe.get("khr", 0.0),
            })
        return resultat

    # ------------------------------------------------------------------
    # Validation
    # ------------------------------------------------------------------
    def action_valider(self):
        """Fige la déclaration et verrouille le mois pour les taxes (société mère et branches)."""
        self._verifier_comptable()
        self._verifier_societes()
        aujourd_hui = fields.Date.context_today(self)
        for declaration in self:
            if declaration.state != "draft":
                continue
            if declaration.date_fin >= aujourd_hui:
                # Verrouiller un mois pas terminé bloquerait toute écriture avec taxe (clôtures de caisse, factures)
                # dans toutes les pharmacies (K3).
                raise UserError(self.env._("%s can only be validated once the month is over.", declaration.name))
            declaration._calculer()  # sur les écritures du moment
            societe = declaration.company_id.sudo()
            if not societe.tax_lock_date or societe.tax_lock_date < declaration.date_fin:
                societe.tax_lock_date = declaration.date_fin
            declaration.sudo().write({"state": "done", "valide_le": fields.Datetime.now(),
                                      "valide_par_id": self.env.uid})
            declaration.message_post(body=self.env._("Return validated; taxes locked until %s.",
                                                     declaration.date_fin.strftime("%d/%m/%Y")))
        return True

    def action_brouillon(self):
        """Remise en brouillon (correction) : si cette déclaration est la dernière validée, le verrouillage des taxes
        revient à la fin de la précédente (Odoo Community n'a pas d'écran pour reculer la date) ; sinon il reste."""
        self._verifier_comptable()
        self._verifier_societes()
        for declaration in self.filtered(lambda d: d.state == "done"):
            super(ChantreaDeclarationFiscale, declaration.sudo()).write({"state": "draft"})
            societe = declaration.company_id.sudo()
            autres = self.sudo().search([("company_id", "=", societe.id), ("state", "=", "done"),
                                         ("id", "!=", declaration.id)])
            if societe.tax_lock_date == declaration.date_fin and not autres.filtered(
                    lambda d: d.date_fin >= declaration.date_fin):
                societe.tax_lock_date = max(autres.mapped("date_fin"), default=False)
                declaration.message_post(body=self.env._(
                    "Return reset to draft; taxes unlocked from %s.",
                    (declaration.date_debut).strftime("%d/%m/%Y")))
            else:
                declaration.message_post(body=self.env._("Return reset to draft."))
        return True

    def action_imprimer(self):
        self._verifier_societes()
        return self.env.ref("chantrea_kh_declarations.action_rapport_declaration").report_action(self)


class ChantreaDeclarationLigne(models.Model):
    _name = "chantrea.declaration.ligne"
    _description = "Tax return box"
    _order = "branche_id nulls first, sequence"

    declaration_id = fields.Many2one("chantrea.declaration.fiscale", string="Return", required=True,
                                     ondelete="cascade", index=True)
    branche_id = fields.Many2one("res.company", string="Branch", help="Empty: the whole company.")
    report_line_id = fields.Many2one("account.report.line", string="Form line", ondelete="set null")
    sequence = fields.Integer(string="Sequence")
    code = fields.Char(string="Code")
    name = fields.Char(string="Box", related="report_line_id.name")
    niveau = fields.Integer(string="Level")
    a_montant = fields.Boolean(string="Has an amount")
    a_taxe = fields.Boolean(string="Has a tax")
    currency_id = fields.Many2one(related="declaration_id.company_id.currency_id", string="Currency")
    montant_usd = fields.Float(string="Amount (USD)", digits=(16, 2))
    taxe_usd = fields.Float(string="Tax (USD)", digits=(16, 2))
    montant_khr = fields.Float(string="Amount (KHR)", digits=(16, 0))
    taxe_khr = fields.Float(string="Tax (KHR)", digits=(16, 0))

    def action_detail(self):
        """Lignes d'écriture de la case (étiquettes de ses expressions, ventes classées selon l'acheteur)."""
        self.ensure_one()
        declaration = self.declaration_id
        declaration._verifier_societes()
        expressions = self.report_line_id.expression_ids.filtered(lambda e: e.engine == "tax_tags")
        if not expressions:
            raise UserError(self.env._("This box is computed from other boxes or entered: it has no entries."))
        societes = self.branche_id or declaration._societes()
        ids = formulaire.lignes_des_etiquettes(
            self.env, societes, declaration.date_debut, declaration.date_fin, declaration._rapport().country_id,
            {e.formula.lstrip("-") for e in expressions})
        return {
            "type": "ir.actions.act_window", "res_model": "account.move.line", "name": self.name,
            "view_mode": "list,form", "domain": [("id", "in", ids)],
            # Sociétés actives de l'utilisateur (une branche archivée ferait refuser l'action par le client web).
            "context": {"search_default_group_by_move": 0,
                        "allowed_company_ids": (societes.filtered("active") & self.env.user.company_ids).ids},
        }
