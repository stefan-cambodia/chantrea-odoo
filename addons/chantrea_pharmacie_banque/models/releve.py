"""Relevé bancaire d'une pharmacie rapproché de ses paiements KHQR (lot 30, D138).

Un manager importe le relevé CSV du compte Bakong de la pharmacie ; chaque paiement KHQR des caisses (ventes,
règlements de dettes, commandes à distance remises) est retrouvé sur une ligne du relevé par la référence Bakong,
sinon par le montant, la devise et l'heure (ou le jour) ; les paiements absents du relevé et les encaissements sans
paiement de caisse sont signalés. Aucune écriture comptable : le rapprochement bancaire d'Odoo reste natif.
"""
import base64
import hashlib
import logging
from datetime import datetime, time, timedelta

import pytz

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

MANAGERS = "chantrea_pharmacie.groupe_manager"
FUSEAU_DEFAUT = "Asia/Phnom_Penh"


def fuseau_de(pharmacie):
    societe = pharmacie.company_id.sudo()
    return pytz.timezone(societe.partner_id.tz or societe.root_id.partner_id.tz or FUSEAU_DEFAUT)


def verifier_manager(env):
    if not (env.su or env.user.has_group(MANAGERS)):
        raise AccessError(env._("Only a pharmacies manager imports and matches bank statements."))


