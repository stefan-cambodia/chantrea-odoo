"""Planning des équipes (D105) : créneaux par pharmacie, employé et jour ; couverture des heures d'ouverture par un
pharmacien. Le module Planning d'Odoo est Enterprise : vues calendrier et liste natives."""
import logging
from datetime import datetime, time, timedelta

import pytz
from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools.intervals import Intervals

from odoo.addons.chantrea_pharmacie.models.outils import verifier_pharmacie_accessible

_logger = logging.getLogger(__name__)

FUSEAU_DEFAUT = "Asia/Phnom_Penh"


def heure_texte(valeur):
    """8.5 → « 08:30 »."""
    minutes = round(valeur * 60)
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def _chantrea_fuseau(self):
        self.ensure_one()
        return (self.horaires_id.tz or self.company_id.sudo().partner_id.tz
                or self.company_id.sudo().root_id.partner_id.tz or FUSEAU_DEFAUT)

    def _chantrea_trous(self, premier_jour, dernier_jour):
        """Heures d'ouverture (horaires de la pharmacie) sans pharmacien prévu au planning, du premier au dernier
        jour compris : [(début, fin)] en heure locale (naïve). None si la pharmacie n'a pas d'horaires."""
        self.ensure_one()
        if not self.horaires_id:
            return None
        fuseau = pytz.timezone(self._chantrea_fuseau())
        debut = fuseau.localize(datetime.combine(premier_jour, time.min))
        fin = fuseau.localize(datetime.combine(dernier_jour + timedelta(days=1), time.min))
        ouverture = self.horaires_id.sudo()._attendance_intervals_batch(debut, fin, tz=fuseau)[False]
        creneaux = self.env["chantrea.equipe.creneau"].sudo().search([
            ("pharmacie_id", "=", self.id), ("pharmacien", "=", True),
            ("debut", "<", fin.astimezone(pytz.utc).replace(tzinfo=None)),
            ("fin", ">", debut.astimezone(pytz.utc).replace(tzinfo=None))])
        couverts = Intervals([(pytz.utc.localize(c.debut).astimezone(fuseau), pytz.utc.localize(c.fin).astimezone(fuseau),
                               self.env["resource.calendar.attendance"]) for c in creneaux])
        trous = Intervals([(a, b, r) for a, b, r in ouverture]) - couverts
        return [(a.replace(tzinfo=None), b.replace(tzinfo=None)) for a, b, _r in trous if b - a >= timedelta(minutes=1)]

    @api.model
    def _cron_chantrea_couverture(self):
        """Le jeudi (D105) : heures d'ouverture de la semaine suivante sans pharmacien prévu, aux managers."""
        lundi = fields.Date.context_today(self) + timedelta(days=7 - fields.Date.context_today(self).weekday())
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").sudo().all_user_ids.filtered(
            lambda u: u.active and not u.share)
        for pharmacie in self.sudo().search([]):
            trous = pharmacie._chantrea_trous(lundi, lundi + timedelta(days=6))
            if not trous:
                continue
            for manager in managers.filtered(lambda u: pharmacie.company_id in u.company_ids):
                langue = self.with_context(lang=manager.lang or self.env.lang)
                pharmacie.activity_schedule(
                    "mail.mail_activity_data_todo", user_id=manager.id,
                    summary=langue.env._("Opening hours without a pharmacist next week"),
                    note=Markup("<ul>%s</ul>") % Markup().join(
                        Markup("<li>%s</li>") % f"{a.strftime('%d/%m %H:%M')} – {b.strftime('%H:%M')}" for a, b in trous))
            _logger.info("Planning de %s : %d période(s) sans pharmacien la semaine du %s.", pharmacie.name, len(trous),
                         lundi)


class ChantreaEquipeCreneau(models.Model):
    _name = "chantrea.equipe.creneau"
    _description = "Shift"
    _order = "debut, pharmacie_id, employee_id"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True,
                                   ondelete="cascade")
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    employee_id = fields.Many2one("hr.employee", string="Employee", required=True, index=True, ondelete="cascade",
                                  domain="[('company_id', '=', company_id)]")
    pharmacien = fields.Boolean(related="employee_id.chantrea_pharmacien", store=True, string="Pharmacist")
    date = fields.Date(string="Day", required=True, index=True, default=fields.Date.context_today)
    heure_debut = fields.Float(string="From", required=True, default=8.0)
    heure_fin = fields.Float(string="To", required=True, default=17.0)
    debut = fields.Datetime(string="Start", compute="_compute_instants", store=True, index=True)
    fin = fields.Datetime(string="End", compute="_compute_instants", store=True)
    duree = fields.Float(string="Hours", compute="_compute_instants", store=True)
    note = fields.Char(string="Notes")

    @api.depends("date", "heure_debut", "heure_fin", "pharmacie_id")
    def _compute_instants(self):
        for creneau in self:
            if not (creneau.date and creneau.pharmacie_id):
                creneau.debut = creneau.fin = False
                creneau.duree = 0.0
                continue
            fuseau = pytz.timezone(creneau.pharmacie_id._chantrea_fuseau())
            minuit = fuseau.localize(datetime.combine(creneau.date, time.min))
            creneau.debut = (minuit + timedelta(hours=creneau.heure_debut)).astimezone(pytz.utc).replace(tzinfo=None)
            creneau.fin = (minuit + timedelta(hours=creneau.heure_fin)).astimezone(pytz.utc).replace(tzinfo=None)
            creneau.duree = max(creneau.heure_fin - creneau.heure_debut, 0.0)

    @api.depends("employee_id", "date", "heure_debut", "heure_fin")
    def _compute_display_name(self):
        for creneau in self:
            creneau.display_name = (f"{creneau.employee_id.name or ''} "
                                    f"{heure_texte(creneau.heure_debut)}–{heure_texte(creneau.heure_fin)}").strip()

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            verifier_pharmacie_accessible(self, vals)
        return super().create(vals_list)

    def write(self, vals):
        # Odoo ne revérifie pas les règles après une écriture : un créneau « déplacé » vers une pharmacie que le manager
        # n'a pas changeait sa couverture et son relevé (audit du lot 31).
        verifier_pharmacie_accessible(self, vals)
        return super().write(vals)

    @api.constrains("heure_debut", "heure_fin", "employee_id", "pharmacie_id", "debut", "fin")
    def _check_creneau(self):
        for creneau in self:
            if not (0 <= creneau.heure_debut < creneau.heure_fin <= 24):
                raise ValidationError(self.env._("A shift starts and ends on the same day, the end after the start."))
            if creneau.employee_id.company_id != creneau.pharmacie_id.company_id:
                raise ValidationError(self.env._("%(employee)s does not work in %(pharmacy)s.",
                                                 employee=creneau.employee_id.name, pharmacy=creneau.pharmacie_id.name))
            if self.sudo().search_count([("id", "!=", creneau.id), ("employee_id", "=", creneau.employee_id.id),
                                         ("debut", "<", creneau.fin), ("fin", ">", creneau.debut)], limit=1):
                raise ValidationError(self.env._("%s already has a shift at that time.", creneau.employee_id.name))
