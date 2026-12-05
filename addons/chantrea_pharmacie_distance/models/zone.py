"""Zones de livraison d'une pharmacie et leurs frais forfaitaires (lot 19, D100)."""
from odoo import fields, models


class ChantreaDistanceZone(models.Model):
    _name = "chantrea.distance.zone"
    _description = "Delivery zone"
    _order = "pharmacie_id, sequence, name"

    name = fields.Char(string="Zone", required=True, translate=True,
                       help="Shown to the patient, e.g. « Kampot town », « Up to 5 km ».")
    sequence = fields.Integer(default=10)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    frais = fields.Monetary(string="Delivery fee", required=True, default=1.0)
    active = fields.Boolean(default=True)
