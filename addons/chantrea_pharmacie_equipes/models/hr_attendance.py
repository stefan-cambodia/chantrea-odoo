from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur


class HrAttendance(models.Model):
    _inherit = "hr.attendance"

    chantrea_pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", compute="_compute_chantrea_pharmacie",
                                            store=True, index="btree_not_null")
    chantrea_pharmacien = fields.Boolean(related="employee_id.chantrea_pharmacien", store=True, string="Pharmacist")
    # Audit du lot 31 : seuls les pointages faits à la borne ou à la caisse, avec le code de l'employé, font un
    # « présent » (D104). Un pointage saisi ou corrigé à la main compte pour les heures, pas pour la présence.
    chantrea_controle = fields.Boolean(
        string="Checked in with the employee's code", readonly=True, copy=False,
        help="Made at the attendance kiosk or at the till with the employee's validation code. Only these attendances "
             "make a pharmacist present for the till; attendances entered or changed by hand count for the hours.")

    @api.depends("employee_id.company_id")
    def _compute_chantrea_pharmacie(self):
        pharmacies = {p.company_id: p for p in self.env["chantrea.pharmacie"].sudo().search(
            [("company_id", "in", self.employee_id.company_id.ids)])}
        for pointage in self:
            pointage.chantrea_pharmacie_id = pharmacies.get(pointage.employee_id.company_id, False)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, ("chantrea_controle",))
            # Le serveur pointe à la borne (contrôleur, après le code) et à la caisse (code vérifié) ; le badge et le
            # bouton de pointage d'Odoo sont refusés dans une pharmacie (controllers/kiosque.py). Saisi par un
            # utilisateur : pas contrôlé.
            vals.setdefault("chantrea_controle", self.env.su)
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, ("chantrea_controle",))
        if not self.env.su and {"employee_id", "check_in"} & set(vals):
            self.sudo().write({"chantrea_controle": False})  # corrigé à la main : ne fait plus un présent
        return super().write(vals)
