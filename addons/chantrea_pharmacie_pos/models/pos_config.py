from odoo import api, fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Lus par la caisse (pos.config est chargé en entier).
    chantrea_controle_visa = fields.Selection(related="company_id.chantrea_controle_visa")
    chantrea_police_ticket = fields.Selection(related="company_id.chantrea_police_ticket")
    chantrea_pin_pharmacien_connecte = fields.Boolean(related="company_id.chantrea_pin_pharmacien_connecte")
    chantrea_ordonnance_mode = fields.Selection(related="company_id.chantrea_ordonnance_mode")
    chantrea_validation_serveur = fields.Selection(related="company_id.chantrea_validation_serveur")
    chantrea_stupefiant_ordonnance = fields.Boolean(related="company_id.chantrea_stupefiant_ordonnance")
    chantrea_remise_max = fields.Float(related="company_id.chantrea_remise_max")
    chantrea_retour_accord = fields.Boolean(related="company_id.chantrea_retour_accord")
    chantrea_pharmacie_nom = fields.Char(related="chantrea_pharmacie_id.name", string="Pharmacy name")
    chantrea_pharmacie_nom_km = fields.Char(related="chantrea_pharmacie_id.nom_km", string="Pharmacy name in Khmer")
    # Étiquettes de délivrance (lot 12, D64), réglées caisse par caisse.
    chantrea_etiquettes = fields.Selection(
        [("aucune", "No labels"), ("ticket", "On the receipt printer"), ("etiquette", "On a label printer")],
        string="Dispensing labels", default="ticket", required=True,
        help="One label per medicine after the receipt. Receipt printer: same roll, one cut per label. "
             "Label printer: printer of the computer, printed by the browser at the size below.")
    chantrea_etiquette_largeur = fields.Integer(string="Label width (mm)", default=70)
    chantrea_etiquette_hauteur = fields.Integer(string="Label height (mm)", default=40)
    chantrea_licence_numero = fields.Char(
        string="Licence No.", compute="_compute_chantrea_licence_numero", compute_sudo=True,
        help="Number of the licence in force, printed on receipts.")

    # Taux des riels (chantrea_caisse) : celui de la pharmacie, modifiable caisse par caisse.
    chantrea_taux_mode = fields.Selection(compute="_compute_chantrea_riels_pharmacie", store=True, readonly=False)
    chantrea_taux_fixe = fields.Float(compute="_compute_chantrea_riels_pharmacie", store=True, readonly=False)
    chantrea_arrondi_khr = fields.Integer(compute="_compute_chantrea_riels_pharmacie", store=True, readonly=False)

    @api.depends("chantrea_pharmacie_id.chantrea_taux_mode", "chantrea_pharmacie_id.chantrea_taux_fixe",
                 "chantrea_pharmacie_id.chantrea_arrondi_khr")
    def _compute_chantrea_riels_pharmacie(self):
        for config in self:
            pharmacie = config.chantrea_pharmacie_id
            if pharmacie:
                config.chantrea_taux_mode = pharmacie.chantrea_taux_mode
                config.chantrea_taux_fixe = pharmacie.chantrea_taux_fixe
                config.chantrea_arrondi_khr = pharmacie.chantrea_arrondi_khr
            else:  # caisse hors pharmacie : réglages de chantrea_caisse inchangés
                config.chantrea_taux_mode = config.chantrea_taux_mode or "officiel"
                config.chantrea_taux_fixe = config.chantrea_taux_fixe or 4000.0
                config.chantrea_arrondi_khr = config.chantrea_arrondi_khr or 100

    @api.depends("chantrea_pharmacie_id.licence_ids")
    def _compute_chantrea_licence_numero(self):
        for config in self:
            config.chantrea_licence_numero = config.chantrea_pharmacie_id.licence_id.numero or False
