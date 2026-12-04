from odoo import models


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def action_nouvelle_caisse(self):
        action = super().action_nouvelle_caisse()
        self.env["pos.config"].browse(action["res_id"])._chantrea_assurer_compte_client()
        return action
