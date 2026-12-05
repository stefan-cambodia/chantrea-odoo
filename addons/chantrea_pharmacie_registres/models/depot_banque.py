"""Dépôts en banque des espèces des pharmacies (lot 11, D62).

On dépose après la clôture, depuis le coffre : un registre par pharmacie, hors de la caisse (la sortie
d'espèces d'Odoo n'existe que pendant une session ouverte). Les espèces à déposer, par devise, sont
celles comptées à chaque clôture, fond de caisse déduit, moins les dépôts validés. Pas d'écriture
comptable propre (choix de l'utilisateur).
"""
import logging

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur, verifier_pharmacie_accessible

_logger = logging.getLogger(__name__)

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


class ChantreaDepotBanque(models.Model):
    _name = "chantrea.depot.banque"
    _description = "Bank deposit"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False)
    pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", required=True, tracking=True,
        default=lambda self: self.env["chantrea.pharmacie"].search(
            [("company_id", "in", self.env.companies.ids)], limit=1))
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    currency_id = fields.Many2one(related="company_id.currency_id")
    date = fields.Date(string="Date", required=True, default=fields.Date.context_today, tracking=True)
    montant_usd = fields.Monetary(string="Dollars deposited", tracking=True)
    montant_khr = fields.Integer(string="Riels deposited", tracking=True)
    banque = fields.Char(string="Bank", tracking=True)
    reference = fields.Char(string="Deposit slip", tracking=True, help="Reference printed on the bank's deposit slip.")
    depose_par_id = fields.Many2one("res.users", string="Deposited by", required=True, tracking=True,
                                    default=lambda self: self.env.user)
    note = fields.Text(string="Notes")
    state = fields.Selection([("draft", "Draft"), ("done", "Done"), ("cancel", "Cancelled")], string="Status",
                             default="draft", required=True, readonly=True, tracking=True, copy=False)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, ("state", "name"))
            verifier_pharmacie_accessible(self, vals)
        return super().create(vals_list)

    def write(self, vals):
        """Numéro et état écrits par les boutons ; un dépôt validé ou annulé ne change plus (audit du lot 16)."""
        refuser_champs_serveur(self, vals, ("state", "name"))
        verifier_pharmacie_accessible(self, vals)
        if not self.env.su and self.filtered(lambda d: d.state != "draft"):
            raise UserError(self.env._("A validated or cancelled deposit cannot be changed."))
        return super().write(vals)

    def _verifier_pharmacien(self):
        if not (self.env.su or self.env.user.has_group(PHARMACIENS)):
            raise AccessError(self.env._("Only a pharmacist can record a bank deposit."))

    def action_valider(self):
        """Le dépôt réduit les espèces à déposer de la pharmacie ; il ne change plus ensuite."""
        self._verifier_pharmacien()
        for depot in self:
            if depot.state != "draft":
                raise UserError(self.env._("Only a draft deposit can be validated."))
            if depot.montant_usd < 0 or depot.montant_khr < 0 or not (depot.montant_usd or depot.montant_khr):
                raise UserError(self.env._("Enter the dollars and riels deposited."))
            if not depot.reference:
                raise UserError(self.env._("Enter the reference of the deposit slip."))
            depot.check_access("write")
            numero = self.env["ir.sequence"].sudo().next_by_code("chantrea.depot.banque") or "0"
            depot.sudo().write({"name": f"DEP/{depot.pharmacie_id.sudo().code}/{depot.date.year}/{numero}",
                                "state": "done"})
            _logger.info("Pharmacie %s : dépôt %s de %.2f $ et %d ៛ par %s.", depot.pharmacie_id.name, depot.name,
                         depot.montant_usd, depot.montant_khr, self.env.user.login)
        return True

    def action_annuler(self):
        self._verifier_pharmacien()
        if self.filtered(lambda d: d.state == "done"):
            raise UserError(self.env._("A validated deposit cannot be cancelled: record a correction instead."))
        self.check_access("write")
        self.sudo().state = "cancel"
        return True

    @api.ondelete(at_uninstall=False)
    def _unlink_brouillon(self):
        if self.filtered(lambda d: d.state == "done"):
            raise UserError(self.env._("A validated deposit cannot be deleted."))


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    # Espèces du coffre : réservées aux pharmaciens (audit du lot 16).
    a_deposer_usd = fields.Monetary(string="Dollars to deposit", compute="_compute_a_deposer",
                                    currency_field="currency_id", groups=PHARMACIENS)
    a_deposer_khr = fields.Integer(string="Riels to deposit", compute="_compute_a_deposer", groups=PHARMACIENS)
    a_deposer_valeur = fields.Monetary(
        string="Cash to deposit", compute="_compute_a_deposer", currency_field="currency_id", groups=PHARMACIENS,
        help="Cash counted at each closing since the start date of the settings, opening float deducted, minus "
             "the validated bank deposits; riels at the rate of the tills.")

    def _compute_a_deposer(self):
        for pharmacie in self:
            depuis = pharmacie.company_id.chantrea_depots_depuis
            sessions = self.env["pos.session"].sudo().search([
                ("config_id.chantrea_pharmacie_id", "=", pharmacie.id), ("state", "=", "closed"),
                ("chantrea_comptage_fait", "=", True)] + ([("stop_at", ">=", depuis)] if depuis else []))
            depots = self.env["chantrea.depot.banque"].sudo().search([
                ("pharmacie_id", "=", pharmacie.id), ("state", "=", "done")] + ([("date", ">=", depuis)] if depuis else []))
            usd = sum(s.chantrea_compte_usd - s.chantrea_fond_usd for s in sessions) - sum(depots.mapped("montant_usd"))
            khr = sum(s.chantrea_compte_khr - s.chantrea_fond_khr for s in sessions) - sum(depots.mapped("montant_khr"))
            taux = pharmacie.sudo().config_ids[:1].chantrea_taux_caisse
            pharmacie.a_deposer_usd = usd
            pharmacie.a_deposer_khr = khr
            pharmacie.a_deposer_valeur = usd + (khr / taux if taux else 0.0)

    @api.model
    def _cron_rappel_depots(self):
        """Chaque jour : au-delà du seuil des réglages, le pharmacien responsable est invité à déposer."""
        for pharmacie in self.search([]):
            seuil = pharmacie.company_id.chantrea_depot_seuil
            if not seuil or pharmacie.a_deposer_valeur <= seuil:
                continue
            destinataire = pharmacie._destinataire_des_rappels()
            langue = pharmacie.with_context(lang=destinataire.lang or self.env.lang)
            resume = langue.env._("Cash to deposit at the bank: %s", round(pharmacie.a_deposer_valeur, 2))
            if pharmacie.activity_ids.filtered(lambda a: a.summary and a.summary.startswith(resume.split(":")[0])):
                continue  # un rappel est déjà ouvert
            pharmacie.activity_schedule(
                "mail.mail_activity_data_todo", user_id=destinataire.id, summary=resume,
                note=Markup("<p>%s</p>") % langue.env._(
                    "%(usd)s in dollars and %(khr)s riels since the last deposits (alert above %(limit)s). "
                    "Record the deposit in Stock and registers › Bank deposits.", usd=pharmacie.a_deposer_usd,
                    khr=pharmacie.a_deposer_khr, limit=seuil))
