from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"

    def _post(self, soft=True):
        """Un avoir fournisseur comptabilisé qui vient d'une commande d'un retour rejoint son avoir attendu (D79)."""
        postes = super()._post(soft=soft)
        self.env["chantrea.avoir.fournisseur"]._rattacher(postes)
        return postes
