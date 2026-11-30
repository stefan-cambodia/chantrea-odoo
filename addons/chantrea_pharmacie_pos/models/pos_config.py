from odoo import api, fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Lus par la caisse (pos.config est chargé en entier).
    chantrea_controle_visa = fields.Selection(related="company_id.chantrea_controle_visa")
    chantrea_police_ticket = fields.Selection(related="company_id.chantrea_police_ticket")
    chantrea_pin_pharmacien_connecte = fields.Boolean(related="company_id.chantrea_pin_pharmacien_connecte")
    chantrea_pharmacie_nom = fields.Char(related="chantrea_pharmacie_id.name", string="Pharmacy name")
    chantrea_pharmacie_nom_km = fields.Char(related="chantrea_pharmacie_id.nom_km", string="Pharmacy name in Khmer")
    chantrea_licence_numero = fields.Char(
        string="Licence No.", compute="_compute_chantrea_licence_numero", compute_sudo=True,
        help="Number of the licence in force, printed on receipts.")

    @api.depends("chantrea_pharmacie_id.licence_ids")
    def _compute_chantrea_licence_numero(self):
        for config in self:
            config.chantrea_licence_numero = config.chantrea_pharmacie_id.licence_id.numero or False
