from odoo import fields, models


class ReportPosOrder(models.Model):
    """Analyse des ventes de caisse par pharmacie (en plus de la caisse, de la session et du vendeur)."""
    _inherit = "report.pos.order"

    chantrea_pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)

    def _select(self):
        return super()._select() + """,
            (SELECT c.chantrea_pharmacie_id FROM pos_config c WHERE c.id = ps.config_id) AS chantrea_pharmacie_id"""