class ChantreaReleve(models.Model):
    _name = "chantrea.releve"
    _description = "KHQR bank statement"
    _inherit = ["mail.thread"]
    _order = "date_fin desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default="/")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True,
                                   tracking=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    format_id = fields.Many2one("chantrea.releve.format", string="Bank format", required=True)
    methode_ids = fields.Many2many(
        "pos.payment.method", string="KHQR payment methods", compute="_compute_methode_ids", store=True,
        readonly=False, help="KHQR payment methods of the tills of this pharmacy paid into this bank account.")
    fichier = fields.Binary(string="CSV file", attachment=True, copy=False)
    nom_fichier = fields.Char(string="File name")
    state = fields.Selection([("brouillon", "Draft"), ("rapproche", "Matched")], string="Status",
                             default="brouillon", readonly=True, tracking=True)
    date_debut = fields.Date(string="From", readonly=True)
    date_fin = fields.Date(string="To", readonly=True)
    ligne_ids = fields.One2many("chantrea.releve.ligne", "releve_id", string="Bank lines", readonly=True)
    manquant_ids = fields.One2many("chantrea.releve.manquant", "releve_id", string="Payments missing",
                                   readonly=True)
    nb_lignes = fields.Integer(string="Number of bank lines", compute="_compute_nombres")
    nb_apparies = fields.Integer(string="Found", compute="_compute_nombres")
    nb_seules = fields.Integer(string="Bank lines without a payment", compute="_compute_nombres")
    nb_manquants = fields.Integer(string="Number of payments missing", compute="_compute_nombres")

    @api.depends("pharmacie_id")
    def _compute_methode_ids(self):
        for releve in self:
            releve.methode_ids = releve.pharmacie_id._chantrea_methodes_khqr()

    @api.depends("ligne_ids.paiement_id", "manquant_ids.retrouve", "manquant_ids.explication",
                 "ligne_ids.explication")
    def _compute_nombres(self):
        for releve in self:
            lignes = releve.ligne_ids
            releve.nb_lignes = len(lignes)
            releve.nb_apparies = len(lignes.filtered("paiement_id"))
            releve.nb_seules = len(lignes.filtered(lambda l: not l.paiement_id and not l.explication))
            releve.nb_manquants = len(releve.manquant_ids.filtered(lambda m: not m.retrouve and not m.explication))

    @api.model_create_multi
    def create(self, vals_list):
        verifier_manager(self.env)
        for vals in vals_list:
            refuser_champs_serveur(self, vals, ("state", "name", "date_debut", "date_fin"))
        releves = super().create(vals_list)
        for releve in releves:
            releve.sudo().name = self.env["ir.sequence"].next_by_code("chantrea.releve") or "/"
        releves._chantrea_verifier_methodes()
        return releves

    def write(self, vals):
        verifier_manager(self.env)
        refuser_champs_serveur(self, vals, ("state", "name", "date_debut", "date_fin"))
        if {"pharmacie_id", "fichier", "format_id", "methode_ids"} & set(vals) and self.filtered(
                lambda r: r.state == "rapproche") and not self.env.su:
            raise UserError(self.env._("Reset the statement to draft before changing it."))
        resultat = super().write(vals)
        self._chantrea_verifier_methodes()
        return resultat

    def unlink(self):
        verifier_manager(self.env)
        # Un relevé importé garde ses fichiers, ses paiements absents et son historique (audit du lot 33).
        if not self.env.su and self.filtered(lambda r: r.date_debut or r.ligne_ids or r.manquant_ids):
            raise UserError(self.env._("An imported statement cannot be deleted: it keeps the bank files and the "
                                       "payments missing from them."))
        return super().unlink()

    def _chantrea_verifier_methodes(self):
        """Seulement des moyens KHQR des caisses de la pharmacie : pas les paiements d'une autre (R6)."""
        for releve in self:
            autres = releve.methode_ids - releve.pharmacie_id._chantrea_methodes_khqr()
            if autres:
                raise UserError(self.env._("%(methods)s: not a KHQR payment method of a till of %(pharmacy)s.",
                                           methods=", ".join(autres.mapped("name")), pharmacy=releve.pharmacie_id.name))

    # ------------------------------------------------------------------
    # Import et rapprochement
    # ------------------------------------------------------------------
    def _chantrea_verifier_acces(self):
        """Les actions écrivent en sudo : relevés des pharmacies de l'utilisateur seulement (audit du lot 33)."""
        verifier_manager(self.env)
        self.check_access("write")

    def action_importer(self):
        """Lit le fichier (les lignes précédentes sont remplacées) puis rapproche."""
        self._chantrea_verifier_acces()
        for releve in self:
            if not releve.fichier:
                raise UserError(self.env._("Choose the CSV file of the bank statement first."))
            contenu = base64.b64decode(releve.fichier)
            lignes = releve.format_id._lire(contenu)
            if not lignes:
                raise UserError(self.env._("No money received in this file."))
            # Chaque fichier importé est gardé dans l'historique avec son empreinte : un relevé remplacé après coup
            # (fichier retouché pour cacher un paiement absent) reste visible (audit du lot 33).
            empreinte = hashlib.sha256(contenu).hexdigest()
            piece = self.env["ir.attachment"].sudo().create({
                "name": releve.nom_fichier or "releve.csv", "raw": contenu, "res_model": releve._name,
                "res_id": releve.id, "mimetype": "text/csv"})
            fuseau = fuseau_de(releve.pharmacie_id)
            sudo = releve.sudo()
            sudo.manquant_ids.unlink()
            sudo.ligne_ids.unlink()
            valeurs = []
            for ligne in lignes:
                locale = ligne["date"]
                valeurs.append({
                    "releve_id": releve.id, "jour": locale.date(), "a_heure": ligne["a_heure"],
                    "date": fuseau.localize(locale).astimezone(pytz.utc).replace(tzinfo=None) if ligne["a_heure"]
                    else False,
                    "montant": ligne["montant"], "devise_id": ligne["devise"].id, "reference": ligne["reference"],
                    "libelle": ligne["libelle"]})
            self.env["chantrea.releve.ligne"].sudo().create(valeurs)
            sudo.write({"date_debut": min(l["date"] for l in lignes).date(),
                        "date_fin": max(l["date"] for l in lignes).date()})
            releve.message_post(body=self.env._("%(count)s bank line(s) imported from %(file)s (SHA-256 %(hash)s).",
                                                count=len(lignes), file=releve.nom_fichier or "CSV",
                                                hash=empreinte), attachment_ids=piece.ids)
        return self.action_rapprocher()

    def action_rapprocher(self):
        self._chantrea_verifier_acces()
        for releve in self:
            releve.sudo()._rapprocher()
        return True

    def action_brouillon(self):
        self._chantrea_verifier_acces()
        self.sudo().write({"state": "brouillon"})
        return True

    def _paiements_candidats(self, debut, fin):
        """Paiements KHQR des moyens du relevé entre deux instants UTC, pas encore retrouvés sur un autre relevé."""
        paiements = self.env["pos.payment"].sudo().search([
            ("payment_method_id", "in", self.methode_ids.ids), ("payment_date", ">=", debut),
            ("payment_date", "<", fin), ("is_change", "=", False),
            ("pos_order_id.state", "in", ("paid", "done", "invoiced"))], order="payment_date, id")
        paiements = paiements.filtered(lambda p: p._chantrea_est_khqr())
        deja = self.env["chantrea.releve.ligne"].sudo().search([
            ("paiement_id", "in", paiements.ids), ("releve_id", "!=", self.id)]).paiement_id
        return paiements - deja

    def _rapprocher(self):
        self.ensure_one()
        fuseau = fuseau_de(self.pharmacie_id)
        lignes = self.ligne_ids.sorted(lambda l: (l.jour, l.date or datetime.min, l.id))
        lignes.write({"paiement_id": False, "appariement": False})
        self.manquant_ids.unlink()
        if not lignes:
            return

        def utc(jour, heure=time.min):
            return fuseau.localize(datetime.combine(jour, heure)).astimezone(pytz.utc).replace(tzinfo=None)

        debut, fin = utc(self.date_debut), utc(self.date_fin + timedelta(days=1))
        # Une journée de marge : un paiement du soir peut arriver le lendemain sur le relevé, et inversement.
        candidats = self._paiements_candidats(debut - timedelta(days=1), fin + timedelta(days=1))
        libres = list(candidats)
        montants = {p.id: p._chantrea_montant_banque() for p in candidats}

        def jour_local(instant):
            return pytz.utc.localize(instant).astimezone(fuseau).date()

        # 1. Référence Bakong (empreinte de la transaction) trouvée dans la référence ou le libellé de la ligne.
        for ligne in lignes:
            texte = f"{ligne.reference or ''} {ligne.libelle or ''}".lower()
            for paiement in libres:
                reference = (paiement.transaction_id or "").lower()
                if len(reference) >= 8 and (reference in texte or reference[:8] in texte):
                    ligne.write({"paiement_id": paiement.id, "appariement": "reference"})
                    libres.remove(paiement)
                    break
        # 2. Même montant et même devise, à l'heure près (sinon le même jour, à un jour près), le plus proche.
        tolerance = timedelta(minutes=self.format_id.tolerance_minutes or 0)
        for ligne in lignes.filtered(lambda l: not l.paiement_id):
            meilleur, ecart_min = None, None
            for paiement in libres:
                montant, devise = montants[paiement.id]
                if devise != ligne.devise_id or abs(montant - ligne.montant) > (0.5 if devise.name == "KHR" else 0.005):
                    continue
                if ligne.a_heure:
                    ecart = abs(paiement.payment_date - ligne.date)
                    if ecart > tolerance:
                        continue
                else:
                    jours = abs((jour_local(paiement.payment_date) - ligne.jour).days)
                    if jours > 1:
                        continue
                    ecart = timedelta(days=jours)
                if ecart_min is None or ecart < ecart_min:
                    meilleur, ecart_min = paiement, ecart
            if meilleur:
                ligne.write({"paiement_id": meilleur.id, "appariement": "montant"})
                libres.remove(meilleur)
        # Paiements de la période du relevé absents du relevé ; ceux qu'un relevé précédent n'avait pas trouvés et
        # que celui-ci retrouve ne sont plus signalés.
        retrouves = lignes.paiement_id
        self.env["chantrea.releve.manquant"].sudo().search([
            ("paiement_id", "in", retrouves.ids), ("releve_id", "!=", self.id)]).write({"retrouve": True})
        # Relevé à l'heure : rien n'est dit des paiements après sa dernière ligne (relevé exporté en cours de journée).
        fin_periode = max(lignes.mapped("date")) + timedelta(seconds=1) if all(lignes.mapped("a_heure")) else fin
        manquants = [p for p in libres if debut <= p.payment_date < fin_periode]
        self.env["chantrea.releve.manquant"].sudo().create(
            [{"releve_id": self.id, "paiement_id": p.id} for p in manquants])
        self.state = "rapproche"
        _logger.info("Relevé %s (%s) : %d ligne(s), %d paiement(s) retrouvé(s), %d absent(s) du relevé.",
                     self.name, self.pharmacie_id.name, len(lignes), len(retrouves), len(manquants))


