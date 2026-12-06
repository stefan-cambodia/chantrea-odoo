"""Recopie d'une semaine du planning sur une autre (D105)."""
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

from ..models.hr_employee import MANAGERS


def lundi(jour):
    return jour - timedelta(days=jour.weekday())


class ChantreaEquipeRecopie(models.TransientModel):
    _name = "chantrea.equipe.recopie"
    _description = "Copy a week of shifts"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True)
    source = fields.Date(string="Copy the week of", required=True,
                         default=lambda self: lundi(fields.Date.context_today(self)))
    cible = fields.Date(string="To the week of", required=True,
                        default=lambda self: lundi(fields.Date.context_today(self)) + timedelta(days=7))

    @api.model
    def default_get(self, champs):
        valeurs = super().default_get(champs)
        if "pharmacie_id" in champs and not valeurs.get("pharmacie_id"):
            pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)], limit=2)
            if len(pharmacies) == 1:
                valeurs["pharmacie_id"] = pharmacies.id
        return valeurs

    def action_recopier(self):
        self.ensure_one()
        if not self.env.user.has_group(MANAGERS):
            raise UserError(self.env._("Only a pharmacies manager plans the shifts."))
        source, cible = lundi(self.source), lundi(self.cible)
        if source == cible:
            raise UserError(self.env._("Choose two different weeks."))
        Creneau = self.env["chantrea.equipe.creneau"]
        creneaux = Creneau.search([("pharmacie_id", "=", self.pharmacie_id.id), ("date", ">=", source),
                                   ("date", "<=", source + timedelta(days=6))])
        ecart = cible - source
        copies, sautes = Creneau.browse(), 0
        for creneau in creneaux:
            date = creneau.date + ecart
            if Creneau.search_count([("employee_id", "=", creneau.employee_id.id), ("date", "=", date),
                                     ("heure_debut", "<", creneau.heure_fin), ("heure_fin", ">", creneau.heure_debut)],
                                    limit=1):
                sautes += 1
                continue
            copies |= creneau.copy({"date": date})
        message = self.env._("%s shift(s) copied.", len(copies))
        if sautes:
            message += " " + self.env._("%s skipped: the employee already has a shift at that time.", sautes)
        return {"type": "ir.actions.client", "tag": "display_notification", "params": {
            "message": message, "type": "success" if not sautes else "warning",
            "next": {"type": "ir.actions.act_window_close"}}}
