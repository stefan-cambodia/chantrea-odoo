"""Code de validation bloqué après 5 codes faux, à la caisse ou à la borne : alerte immédiate (audit du lot 31, R12).
Un collègue peut bloquer exprès le pharmacien ; le blocage reste (il protège le code), les destinataires de la
pharmacie sont prévenus."""
import pytz

from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    def _chantrea_code_bloque(self, lieu):
        super()._chantrea_code_bloque(lieu)
        maintenant = fields.Datetime.now()
        for employe in self.sudo():
            for pharmacie in self.env["chantrea.pharmacie"].sudo().search([("company_id", "=", employe.company_id.id)]):
                heure = pytz.utc.localize(maintenant).astimezone(pytz.timezone(pharmacie._chantrea_fuseau()))
                self.env["chantrea.alerte"]._declarer(pharmacie, "code_bloque",
                                                      f"{employe.name}, {heure:%d/%m/%Y %H:%M}", date=maintenant)
