from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_police_ticket = fields.Selection(
        related="company_id.root_id.chantrea_police_ticket", readonly=False)
    chantrea_ordonnance_mode = fields.Selection(
        related="company_id.root_id.chantrea_ordonnance_mode", readonly=False)
    chantrea_stupefiant_ordonnance = fields.Boolean(
        related="company_id.root_id.chantrea_stupefiant_ordonnance", readonly=False)
    chantrea_ordonnance_reprise_max = fields.Integer(
        related="company_id.root_id.chantrea_ordonnance_reprise_max", readonly=False)
    chantrea_validation_serveur = fields.Selection(
        related="company_id.root_id.chantrea_validation_serveur", readonly=False)
    chantrea_pin_pharmacien_connecte = fields.Boolean(
        related="company_id.root_id.chantrea_pin_pharmacien_connecte", readonly=False)
    chantrea_remise_max = fields.Float(related="company_id.root_id.chantrea_remise_max", readonly=False)
    chantrea_retour_accord = fields.Boolean(related="company_id.root_id.chantrea_retour_accord", readonly=False)
    chantrea_verification_delai = fields.Integer(related="company_id.root_id.chantrea_verification_delai",
                                                 readonly=False)
    chantrea_retours_alerte = fields.Float(related="company_id.root_id.chantrea_retours_alerte", readonly=False)
    pos_chantrea_etiquettes = fields.Selection(related="pos_config_id.chantrea_etiquettes", readonly=False)
    pos_chantrea_etiquette_largeur = fields.Integer(related="pos_config_id.chantrea_etiquette_largeur", readonly=False)
    pos_chantrea_etiquette_hauteur = fields.Integer(related="pos_config_id.chantrea_etiquette_hauteur", readonly=False)
