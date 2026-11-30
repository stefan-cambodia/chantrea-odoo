from odoo import fields, models

MODES_TAUX = [("officiel", "Official rate of the day"), ("fixe", "Fixed till rate")]


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    # Riels à la caisse : réglés pour la pharmacie, repris par toutes ses caisses (modifiables une à une).
    chantrea_taux_mode = fields.Selection(
        MODES_TAUX, string="Riel rate", default="officiel", required=True,
        help="Official rate: the last USD/KHR rate published by the GDT (or NBC). "
             "Fixed rate: the rate posted in the pharmacy, for example 4,000 riels per dollar.")
    chantrea_taux_fixe = fields.Float(string="Fixed till rate", default=4000.0, digits=(12, 2),
                                      help="Riels for 1 US dollar when the rate is fixed.")
    chantrea_arrondi_khr = fields.Integer(
        string="Riel rounding", default=100,
        help="Smallest riel note given back: amounts to pay in riels are rounded up to it.")

    _check_chantrea_taux_fixe = models.Constraint(
        "CHECK(chantrea_taux_mode != 'fixe' OR chantrea_taux_fixe > 0)",
        "The fixed till rate must be greater than zero.")
    _check_chantrea_arrondi_khr = models.Constraint(
        "CHECK(chantrea_arrondi_khr > 0)", "The riel rounding must be greater than zero.")

    def action_nouvelle_caisse(self):
        """Les caisses de pharmacie se connectent avec les employés (PIN) : un pharmacien doit
        pouvoir valider une ordonnance sur la caisse."""
        action = super().action_nouvelle_caisse()
        self.env["pos.config"].browse(action["res_id"]).module_pos_hr = True
        return action