class ChantreaReleveLigne(models.Model):
    _name = "chantrea.releve.ligne"
    _description = "KHQR bank statement line"
    _order = "jour, date, id"

    releve_id = fields.Many2one("chantrea.releve", string="Statement", required=True, ondelete="cascade",
                                index=True)
    company_id = fields.Many2one(related="releve_id.company_id", store=True, index=True)
    jour = fields.Date(string="Day", required=True)
    date = fields.Datetime(string="Date and time", help="Empty when the bank gives only the day.")
    a_heure = fields.Boolean(string="With time")
    montant = fields.Float(string="Amount", digits=(16, 2), required=True)
    devise_id = fields.Many2one("res.currency", string="Currency", required=True)
    reference = fields.Char(string="Reference")
    libelle = fields.Char(string="Description")
    paiement_id = fields.Many2one("pos.payment", string="Till payment", index="btree_not_null",
                                  ondelete="set null")
    commande_id = fields.Many2one(related="paiement_id.pos_order_id", string="Sale")
    appariement = fields.Selection([("reference", "Bakong reference"), ("montant", "Amount and time")],
                                   string="Found by")
    explication = fields.Char(string="Explanation",
                              help="Why this money has no till payment (bank transfer of a customer, refund…).")

    def write(self, vals):
        if not self.env.su:
            verifier_manager(self.env)
            refuser_champs_serveur(self, vals, [champ for champ in vals if champ != "explication"])
        avant = {ligne.id: ligne.explication for ligne in self} if "explication" in vals else {}
        resultat = super().write(vals)
        _noter_explications(self, avant, lambda ligne: self.env._(
            "Bank line of %(amount)s %(currency)s on %(day)s", amount=ligne.montant, currency=ligne.devise_id.name,
            day=ligne.jour))
        return resultat


