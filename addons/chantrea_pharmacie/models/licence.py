import logging
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

ETATS_LICENCE = [
    ("valide", "Valid"),
    ("a_renouveler", "To renew"),
    ("expiree", "Expired"),
    ("absente", "No licence"),
]


class ChantreaPharmacieTypeLicence(models.Model):
    _name = "chantrea.pharmacie.type.licence"
    _description = "Pharmacy licence type"
    _order = "sequence, name"

    name = fields.Char(string="Licence type", required=True, translate=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)


class ChantreaPharmacieLicence(models.Model):
    """Licence d'exploitation délivrée par le Ministère de la Santé."""
    _name = "chantrea.pharmacie.licence"
    _description = "Pharmacy licence"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date_expiration desc, id desc"
    _rec_name = "numero"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True,
                                   ondelete="cascade", index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    type_id = fields.Many2one("chantrea.pharmacie.type.licence", string="Type", required=True,
                              ondelete="restrict", tracking=True)
    numero = fields.Char(string="Licence No.", required=True, tracking=True)
    date_emission = fields.Date(string="Issued on", tracking=True)
    date_expiration = fields.Date(string="Expires on", required=True, tracking=True)
    piece_jointe = fields.Binary(string="Scan of the licence", attachment=True)
    piece_jointe_nom = fields.Char(string="File name")
    note = fields.Text(string="Notes")
    etat = fields.Selection(ETATS_LICENCE, string="Status", compute="_compute_etat",
                            search="_search_etat")
    alerte_date_expiration = fields.Date(
        string="Reminder sent for", readonly=True, copy=False,
        help="Expiry date for which the renewal reminder was sent; a new date gets a new reminder.")

    @api.constrains("date_emission", "date_expiration")
    def _check_dates(self):
        for licence in self:
            if licence.date_emission and licence.date_expiration < licence.date_emission:
                raise ValidationError(self.env._("A licence cannot expire before it is issued."))

    @api.depends("date_expiration", "company_id.chantrea_alerte_licence_jours")
    def _compute_etat(self):
        aujourd_hui = fields.Date.context_today(self)
        for licence in self:
            licence.etat = licence._etat_au(aujourd_hui)

    def _etat_au(self, jour):
        self.ensure_one()
        if not self.date_expiration:
            return "absente"
        if self.date_expiration < jour:
            return "expiree"
        if self.date_expiration <= jour + timedelta(days=self.company_id.chantrea_alerte_licence_jours):
            return "a_renouveler"
        return "valide"

    def _search_etat(self, operator, value):
        if operator not in ("in", "="):
            return NotImplemented
        valeurs = {value} if operator == "=" else set(value)
        aujourd_hui = fields.Date.context_today(self)
        ids = self.search([]).filtered(lambda licence: licence._etat_au(aujourd_hui) in valeurs).ids
        return [("id", "in", ids)]

    # ------------------------------------------------------------------
    # Rappel de renouvellement (tâche planifiée quotidienne)
    # ------------------------------------------------------------------
    @api.model
    def _cron_rappel_renouvellement(self):
        aujourd_hui = fields.Date.context_today(self)
        type_activite = self.env.ref("mail.mail_activity_data_todo")
        licences = self.search([]).filtered(
            lambda licence: licence.alerte_date_expiration != licence.date_expiration)
        for licence in licences:
            if licence._etat_au(aujourd_hui) not in ("a_renouveler", "expiree"):
                continue
            if licence.pharmacie_id._licence_en_vigueur(licence.type_id) != licence:
                continue  # déjà remplacée par une licence plus récente du même type
            licence.activity_schedule(
                activity_type_id=type_activite.id,
                summary=self.env._("Renew the %(type)s licence of %(pharmacy)s",
                                   type=licence.type_id.name, pharmacy=licence.pharmacie_id.name),
                note=self.env._("Licence No. %(number)s expires on %(date)s.",
                                number=licence.numero, date=licence.date_expiration.strftime("%d/%m/%Y")),
                user_id=licence.pharmacie_id._destinataire_des_rappels().id,
                date_deadline=licence.date_expiration,
            )
            licence.alerte_date_expiration = licence.date_expiration
            _logger.info("Licence %s (%s) : rappel de renouvellement envoyé.",
                         licence.numero, licence.pharmacie_id.name)
