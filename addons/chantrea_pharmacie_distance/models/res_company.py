"""Réglages des commandes à distance (lot 19), sur la société mère : communs aux pharmacies du client."""
from odoo import fields, models

from .client_telegram import PARAM_JETON

REGLES = [
    ("photo", "Checked prescription photo, no narcotics"),
    ("comptoir", "Same rules as at the counter"),
    ("aucune", "No prescription-only medicines"),
]


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_distance_retrait = fields.Boolean(string="Pick-up at the pharmacy", default=True)
    chantrea_distance_livraison = fields.Boolean(string="Delivery by the pharmacy", default=True)
    chantrea_distance_coursier = fields.Boolean(string="Delivery by a courier service", default=False)
    chantrea_distance_regle = fields.Selection(REGLES, string="Prescription-only medicines ordered remotely",
                                               default="photo", required=True)
    chantrea_distance_relance_jours = fields.Integer(string="Reminder after (days)", default=2)
    chantrea_distance_annulation_jours = fields.Integer(string="Cancellation proposed after (days)", default=7)

    def _chantrea_distance_modes(self):
        """Modes de remise proposés au patient, dans l'ordre (D100)."""
        racine = self.sudo().root_id
        return [mode for mode, actif in (("retrait", racine.chantrea_distance_retrait),
                                          ("livraison", racine.chantrea_distance_livraison),
                                          ("coursier", racine.chantrea_distance_coursier)) if actif]


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_distance_retrait = fields.Boolean(related="company_id.root_id.chantrea_distance_retrait", readonly=False)
    chantrea_distance_livraison = fields.Boolean(related="company_id.root_id.chantrea_distance_livraison",
                                                 readonly=False)
    chantrea_distance_coursier = fields.Boolean(related="company_id.root_id.chantrea_distance_coursier",
                                                readonly=False)
    chantrea_distance_regle = fields.Selection(related="company_id.root_id.chantrea_distance_regle", readonly=False)
    chantrea_distance_relance_jours = fields.Integer(related="company_id.root_id.chantrea_distance_relance_jours",
                                                     readonly=False)
    chantrea_distance_annulation_jours = fields.Integer(
        related="company_id.root_id.chantrea_distance_annulation_jours", readonly=False)
    chantrea_telegram_jeton = fields.Char(string="Telegram bot token", config_parameter=PARAM_JETON,
                                          groups="base.group_system",
                                          help="Given by @BotFather when the bot of the pharmacies is created. "
                                               "Empty: no bot, remote orders are entered by the staff.")
