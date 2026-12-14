"""Alertes immédiates (D118) : file par pharmacie, envoyée groupée."""
import logging
from datetime import timedelta

import pytz

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

TYPES = [
    ("derogation", "Dispensing on an exception"),
    ("stupefiant", "Narcotic or psychotropic dispensed"),
    ("rappel", "Lot recall launched"),
    ("anomalie", "Sale to check after synchronisation"),
    ("sans_pharmacien", "Sales without a pharmacist checked in"),
    ("code_bloque", "Validation code blocked"),
]


class ChantreaAlerte(models.Model):
    """Un événement sensible, écrit par le serveur seulement. Ne garde ni nom de patient ni détail de santé :
    le détail reste dans Odoo (la vente, le rappel), derrière les droits de chacun."""
    _name = "chantrea.alerte"
    _description = "Instant alert"
    _order = "id desc"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True)
    type = fields.Selection(TYPES, string="Type", required=True)
    reference = fields.Char(string="Reference",
                            help="Number of the sale or of the recall; start of the period without a pharmacist; "
                                 "employee and time of a blocked validation code.")
    periode_id = fields.Many2one("chantrea.equipe.periode", string="Period without a pharmacist", readonly=True,
                                 ondelete="set null")
    date = fields.Datetime(string="Date", default=fields.Datetime.now, required=True)
    envoyee_le = fields.Datetime(string="Sent on", readonly=True)

    _unique = models.Constraint("UNIQUE(pharmacie_id, type, reference)", "This alert already exists.")

    def texte(self):
        """Phrase dans la langue du contexte, sans donnée de santé."""
        self.ensure_one()
        _ = self.env._
        return {
            "derogation": _("Medicine dispensed on an exception (sale %s)", self.reference),
            "stupefiant": _("Narcotic or psychotropic dispensed (sale %s)", self.reference),
            "rappel": _("Lot recall %s launched: affected stock is in quarantine", self.reference),
            "anomalie": _("Sale %s to check after synchronisation", self.reference),
            "sans_pharmacien": (
                _("Medicines that need a pharmacist sold while none was checked in, since %s", self.reference)
                if self.periode_id else
                _("Medicines that need a pharmacist sold while none was checked in, on %s (sales sent late by a till)",
                  self.reference)),
            "code_bloque": _("Validation code blocked for 15 minutes after 5 wrong codes: %s. If it was not "
                             "them, someone is trying their code.", self.reference),
        }[self.type]

    @api.model
    def _declarer(self, pharmacie, type_, reference, date=None, periode=None):
        """Idempotent : la même vente rejouée par la caisse ne prévient pas deux fois."""
        if not pharmacie or not reference:
            return self.browse()
        existante = self.sudo().search([("pharmacie_id", "=", pharmacie.id), ("type", "=", type_),
                                        ("reference", "=", reference)], limit=1)
        if existante:
            return existante
        valeurs = {"pharmacie_id": pharmacie.id, "type": type_, "reference": reference}
        if date:
            valeurs["date"] = date
        if periode:
            valeurs["periode_id"] = periode.id
        return self.sudo().create(valeurs)

    @api.model
    def _declarer_sans_pharmacien(self, pharmacie, periode, moment):
        """Une seule alerte par période sans pharmacien (et non une par vente) ; une vente reçue en retard, hors de
        toute période relevée, compte pour sa journée."""
        if periode:
            return self._declarer(pharmacie, "sans_pharmacien", periode.debut_local(), date=moment, periode=periode)
        fuseau = pytz.timezone(pharmacie._chantrea_fuseau())
        jour = pytz.utc.localize(moment).astimezone(fuseau).strftime("%d/%m/%Y")
        return self._declarer(pharmacie, "sans_pharmacien", jour, date=moment)

    @api.model
    def _cron_chantrea_envoyer(self):
        """Chaque minute : une pharmacie dont rien n'est parti depuis la fenêtre reçoit tout ce qui attend, en un
        message ; sinon cela attend la fin de la fenêtre (D118)."""
        maintenant = fields.Datetime.now()
        fenetre = timedelta(minutes=self.env.company.sudo().root_id.chantrea_alertes_fenetre or 5)
        en_attente = self.sudo().search([("envoyee_le", "=", False)])
        for pharmacie, alertes in en_attente.grouped("pharmacie_id").items():
            if pharmacie.chantrea_alerte_envoyee and maintenant - pharmacie.chantrea_alerte_envoyee < fenetre:
                continue
            destinataires = self.env["chantrea.alerte.destinataire"].sudo().search(
                [("pharmacie_id", "=", pharmacie.id), ("immediat", "=", True)])
            try:  # une pharmacie en échec n'empêche pas les autres (audit du lot 31)
                with self.env.cr.savepoint():
                    alertes.envoyee_le = maintenant
                    if not destinataires:
                        continue
                    pharmacie.chantrea_alerte_envoyee = maintenant
                    pharmacie._alertes_envoyer(destinataires, lambda moi, alertes=alertes: (
                        moi.env._("Alert"), [a.with_env(moi.env).sudo().texte() for a in alertes]))
            except Exception:  # noqa: BLE001
                _logger.exception("Alertes de %s non envoyées.", pharmacie.name)
