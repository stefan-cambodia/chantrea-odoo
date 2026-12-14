"""Réglages du déstockage (lot 32, D141, D143) : société mère, recopiés sur les branches (pharmacies)."""
from odoo import fields, models

CHAMPS = (
    "chantrea_destockage_jours_1", "chantrea_destockage_remise_1",
    "chantrea_destockage_jours_2", "chantrea_destockage_remise_2",
    "chantrea_destockage_jours_3", "chantrea_destockage_remise_3",
    "chantrea_destockage_arret",
)


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_destockage_jours_1 = fields.Integer(
        string="First step (days before expiry)", default=120,
        help="A lot that will expire unsold gets a short-expiry discount proposal from this many days before its "
             "expiry date. 0: no short-expiry discount.")
    chantrea_destockage_remise_1 = fields.Float(string="First step discount (%)", default=20.0, digits=(5, 1))
    chantrea_destockage_jours_2 = fields.Integer(string="Second step (days before expiry)", default=90)
    chantrea_destockage_remise_2 = fields.Float(string="Second step discount (%)", default=35.0, digits=(5, 1))
    chantrea_destockage_jours_3 = fields.Integer(string="Third step (days before expiry)", default=60)
    chantrea_destockage_remise_3 = fields.Float(string="Third step discount (%)", default=50.0, digits=(5, 1))
    chantrea_destockage_arret = fields.Integer(
        string="Stop short-expiry sales (days before expiry)", default=30,
        help="The discount stops this many days before the expiry date: the rest of the lot goes to quarantine, to be "
             "returned to the supplier or destroyed. The patient has time to finish the treatment.")

    _check_chantrea_destockage = models.Constraint(
        "CHECK(chantrea_destockage_jours_1 >= 0 AND chantrea_destockage_jours_2 >= 0 "
        "AND chantrea_destockage_jours_3 >= 0 AND chantrea_destockage_arret >= 0 "
        "AND chantrea_destockage_remise_1 BETWEEN 0 AND 100 AND chantrea_destockage_remise_2 BETWEEN 0 AND 100 "
        "AND chantrea_destockage_remise_3 BETWEEN 0 AND 100)",
        "Short-expiry steps: days cannot be negative and discounts are between 0 and 100 %.")

    def _get_company_root_delegated_field_names(self):
        return super()._get_company_root_delegated_field_names() + list(CHAMPS)

    def _chantrea_paliers_destockage(self):
        """Paliers [(jours, remise)] de la société mère, du plus loin de la péremption au plus proche ; les paliers
        à 0 jour ou sans remise sont ignorés, et un palier n'est retenu que s'il est plus proche que le précédent."""
        racine = self.sudo().root_id
        paliers, precedent = [], None
        for rang in (1, 2, 3):
            jours, remise = racine[f"chantrea_destockage_jours_{rang}"], racine[f"chantrea_destockage_remise_{rang}"]
            if jours > 0 and remise > 0 and (precedent is None or jours < precedent):
                paliers.append((jours, remise))
                precedent = jours
        return paliers


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_destockage_jours_1 = fields.Integer(related="company_id.root_id.chantrea_destockage_jours_1",
                                                 readonly=False)
    chantrea_destockage_remise_1 = fields.Float(related="company_id.root_id.chantrea_destockage_remise_1",
                                                readonly=False)
    chantrea_destockage_jours_2 = fields.Integer(related="company_id.root_id.chantrea_destockage_jours_2",
                                                 readonly=False)
    chantrea_destockage_remise_2 = fields.Float(related="company_id.root_id.chantrea_destockage_remise_2",
                                                readonly=False)
    chantrea_destockage_jours_3 = fields.Integer(related="company_id.root_id.chantrea_destockage_jours_3",
                                                 readonly=False)
    chantrea_destockage_remise_3 = fields.Float(related="company_id.root_id.chantrea_destockage_remise_3",
                                                readonly=False)
    chantrea_destockage_arret = fields.Integer(related="company_id.root_id.chantrea_destockage_arret", readonly=False)
