from odoo import models


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def action_nouvelle_caisse(self):
        """Les caisses de pharmacie se connectent avec les employés (PIN) : un pharmacien doit
        pouvoir valider une ordonnance sur la caisse."""
        action = super().action_nouvelle_caisse()
        self.env["pos.config"].browse(action["res_id"]).module_pos_hr = True
        return action
