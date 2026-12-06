from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ResCompany(models.Model):
    _inherit = "res.company"

    # Réglages de la société mère (comme les autres réglages des pharmacies), D116 à D118.
    chantrea_alertes_resume_heure = fields.Float(
        string="Daily summary at", default=8.0,
        help="Time of day (pharmacy time zone) from which the daily summary is sent, once a day.")
    chantrea_alertes_fenetre = fields.Integer(
        string="Grouping window (minutes)", default=5,
        help="Instant alerts of a pharmacy are grouped: after one message, the next ones wait for this "
             "many minutes and leave together.")

    @api.constrains("chantrea_alertes_resume_heure", "chantrea_alertes_fenetre")
    def _chantrea_controler_alertes(self):
        for societe in self:
            if not 0 <= societe.chantrea_alertes_resume_heure < 24:
                raise ValidationError(self.env._("The hour of the daily summary must be between 0:00 and 23:59."))
            if not 1 <= societe.chantrea_alertes_fenetre <= 120:
                raise ValidationError(self.env._("The grouping window must be between 1 and 120 minutes."))


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_alertes_resume_heure = fields.Float(related="company_id.root_id.chantrea_alertes_resume_heure",
                                                 readonly=False)
    chantrea_alertes_fenetre = fields.Integer(related="company_id.root_id.chantrea_alertes_fenetre", readonly=False)
