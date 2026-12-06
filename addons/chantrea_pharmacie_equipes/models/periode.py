"""Périodes où une caisse d'une pharmacie est ouverte sans aucun pharmacien pointé (D106)."""
import logging

import pytz
from markupsafe import Markup

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class ChantreaEquipePeriode(models.Model):
    _name = "chantrea.equipe.periode"
    _description = "Period without a pharmacist"
    _order = "debut desc"
    _rec_name = "pharmacie_id"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True,
                                   ondelete="cascade", readonly=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    debut = fields.Datetime(string="From", required=True, readonly=True)
    fin = fields.Datetime(string="To", readonly=True, help="Empty: still without a pharmacist.")
    duree = fields.Float(string="Hours", compute="_compute_duree", store=True)
    en_cours = fields.Boolean(string="Ongoing", compute="_compute_duree", store=True)
    note = fields.Char(string="Explanation", help="Written by a manager after checking.")

    @api.depends("debut", "fin")
    def _compute_duree(self):
        for periode in self:
            fin = periode.fin or fields.Datetime.now()
            periode.duree = max((fin - periode.debut).total_seconds() / 3600, 0.0) if periode.debut else 0.0
            periode.en_cours = not periode.fin

    def write(self, vals):
        # Écrite par la tâche planifiée (sudo) ; un manager n'y ajoute que son explication.
        from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur
        refuser_champs_serveur(self, vals, ("pharmacie_id", "debut", "fin"))
        return super().write(vals)

    @api.model
    def _cron_releve(self):
        """Toutes les 15 minutes (D106) : ouvre une période pour chaque pharmacie dont une caisse est ouverte sans
        pharmacien pointé, ferme celles qui ont de nouveau un pharmacien ou plus de caisse ouverte."""
        maintenant = fields.Datetime.now()
        ouvertes = self.env["pos.session"].sudo().search(
            [("state", "=", "opened"), ("config_id.chantrea_pharmacie_id", "!=", False)]).config_id.chantrea_pharmacie_id
        presents = self.env["hr.employee"]._chantrea_presents(ouvertes, maintenant) if ouvertes else {}
        sans = ouvertes.filtered(lambda p: not presents[p].filtered("chantrea_pharmacien"))
        en_cours = self.sudo().search([("fin", "=", False)])
        for periode in en_cours.filtered(lambda p: p.pharmacie_id not in sans):
            periode.fin = maintenant
            _logger.info("%s : de nouveau un pharmacien pointé (ou plus de caisse ouverte).", periode.pharmacie_id.name)
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").sudo().all_user_ids.filtered(
            lambda u: u.active and not u.share)
        for pharmacie in sans - en_cours.pharmacie_id:
            periode = self.sudo().create({"pharmacie_id": pharmacie.id, "debut": maintenant})
            for manager in managers.filtered(lambda u: pharmacie.company_id in u.company_ids):
                langue = self.with_context(lang=manager.lang or self.env.lang)
                pharmacie.activity_schedule(
                    "mail.mail_activity_data_todo", user_id=manager.id,
                    summary=langue.env._("Pharmacy open without a pharmacist"),
                    note=Markup("<p>%s</p>") % langue.env._(
                        "A till of %(pharmacy)s is open and no pharmacist is checked in (since %(time)s). Medicines "
                        "that need a pharmacist are blocked at the till.", pharmacy=pharmacie.name,
                        time=pytz.utc.localize(periode.debut).astimezone(pytz.timezone(pharmacie._chantrea_fuseau()))
                        .strftime("%d/%m/%Y %H:%M")))
            _logger.warning("%s : caisse ouverte sans pharmacien pointé.", pharmacie.name)
