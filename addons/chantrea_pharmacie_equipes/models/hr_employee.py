"""Pointage des employés des pharmacies (D103) et présence d'un pharmacien (D104).

Un employé est « pointé » dans une pharmacie quand il a un pointage ouvert (arrivée sans départ) commencé depuis
moins de HEURES_MAX heures : un départ oublié ne fait pas d'un pharmacien un présent pour toujours. La pharmacie d'un
employé est celle de sa société (une pharmacie = une branche, D2).
"""
import logging
from datetime import timedelta

from odoo import api, fields, models, tools
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)

MANAGERS = "chantrea_pharmacie.groupe_manager"
HEURES_MAX = 16  # au-delà, un pointage sans départ ne compte plus comme une présence
ESSAIS_PIN = 5  # PIN faux à la borne avant blocage
BLOCAGE_PIN = timedelta(minutes=15)
PORTEE_SANS_PHARMACIEN = "chantrea_pharmacie_equipes.sans_pharmacien"


def jeton_sans_pharmacien(env, uuid, employe_id):
    """Jeton signé (HMAC, clé de la base) : ce manager a autorisé cette vente sans pharmacien pointé (D104)."""
    return tools.hmac(env(su=True), PORTEE_SANS_PHARMACIEN, f"{uuid}:{employe_id}")


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    chantrea_manager_pharmacies = fields.Boolean(
        string="Pharmacies manager", compute="_compute_chantrea_manager_pharmacies",
        help="The user of this employee is a pharmacies manager: they can allow, with their validation code, a sale "
             "that needs a pharmacist when none is checked in.")
    # Borne de pointage : PIN faux comptés, employé bloqué ensuite (pas de recherche du PIN par essais, D103).
    chantrea_pin_echecs = fields.Integer(string="Wrong kiosk PINs", groups="base.group_system", copy=False)
    chantrea_pin_bloque_jusqu = fields.Datetime(string="Kiosk blocked until", groups="base.group_system",
                                                copy=False)

    @api.depends("user_id")
    def _compute_chantrea_manager_pharmacies(self):
        managers = self.env.ref(MANAGERS).sudo().all_user_ids
        for employe in self:
            employe.chantrea_manager_pharmacies = bool(employe.user_id) and employe.user_id in managers

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_manager_pharmacies"]

    # ------------------------------------------------------------------
    # Présence
    # ------------------------------------------------------------------
    @api.model
    def _chantrea_presents(self, pharmacies, moment=None):
        """{pharmacie: employés pointés à cet instant (maintenant par défaut)}, lu sans droits."""
        moment = moment or fields.Datetime.now()
        pointages = self.env["hr.attendance"].sudo().search([
            ("employee_id.company_id", "in", pharmacies.company_id.ids), ("chantrea_controle", "=", True),
            ("check_in", "<=", moment), ("check_in", ">", moment - timedelta(hours=HEURES_MAX)),
            "|", ("check_out", "=", False), ("check_out", ">=", moment)])
        resultat = {pharmacie: self.browse() for pharmacie in pharmacies}
        par_societe = {pharmacie.company_id: pharmacie for pharmacie in pharmacies}
        for pointage in pointages:
            pharmacie = par_societe.get(pointage.employee_id.company_id)
            if pharmacie:
                resultat[pharmacie] |= pointage.employee_id
        return resultat

    @api.model
    def _chantrea_pharmacien_present(self, pharmacie, moment=None):
        return bool(self._chantrea_presents(pharmacie, moment)[pharmacie].filtered("chantrea_pharmacien"))

    def _chantrea_config_de_caisse(self, config_id):
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users can do this."))
        config = self.env["pos.config"].browse(int(config_id)).exists()
        config.check_access("read")
        if not config.chantrea_pharmacie_id:
            raise AccessError(self.env._("This till is not a pharmacy till."))
        return config

    @api.model
    def chantrea_presents(self, config_id):
        """Appelé par la caisse au chargement puis toutes les 5 minutes (D104) : employés pointés dans sa pharmacie."""
        config = self._chantrea_config_de_caisse(config_id)
        presents = self._chantrea_presents(config.chantrea_pharmacie_id)[config.chantrea_pharmacie_id]
        # Employés qui pointent à cette caisse : ceux de la pharmacie (la caisse charge aussi ceux de la société mère).
        pointables = self.sudo().search([("company_id", "=", config.chantrea_pharmacie_id.company_id.id)])
        # Managers qui peuvent autoriser une vente sans pharmacien (D104) : souvent rattachés à la société mère, donc
        # absents des employés chargés par la caisse ; seulement ceux qui ont un code de validation.
        societe = config.chantrea_pharmacie_id.company_id
        managers = self.sudo().search([
            ("user_id", "in", self.env.ref(MANAGERS).sudo().all_user_ids.filtered(
                lambda u: u.active and societe in u.company_ids).ids),
            ("chantrea_code_validation_hash", "!=", False)])
        return {"employes": presents.ids, "pharmaciens": presents.filtered("chantrea_pharmacien").ids,
                "pointables": pointables.ids,
                "managers": [{"id": m.id, "name": m.name, "chantrea_code_validation_defini": True} for m in managers]}

    # ------------------------------------------------------------------
    # Pointage à la caisse (D103) et accord d'un manager (D104)
    # ------------------------------------------------------------------
    @api.model
    def chantrea_pointer_caisse(self, employe_id, code, config_id, sens):
        """Arrivée (« arrivee ») ou départ (« depart ») d'un employé de la pharmacie, depuis la caisse, avec son code
        de validation vérifié ici (5 codes faux : bloqué 15 minutes). Renvoie {"ok": True, "present": bool} ou
        {"ok": False, "erreur": "code" | "bloque" | "sans_code" | "deja"}."""
        if sens not in ("arrivee", "depart"):
            raise AccessError(self.env._("Unknown attendance action."))
        config = self._chantrea_config_de_caisse(config_id)
        employe = self.browse(int(employe_id)).sudo().exists()
        if not employe or employe.company_id != config.chantrea_pharmacie_id.company_id:
            raise AccessError(self.env._("This employee does not work in this pharmacy."))
        resultat = employe._chantrea_controler_code(code)
        if resultat != "ok":
            return {"ok": False, "erreur": resultat}
        ouvert = self.env["hr.attendance"].sudo().search([("employee_id", "=", employe.id), ("check_out", "=", False)],
                                                         limit=1)
        lieu = self.env._("Till %s", config.name)
        present = bool(ouvert) and ouvert.check_in > fields.Datetime.now() - timedelta(hours=HEURES_MAX)
        if present != (sens == "depart"):
            return {"ok": False, "erreur": "deja", "present": present}
        if present:
            ouvert.write({"check_out": fields.Datetime.now(), "out_mode": "kiosk", "out_location": lieu})
            _logger.info("Départ de %s pointé à la caisse %s.", employe.name, config.name)
            return {"ok": True, "present": False}
        if ouvert:  # départ oublié la veille : fermé à l'arrivée, sans heures (audit du lot 31), à corriger par un manager
            ouvert.write({"check_out": ouvert.check_in, "out_mode": "technical"})
        self.env["hr.attendance"].sudo().create({
            "employee_id": employe.id, "check_in": fields.Datetime.now(), "in_mode": "kiosk", "in_location": lieu,
            "chantrea_controle": True})
        _logger.info("Arrivée de %s pointée à la caisse %s.", employe.name, config.name)
        return {"ok": True, "present": True}

    @api.model
    def chantrea_accord_sans_pharmacien(self, employe_id, code, uuid):
        """Un manager des pharmacies autorise une vente sans pharmacien pointé (D104), avec son code de validation.
        Renvoie {"ok": True, "jeton": …} (jeton lié à la vente) ou {"ok": False, "erreur": …}."""
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users can do this."))
        employe = self.browse(int(employe_id)).sudo().exists()
        if not (employe and employe.chantrea_manager_pharmacies and isinstance(uuid, str) and uuid
                and (employe.company_id in self.env.user.company_ids
                     or employe.user_id.company_ids & self.env.user.company_ids)):
            raise AccessError(self.env._("This employee cannot allow a sale without a pharmacist."))
        resultat = employe._chantrea_controler_code(code)
        if resultat != "ok":
            return {"ok": False, "erreur": resultat}
        return {"ok": True, "jeton": jeton_sans_pharmacien(self.env, uuid, employe.id)}

    # ------------------------------------------------------------------
    # Borne de pointage (contrôleur hérité)
    # ------------------------------------------------------------------
    def _chantrea_essai_pin(self, pin):
        """« ok », « faux » ou « bloque » : code tapé à la borne d'une pharmacie (D103). C'est le code de validation,
        haché sur le serveur, et non le PIN de la caisse, dont chaque caisse reçoit l'empreinte (audit du lot 31).
        Compteur propre à la borne : des essais à la borne ne bloquent pas les accords à la caisse."""
        self.ensure_one()
        employe = self.sudo()
        maintenant = fields.Datetime.now()
        if employe.chantrea_pin_bloque_jusqu and employe.chantrea_pin_bloque_jusqu > maintenant:
            return "bloque"
        if employe.chantrea_code_validation_hash and pin and self.env["res.users"]._crypt_context().verify(
                str(pin), employe.chantrea_code_validation_hash):
            employe.write({"chantrea_pin_echecs": 0, "chantrea_pin_bloque_jusqu": False})
            return "ok"
        echecs = employe.chantrea_pin_echecs + 1
        if echecs >= ESSAIS_PIN:
            employe.write({"chantrea_pin_echecs": 0, "chantrea_pin_bloque_jusqu": maintenant + BLOCAGE_PIN})
            _logger.warning("Borne de pointage : %d codes faux pour %s, bloqué 15 minutes.", ESSAIS_PIN, employe.name)
            employe._chantrea_code_bloque("borne")
            return "bloque"
        employe.chantrea_pin_echecs = echecs
        return "faux"


class HrEmployeePublic(models.Model):
    """Fiche publique (lue par les caissiers à l'ouverture de la caisse) : « est manager des pharmacies »."""
    _inherit = "hr.employee.public"

    chantrea_manager_pharmacies = fields.Boolean(related="employee_id.chantrea_manager_pharmacies")