def _noter_explications(enregistrements, avant, quoi):
    """Une explication change ce qui reste à voir sur le relevé : qui l'a écrite, et quand, reste dans son historique
    (audit du lot 33)."""
    for enregistrement in enregistrements:
        if enregistrement.id in avant and avant[enregistrement.id] != enregistrement.explication:
            enregistrement.releve_id.sudo().message_post(body=enregistrement.env._(
                "%(what)s, explanation by %(user)s: « %(old)s » → « %(new)s ».", what=quoi(enregistrement),
                user=enregistrement.env.user.name, old=avant[enregistrement.id] or "",
                new=enregistrement.explication or ""))


class ChantreaReleveManquant(models.Model):
    _name = "chantrea.releve.manquant"
    _description = "KHQR payment missing from the bank statement"
    _order = "date, id"

    releve_id = fields.Many2one("chantrea.releve", string="Statement", required=True, ondelete="cascade",
                                index=True)
    company_id = fields.Many2one(related="releve_id.company_id", store=True, index=True)
    paiement_id = fields.Many2one("pos.payment", string="Till payment", required=True, ondelete="cascade",
                                  index=True)
    date = fields.Datetime(related="paiement_id.payment_date", string="Date")
    commande_id = fields.Many2one(related="paiement_id.pos_order_id", string="Sale")
    caisse_id = fields.Many2one(related="paiement_id.pos_order_id.config_id", string="Till")
    employe_id = fields.Many2one(related="paiement_id.pos_order_id.employee_id", string="Cashier")
    montant = fields.Float(string="Amount", compute="_compute_montant", digits=(16, 2))
    devise_id = fields.Many2one("res.currency", string="Currency", compute="_compute_montant")
    etat_khqr = fields.Selection(related="paiement_id.chantrea_khqr_etat")
    retrouve = fields.Boolean(string="Found on a later statement", readonly=True)
    explication = fields.Char(string="Explanation",
                              help="What was found: paid another way, customer refunded, bank error…")

    @api.depends("paiement_id")
    def _compute_montant(self):
        for manquant in self:
            manquant.montant, manquant.devise_id = manquant.paiement_id.sudo()._chantrea_montant_banque()

    def write(self, vals):
        if not self.env.su:
            verifier_manager(self.env)
            refuser_champs_serveur(self, vals, [champ for champ in vals if champ != "explication"])
        avant = {manquant.id: manquant.explication for manquant in self} if "explication" in vals else {}
        resultat = super().write(vals)
        _noter_explications(self, avant, lambda manquant: self.env._(
            "Missing payment of %(amount)s %(currency)s (%(sale)s)", amount=manquant.montant,
            currency=manquant.devise_id.name, sale=manquant.sudo().commande_id.name or ""))
        return resultat


class PosPayment(models.Model):
    _inherit = "pos.payment"

    def _chantrea_montant_banque(self):
        """(montant, devise) reçus sur le compte : en riels pour un moyen KHQR en riels, sinon dans la devise de la
        vente."""
        self.ensure_one()
        if self.payment_method_id.chantrea_khqr_riels and self.chantrea_montant_khr:
            return self.chantrea_montant_khr, self.env.ref("base.KHR")
        return self.amount, self.currency_id


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _chantrea_methodes_khqr(self):
        """Moyens KHQR (QR EMV) des caisses de la pharmacie."""
        self.ensure_one()
        caisses = self.env["pos.config"].sudo().with_context(active_test=False).search(
            [("chantrea_pharmacie_id", "=", self.id)])
        return caisses.payment_method_ids.filtered(
            lambda m: m.payment_method_type == "qr_code" and m.qr_code_method == "emv_qr")
