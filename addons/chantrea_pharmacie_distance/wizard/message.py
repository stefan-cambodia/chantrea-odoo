"""Message au patient, ou motif d'annulation, depuis une commande à distance (lot 19)."""
from odoo import fields, models


class ChantreaDistanceMessage(models.TransientModel):
    _name = "chantrea.distance.message"
    _description = "Message to the patient"

    commande_id = fields.Many2one("chantrea.commande.distance", string="Order", required=True, ondelete="cascade")
    annulation = fields.Boolean(string="Cancellation")
    texte = fields.Text(string="Message", required=True)

    def action_envoyer(self):
        self.ensure_one()
        commande = self.commande_id
        commande.check_access("write")
        if self.annulation:
            commande.action_annuler(self.texte)
        else:
            commande._envoyer_patient(self.texte)
        return {"type": "ir.actions.act_window_close"}
