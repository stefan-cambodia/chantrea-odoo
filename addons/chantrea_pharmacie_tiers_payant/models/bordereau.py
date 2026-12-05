"""Bordereau mensuel d'un organisme de tiers payant, par pharmacie (lot 17, D87).

Le bordereau ne crée pas de créance : elles existent déjà, vente par vente, sur le compte client de l'organisme
(écriture de clôture des sessions, D86). Il les présente (PDF khmer / anglais, courriel), fixe l'échéance et suit le
paiement : une prise en charge est payée quand sa créance est rapprochée d'un paiement de l'organisme.
"""
import logging
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)
MANAGERS = "chantrea_pharmacie.groupe_manager"
# Écrits par la préparation, l'envoi et l'annulation seulement (audit du lot 20, T9).
CHAMPS_SERVEUR = ("name", "tiers_id", "pharmacie_id", "date_debut", "date_fin", "date", "date_echeance", "state",
                  "prise_ids")


class ChantreaTiersBordereau(models.Model):
    _name = "chantrea.tiers.bordereau"
    _description = "Third-party payer statement"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default="/")
    tiers_id = fields.Many2one("chantrea.tiers.payant", string="Third-party payer", required=True, readonly=True,
                               index=True)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, readonly=True, index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    currency_id = fields.Many2one(related="company_id.currency_id", string="Currency")
    date_debut = fields.Date(string="From", readonly=True)
    date_fin = fields.Date(string="To", readonly=True)
    date = fields.Date(string="Date", readonly=True, default=fields.Date.context_today)
    date_echeance = fields.Date(string="Due date", readonly=True)
    state = fields.Selection([("draft", "To send"), ("sent", "Sent"), ("cancel", "Cancelled")], string="Status",
                             default="draft", readonly=True, tracking=True)
    prise_ids = fields.One2many("chantrea.prise.en.charge", "bordereau_id", string="Sales")
    nb_ventes = fields.Integer(string="Number of sales", compute="_compute_montants")
    montant_total = fields.Monetary(string="Total", compute="_compute_montants")
    montant_paye = fields.Monetary(string="Paid", compute="_compute_montants")
    montant_refuse = fields.Monetary(string="Refused", compute="_compute_montants")
    reste = fields.Monetary(string="Still due", compute="_compute_montants")
    paye = fields.Boolean(string="Fully paid", compute="_compute_montants")

    @api.depends("prise_ids.montant_tiers", "prise_ids.state")
    def _compute_montants(self):
        for bordereau in self:
            prises = bordereau.prise_ids
            bordereau.nb_ventes = len(prises)
            bordereau.montant_total = sum(prises.mapped("montant_tiers"))
            bordereau.montant_paye = sum(prises.filtered(lambda p: p.state == "paye").mapped("montant_tiers"))
            bordereau.montant_refuse = sum(prises.filtered(lambda p: p.refus_type).mapped("montant_tiers"))
            bordereau.reste = bordereau.montant_total - bordereau.montant_paye - bordereau.montant_refuse
            bordereau.paye = bool(prises) and bordereau.currency_id.is_zero(bordereau.reste)

    def _verifier_manager(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can prepare or send a third-party statement."))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
        return super().write(vals)

    # ------------------------------------------------------------------
    # Préparation
    # ------------------------------------------------------------------
    @api.model
    def _preparer(self, jusqu_au, pharmacies=None):
        """Un bordereau par organisme et pharmacie, avec les prises en charge à facturer jusqu'au « jusqu_au » inclus
        (sessions clôturées : la créance existe). Rend les bordereaux créés."""
        # Les prises en charge « à vérifier » attendent qu'un manager les lève (T6).
        domaine = [("state", "=", "a_facturer"), ("ligne_id", "!=", False), ("date", "<=", jusqu_au),
                   ("a_verifier", "=", False)]
        if pharmacies is not None:
            domaine.append(("pharmacie_id", "in", pharmacies.ids))
        prises = self.env["chantrea.prise.en.charge"].sudo().search(domaine, order="date, id")
        bordereaux = self.browse()
        for (tiers, pharmacie), groupe in prises.grouped(lambda p: (p.tiers_id, p.pharmacie_id)).items():
            date = fields.Date.context_today(self)
            bordereau = self.sudo().create({
                "name": self.env["ir.sequence"].sudo().next_by_code("chantrea.tiers.bordereau") or "/",
                "tiers_id": tiers.id, "pharmacie_id": pharmacie.id, "date": date,
                "date_debut": min(groupe.mapped("date")), "date_fin": max(groupe.mapped("date")),
                "date_echeance": date + timedelta(days=tiers.delai_paiement),
            })
            groupe.write({"bordereau_id": bordereau.id})
            bordereaux |= bordereau
            _logger.info("Bordereau %s : %s, %s, %d vente(s), %.2f.", bordereau.name, tiers.name, pharmacie.name,
                         len(groupe), bordereau.montant_total)
        return bordereaux

    @api.model
    def _cron_preparer(self):
        """Le 1er du mois : bordereaux du mois écoulé."""
        fin_du_mois_dernier = fields.Date.context_today(self).replace(day=1) - relativedelta(days=1)
        self._preparer(fin_du_mois_dernier)

    @api.model
    def action_preparer_maintenant(self):
        """Bouton de la liste (managers) : bordereaux de tout ce qui est à facturer jusqu'à hier, dans les pharmacies de
        l'utilisateur."""
        self._verifier_manager()
        pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)])
        bordereaux = self._preparer(fields.Date.context_today(self) - relativedelta(days=1), pharmacies)
        if not bordereaux:
            raise UserError(self.env._("Nothing to bill: no third-party sale of a closed session waiting for a statement."))
        return {"type": "ir.actions.act_window", "res_model": self._name, "name": self.env._("Statements"),
                "view_mode": "list,form", "domain": [("id", "in", bordereaux.ids)]}

    # ------------------------------------------------------------------
    # Envoi, annulation
    # ------------------------------------------------------------------
    def action_envoyer(self):
        """Courriel à l'organisme avec le PDF ; le bordereau passe « envoyé »."""
        self._verifier_manager()
        modele = self.env.ref("chantrea_pharmacie_tiers_payant.mail_bordereau")
        for bordereau in self:
            if bordereau.state == "cancel":
                raise UserError(self.env._("A cancelled statement cannot be sent."))
            bordereau.check_access("write")
            if not (bordereau.tiers_id.email or bordereau.tiers_id.partner_id.email):
                raise UserError(self.env._("Enter the e-mail address of %s for the statements.", bordereau.tiers_id.name))
            modele.sudo().send_mail(bordereau.id, email_layout_xmlid="mail.mail_notification_light")
            bordereau.sudo().state = "sent"
            bordereau.message_post(body=self.env._("Statement sent to %s.", bordereau.tiers_id.name))
        return True

    def action_annuler(self):
        """Bordereau fait par erreur : ses ventes redeviennent à facturer (sauf les refus, déjà tracés)."""
        self._verifier_manager()
        for bordereau in self:
            bordereau.check_access("write")
            if bordereau.prise_ids.filtered(lambda p: p.state in ("paye",) or p.refus_type):
                raise UserError(self.env._("%s has paid or refused sales: it cannot be cancelled.", bordereau.name))
            bordereau.prise_ids.sudo().write({"bordereau_id": False})
            bordereau.sudo().state = "cancel"
        return True

    def action_imprimer(self):
        return self.env.ref("chantrea_pharmacie_tiers_payant.action_rapport_bordereau").report_action(self)

    def action_refuser(self):
        """Assistant de refus des ventes choisies dans l'onglet (ou de toutes celles encore dues)."""
        self.ensure_one()
        self._verifier_manager()
        prises = self.prise_ids.filtered(lambda p: p.state == "facture")
        return {"type": "ir.actions.act_window", "res_model": "chantrea.tiers.refus", "view_mode": "form",
                "target": "new", "name": self.env._("Refused by the third-party payer"),
                "context": {"default_prise_ids": [(6, 0, prises.ids)]}}

    def _email_destinataire(self):
        self.ensure_one()
        return self.tiers_id.email or self.tiers_id.partner_id.email
