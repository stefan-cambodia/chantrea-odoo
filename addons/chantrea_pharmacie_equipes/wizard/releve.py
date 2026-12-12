"""Relevé mensuel des heures pour la paie (D107) : par employé d'une pharmacie, d'après les pointages et le planning.
Pas de calcul de paie (module Paie d'Odoo : Enterprise)."""
import base64
import io
from collections import defaultdict
from datetime import timedelta

import pytz
import xlsxwriter
from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError

from ..models.hr_employee import MANAGERS

TOLERANCE_RETARD = timedelta(minutes=10)  # arrivée plus tard que le début du créneau + 10 minutes : retard (D107)


class ChantreaEquipeReleve(models.TransientModel):
    _name = "chantrea.equipe.releve"
    _description = "Monthly hours statement"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True)
    mois = fields.Date(string="Month", required=True,
                       default=lambda self: fields.Date.context_today(self).replace(day=1) - relativedelta(months=1))
    ligne_ids = fields.One2many("chantrea.equipe.releve.ligne", "releve_id", string="Employees")

    @api.model
    def default_get(self, champs):
        valeurs = super().default_get(champs)
        if "pharmacie_id" in champs and not valeurs.get("pharmacie_id"):
            pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)], limit=2)
            if len(pharmacies) == 1:
                valeurs["pharmacie_id"] = pharmacies.id
        return valeurs

    def _verifier_manager(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager reads the hours statement."))
        self.pharmacie_id.check_access("read")

    def _bornes(self):
        premier = self.mois.replace(day=1)
        return premier, premier + relativedelta(months=1) - timedelta(days=1)

    def action_calculer(self):
        self.ensure_one()
        self._verifier_manager()
        premier, dernier = self._bornes()
        self.mois = premier
        # Lignes écrites par le calcul seulement (audit du lot 31 : des heures saisies à la main s'imprimaient).
        self.sudo().ligne_ids = [(5, 0, 0)] + [(0, 0, valeurs) for valeurs in self._calculer(premier, dernier).values()]
        return {"type": "ir.actions.act_window", "res_model": self._name, "res_id": self.id, "view_mode": "form",
                "target": "new", "name": self.env._("Hours statement")}

    def _calculer(self, premier, dernier):
        """{employé: valeurs de la ligne}, et le détail par jour (pour le PDF) dans « detail »."""
        pharmacie = self.pharmacie_id.sudo()
        pointages = self.env["hr.attendance"].sudo().search([
            ("employee_id.company_id", "=", pharmacie.company_id.id), ("date", ">=", premier), ("date", "<=", dernier)],
            order="check_in")
        creneaux = self.env["chantrea.equipe.creneau"].sudo().search([
            ("pharmacie_id", "=", pharmacie.id), ("date", ">=", premier), ("date", "<=", dernier)], order="debut")
        employes = (pointages.employee_id | creneaux.employee_id).sorted("name")
        par_employe = defaultdict(lambda: self.env["hr.attendance"])
        for pointage in pointages:
            par_employe[pointage.employee_id] |= pointage
        resultat = {}
        for employe in employes:
            siens = par_employe[employe]
            prevus = creneaux.filtered(lambda c: c.employee_id == employe)
            retards, minutes_retard, absences = 0, 0, 0
            for creneau in prevus:
                pendant = siens.filtered(lambda p: p.check_in < creneau.fin and (p.check_out or creneau.fin) > creneau.debut
                                         - timedelta(hours=2))
                if not pendant:
                    absences += 1
                    continue
                arrivee = min(pendant.mapped("check_in"))
                if arrivee > creneau.debut + TOLERANCE_RETARD:
                    retards += 1
                    minutes_retard += int((arrivee - creneau.debut).total_seconds() // 60)
            resultat[employe] = {
                "employee_id": employe.id,
                "pharmacien": employe.chantrea_pharmacien,
                "jours": len(set(siens.mapped("date"))),
                "heures": round(sum(siens.mapped("worked_hours")), 2),
                "heures_prevues": round(sum(prevus.mapped("duree")), 2),
                "heures_supplementaires": round(sum(siens.mapped("overtime_hours")), 2),
                "retards": retards,
                "minutes_retard": minutes_retard,
                "absences": absences,
                "sans_depart": len(siens.filtered(lambda p: not p.check_out or p.out_mode == "technical")),
            }
        return resultat

    def _detail(self, employe):
        """Lignes du PDF d'un employé : un pointage par ligne, heures locales, créneau prévu ce jour-là."""
        premier, dernier = self._bornes()
        pharmacie = self.pharmacie_id.sudo()
        fuseau = pytz.timezone(pharmacie._chantrea_fuseau())
        local = lambda instant: pytz.utc.localize(instant).astimezone(fuseau) if instant else False  # noqa: E731
        pointages = self.env["hr.attendance"].sudo().search([
            ("employee_id", "=", employe.id), ("date", ">=", premier), ("date", "<=", dernier)], order="check_in")
        creneaux = self.env["chantrea.equipe.creneau"].sudo().search([
            ("employee_id", "=", employe.id), ("pharmacie_id", "=", pharmacie.id), ("date", ">=", premier),
            ("date", "<=", dernier)])
        jours = sorted(set(pointages.mapped("date")) | set(creneaux.mapped("date")))
        lignes = []
        for jour in jours:
            prevu = ", ".join(c.display_name.split(" ")[-1] for c in creneaux.filtered(lambda c: c.date == jour))
            du_jour = pointages.filtered(lambda p: p.date == jour)
            for pointage in du_jour or [False]:
                lignes.append({
                    "jour": jour, "prevu": prevu,
                    "arrivee": local(pointage.check_in).strftime("%H:%M") if pointage else "",
                    "depart": local(pointage.check_out).strftime("%H:%M") if pointage and pointage.check_out else "",
                    "heures": pointage.worked_hours if pointage else 0.0,
                })
        return lignes

    def action_imprimer(self):
        self.ensure_one()
        self._verifier_manager()
        self.action_calculer()  # toujours d'après les pointages
        return self.env.ref("chantrea_pharmacie_equipes.action_rapport_releve").report_action(self)

    def _fichier_excel(self):
        tampon = io.BytesIO()
        classeur = xlsxwriter.Workbook(tampon, {"in_memory": True, "strings_to_formulas": False,
                                                "strings_to_urls": False})
        gras = classeur.add_format({"bold": True, "text_wrap": True, "valign": "top", "bg_color": "#EEEEEE"})
        heures = classeur.add_format({"num_format": "0.00"})
        feuille = classeur.add_worksheet(self.mois.strftime("%Y-%m"))
        feuille.write(0, 0, f"{self.pharmacie_id.name} — {self.mois.strftime('%m/%Y')}", gras)
        titres = [self.env._("Employee"), self.env._("Pharmacist"), self.env._("Days worked"), self.env._("Hours worked"),
                  self.env._("Hours planned"), self.env._("Extra hours"), self.env._("Late arrivals"),
                  self.env._("Minutes late"), self.env._("Planned shifts not worked"),
                  self.env._("Attendances without check-out")]
        for colonne, titre in enumerate(titres):
            feuille.write(2, colonne, titre, gras)
        feuille.set_column(0, 0, 28)
        feuille.set_column(1, len(titres) - 1, 14)
        for rang, ligne in enumerate(self.ligne_ids, start=3):
            feuille.write_string(rang, 0, ligne.employee_id.name or "")
            feuille.write(rang, 1, self.env._("Yes") if ligne.pharmacien else "")
            feuille.write_number(rang, 2, ligne.jours)
            for colonne, valeur in ((3, ligne.heures), (4, ligne.heures_prevues), (5, ligne.heures_supplementaires)):
                feuille.write_number(rang, colonne, valeur, heures)
            for colonne, valeur in ((6, ligne.retards), (7, ligne.minutes_retard), (8, ligne.absences),
                                    (9, ligne.sans_depart)):
                feuille.write_number(rang, colonne, valeur)
        classeur.close()
        return tampon.getvalue()

    def action_excel(self):
        self.ensure_one()
        self._verifier_manager()
        self.action_calculer()  # toujours d'après les pointages
        piece = self.env["ir.attachment"].create({
            "name": f"Hours {self.pharmacie_id.name} {self.mois.strftime('%Y-%m')}.xlsx",
            "datas": base64.b64encode(self._fichier_excel()),
            "res_model": self._name, "res_id": self.id,
            "mimetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        })
        return {"type": "ir.actions.act_url", "url": f"/web/content/{piece.id}?download=true", "target": "self"}


class ChantreaEquipeReleveLigne(models.TransientModel):
    _name = "chantrea.equipe.releve.ligne"
    _description = "Monthly hours of an employee"
    _order = "employee_id"

    releve_id = fields.Many2one("chantrea.equipe.releve", string="Statement", required=True, ondelete="cascade")
    employee_id = fields.Many2one("hr.employee", string="Employee", readonly=True)
    pharmacien = fields.Boolean(string="Pharmacist", readonly=True)
    jours = fields.Integer(string="Days worked", readonly=True)
    heures = fields.Float(string="Hours worked", readonly=True)
    heures_prevues = fields.Float(string="Hours planned", readonly=True)
    heures_supplementaires = fields.Float(string="Extra hours", readonly=True,
                                          help="Worked extra hours computed by Odoo (Attendances settings).")
    retards = fields.Integer(string="Late arrivals", readonly=True,
                             help="Arrivals more than 10 minutes after the start of the planned shift.")
    minutes_retard = fields.Integer(string="Minutes late", readonly=True)
    absences = fields.Integer(string="Planned shifts not worked", readonly=True)
    sans_depart = fields.Integer(string="Attendances without check-out", readonly=True,
                                 help="Check-outs forgotten or closed automatically: to correct before the payroll.")
