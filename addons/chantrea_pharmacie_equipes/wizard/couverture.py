"""Couverture d'une semaine : heures d'ouverture sans pharmacien prévu au planning (D105)."""
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models
from odoo.tools import format_date

from .recopie import lundi


class ChantreaEquipeCouverture(models.TransientModel):
    _name = "chantrea.equipe.couverture"
    _description = "Pharmacist coverage of a week"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True)
    semaine = fields.Date(string="Week of", required=True, default=lambda self: lundi(fields.Date.context_today(self)))
    resultat = fields.Html(string="Opening hours without a pharmacist", compute="_compute_resultat", sanitize=False)

    @api.depends("pharmacie_id", "semaine")
    def _compute_resultat(self):
        for assistant in self:
            if not (assistant.pharmacie_id and assistant.semaine):
                assistant.resultat = False
                continue
            debut = lundi(assistant.semaine)
            trous = assistant.pharmacie_id._chantrea_trous(debut, debut + timedelta(days=6))
            if trous is None:
                assistant.resultat = Markup("<p class='text-warning'>%s</p>") % self.env._(
                    "Set the opening hours of the pharmacy first (pharmacy form, Opening hours).")
            elif not trous:
                assistant.resultat = Markup("<p class='text-success'>%s</p>") % self.env._(
                    "A pharmacist is planned during all the opening hours of the week.")
            else:
                assistant.resultat = Markup("<ul>%s</ul>") % Markup().join(
                    Markup("<li>%s %s – %s</li>") % (format_date(self.env, a.date(), date_format="EEE d MMM"),
                                                     a.strftime("%H:%M"), b.strftime("%H:%M")) for a, b in trous)

    @api.model
    def default_get(self, champs):
        valeurs = super().default_get(champs)
        if "pharmacie_id" in champs and not valeurs.get("pharmacie_id"):
            pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)], limit=2)
            if len(pharmacies) == 1:
                valeurs["pharmacie_id"] = pharmacies.id
        return valeurs
