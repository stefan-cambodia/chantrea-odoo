import logging
import re
from datetime import timedelta

from odoo import api, fields, models, tools
from odoo.exceptions import AccessError, ValidationError

_logger = logging.getLogger(__name__)

ESSAIS_MAX = 5
BLOCAGE = timedelta(minutes=15)
PORTEE_JETON = "chantrea_pharmacie_pos.validation_delivrance"
# Une portée par objet d'accord : un jeton de délivrance ne vaut pas accord de remise ou de crédit, et
# inversement. Remise, retour et crédit signent aussi ce que le pharmacien a approuvé (« plafond ») : le
# serveur vérifie que la vente ne va pas au-delà (audit du lot 16).
PORTEES = {"delivrance": PORTEE_JETON, "accord": "chantrea_pharmacie_pos.accord_remise_retour",
           "credit": "chantrea_pharmacie_pos.accord_credit",
           # Médicament contre-indiqué pour l'âge, la grossesse ou l'allaitement du patient (lot 34, D151) : le
           # « plafond » est la liste des médicaments approuvés (modèles de produit).
           "contre_indication": "chantrea_pharmacie_pos.accord_contre_indication"}
PLAFOND = re.compile(r"[0-9.|]{0,200}")


def jeton_validation(env, delivrance_uuid, employe_id, objet="delivrance", plafond=""):
    """Jeton signé (HMAC, clé de la base) : ce pharmacien a validé cette délivrance (D43), ou approuvé
    cette remise / ce retour / ce crédit jusqu'à ce plafond (D61, D68)."""
    message = f"{delivrance_uuid}:{employe_id}" if objet == "delivrance" else f"{delivrance_uuid}:{employe_id}:{plafond}"
    return tools.hmac(env(su=True), PORTEES[objet], message)


class HrEmployee(models.Model):
    """Code de validation des pharmaciens (D43) : haché sur le serveur, jamais envoyé à la caisse,
    contrairement au PIN de connexion dont pos_hr charge l'empreinte SHA-1 dans chaque caisse."""
    _inherit = "hr.employee"

    chantrea_code_validation = fields.Char(
        string="Validation code", compute="_compute_chantrea_code_validation",
        inverse="_inverse_chantrea_code_validation", groups="hr.group_hr_user,chantrea_pharmacie.groupe_manager",
        help="6 to 12 digits, typed by the pharmacist to approve a prescription or an exception at the till, and by "
             "any employee who closes a till with a cash difference. Checked by the server, never sent to the till: "
             "different from the till PIN.")
    chantrea_code_validation_hash = fields.Char(string="Validation code (hash)", groups="base.group_system", copy=False)
    chantrea_code_validation_defini = fields.Boolean(
        string="Has a validation code", compute="_compute_chantrea_code_validation_defini", compute_sudo=True)
    chantrea_validation_echecs = fields.Integer(string="Wrong validation codes", groups="base.group_system", copy=False)
    chantrea_validation_bloquee_jusqu = fields.Datetime(string="Validation blocked until", groups="base.group_system",
                                                        copy=False)

    def _compute_chantrea_code_validation(self):
        self.chantrea_code_validation = False

    def _inverse_chantrea_code_validation(self):
        for employe in self:
            code = (employe.chantrea_code_validation or "").strip()
            if not code:
                continue
            if not re.fullmatch(r"\d{6,12}", code):
                raise ValidationError(self.env._("The validation code must have 6 to 12 digits."))
            employe.sudo().write({
                "chantrea_code_validation_hash": self.env["res.users"]._crypt_context().hash(code),
                "chantrea_validation_echecs": 0, "chantrea_validation_bloquee_jusqu": False})

    @api.depends("chantrea_code_validation_hash")
    def _compute_chantrea_code_validation_defini(self):
        for employe in self:
            employe.chantrea_code_validation_defini = bool(employe.chantrea_code_validation_hash)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_pharmacien", "chantrea_code_validation_defini"]

    @api.model
    def chantrea_verifier_code(self, employe_id, code, delivrance_uuid, objet="delivrance", plafond=""):
        """Appelé par la caisse : vérifie le code de validation d'un pharmacien pour une délivrance, ou pour
        une remise / un retour (« accord ») ou un crédit jusqu'à un plafond.

        Renvoie {"ok": True, "jeton": …} ou {"ok": False, "erreur": "code" | "bloque" | "sans_code"}.
        Après 5 codes faux, le pharmacien est bloqué 15 minutes (pas de recherche du code par essais)."""
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users can check a pharmacist's code."))
        employe = self.browse(int(employe_id)).sudo().exists()
        if not (employe and employe.chantrea_pharmacien and employe.company_id in self.env.user.company_ids
                and isinstance(delivrance_uuid, str) and delivrance_uuid):
            raise AccessError(self.env._("This employee cannot approve dispensings here."))
        if objet not in PORTEES or not isinstance(plafond, str) or not PLAFOND.fullmatch(plafond):
            raise AccessError(self.env._("Unknown approval."))
        resultat = employe._chantrea_controler_code(code)
        if resultat != "ok":
            return {"ok": False, "erreur": resultat}
        return {"ok": True, "jeton": jeton_validation(self.env, delivrance_uuid, employe.id, objet, plafond)}

    def _chantrea_controler_code(self, code):
        """« ok », « code » (faux), « bloque » ou « sans_code ». Après 5 codes faux, l'employé est bloqué 15 minutes
        (pas de recherche du code par essais). Sert aux accords des pharmaciens et à la clôture d'une caisse (R9)."""
        self.ensure_one()
        employe = self.sudo()
        if not employe.chantrea_code_validation_hash:
            return "sans_code"
        maintenant = fields.Datetime.now()
        if employe.chantrea_validation_bloquee_jusqu and employe.chantrea_validation_bloquee_jusqu > maintenant:
            return "bloque"
        if self.env["res.users"]._crypt_context().verify(str(code or ""), employe.chantrea_code_validation_hash):
            employe.write({"chantrea_validation_echecs": 0, "chantrea_validation_bloquee_jusqu": False})
            return "ok"
        echecs = employe.chantrea_validation_echecs + 1
        if echecs >= ESSAIS_MAX:
            employe.write({"chantrea_validation_echecs": 0, "chantrea_validation_bloquee_jusqu": maintenant + BLOCAGE})
            _logger.warning("Code de validation de %s : %d essais faux (utilisateur %s), bloqué 15 minutes.",
                            employe.name, ESSAIS_MAX, self.env.user.login)
            employe._chantrea_code_bloque("caisse")
            return "bloque"
        employe.chantrea_validation_echecs = echecs
        return "code"

    def _chantrea_code_bloque(self, lieu):
        """Point d'extension : le code de cet employé vient d'être bloqué 15 minutes, à la caisse (« caisse ») ou à
        la borne de pointage (« borne »). Les alertes préviennent les destinataires de sa pharmacie (R12)."""


class HrEmployeePublic(models.Model):
    """Fiche publique (lue par les caissiers à l'ouverture de la caisse) : seulement « a un code »."""
    _inherit = "hr.employee.public"

    chantrea_code_validation_defini = fields.Boolean(related="employee_id.chantrea_code_validation_defini")
