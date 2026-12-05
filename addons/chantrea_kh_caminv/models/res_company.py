"""Réglages et connexion CamInv de la société mère (lot 18, D94). Secrets et jetons : administrateurs seulement."""
import secrets
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from .client import ClientCamInv

SYSTEME = "base.group_system"
URLS = {  # adresses du SDK communautaire, à confirmer par la GDDE avec les identifiants
    "sandbox": "https://api-sandbox.e-invoice.gov.kh",
    "production": "https://api.e-invoice.gov.kh",
}
CHEMIN_RETOUR = "/chantrea_caminv/retour"


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_caminv_environnement = fields.Selection(
        [("sandbox", "Test (sandbox)"), ("production", "Production")], string="CamInv environment",
        default="sandbox", groups=SYSTEME)
    chantrea_caminv_url = fields.Char(string="CamInv API address", groups=SYSTEME,
                                      compute="_compute_chantrea_caminv_url", store=True, readonly=False,
                                      help="Given by the GDDE with the credentials.")
    chantrea_caminv_client_id = fields.Char(string="CamInv client ID", groups=SYSTEME, copy=False)
    chantrea_caminv_client_secret = fields.Char(string="CamInv client secret", groups=SYSTEME, copy=False)
    chantrea_caminv_etat_connexion = fields.Char(string="CamInv state", groups=SYSTEME, copy=False,
                                                 help="Random value of the connection under way (anti-forgery).")
    chantrea_caminv_etat_expire = fields.Datetime(string="CamInv state expiry", groups=SYSTEME, copy=False)
    chantrea_caminv_jeton = fields.Char(string="CamInv access token", groups=SYSTEME, copy=False)
    chantrea_caminv_jeton_expire = fields.Datetime(string="CamInv token expiry", groups=SYSTEME, copy=False)
    chantrea_caminv_renouvellement = fields.Char(string="CamInv refresh token", groups=SYSTEME, copy=False)
    chantrea_caminv_endpoint_id = fields.Char(string="CamInv member ID", copy=False, readonly=True)
    chantrea_caminv_tin = fields.Char(string="CamInv TIN", copy=False, readonly=True)
    chantrea_caminv_nom = fields.Char(string="CamInv company name", copy=False, readonly=True)
    chantrea_caminv_actif = fields.Boolean(string="Connected to CamInv", compute="_compute_chantrea_caminv_actif")
    chantrea_caminv_derniere_releve = fields.Datetime(string="CamInv last update", copy=False, readonly=True)

    @api.depends("chantrea_caminv_environnement")
    def _compute_chantrea_caminv_url(self):
        for societe in self:
            societe.chantrea_caminv_url = URLS.get(societe.chantrea_caminv_environnement or "sandbox")

    @api.depends("chantrea_caminv_endpoint_id")
    def _compute_chantrea_caminv_actif(self):
        for societe in self:
            racine = societe.sudo().root_id
            societe.chantrea_caminv_actif = bool(racine.chantrea_caminv_endpoint_id
                                                 and racine.chantrea_caminv_renouvellement)

    def _chantrea_caminv_url_retour(self):
        base = self.env["ir.config_parameter"].sudo().get_param("web.base.url", "").rstrip("/")
        return f"{base}{CHEMIN_RETOUR}"

    def _chantrea_caminv_verifier_admin(self):
        if not (self.env.su or self.env.user.has_group(SYSTEME)):
            raise AccessError(self.env._("Only an administrator can connect the company to CamInv."))

    def action_chantrea_caminv_connecter(self):
        """Liste blanche de l'adresse de retour, puis le portail CamInv où la société autorise Odoo."""
        self._chantrea_caminv_verifier_admin()
        societe = self.sudo().root_id
        client = ClientCamInv(societe)
        url_retour = societe._chantrea_caminv_url_retour()
        client.configurer_redirection(url_retour)
        etat = secrets.token_urlsafe(24)
        societe.write({"chantrea_caminv_etat_connexion": etat,
                       "chantrea_caminv_etat_expire": fields.Datetime.now() + timedelta(minutes=15)})
        return {"type": "ir.actions.act_url", "url": client.url_connexion(url_retour, etat), "target": "self"}

    def _chantrea_caminv_retour(self, jeton_autorisation, etat):
        """Retour du portail : l'état doit être celui de la connexion en cours (15 min)."""
        self._chantrea_caminv_verifier_admin()
        societe = self.sudo().root_id
        attendu = societe.chantrea_caminv_etat_connexion
        if not (attendu and etat and secrets.compare_digest(attendu, etat)
                and societe.chantrea_caminv_etat_expire and societe.chantrea_caminv_etat_expire > fields.Datetime.now()):
            raise UserError(self.env._("This CamInv connection is not the one under way, or it has expired: "
                                       "start it again from the settings."))
        if not jeton_autorisation:
            raise UserError(self.env._("CamInv did not return an authorisation."))
        societe.write({"chantrea_caminv_etat_connexion": False, "chantrea_caminv_etat_expire": False})
        return ClientCamInv(societe).echanger(jeton_autorisation)

    def action_chantrea_caminv_deconnecter(self):
        """Oublie les jetons (la révocation côté CamInv se fait sur son portail)."""
        self._chantrea_caminv_verifier_admin()
        self.sudo().root_id._chantrea_caminv_oublier()
        return True

    def _chantrea_caminv_oublier(self):
        self.sudo().write({
            "chantrea_caminv_jeton": False, "chantrea_caminv_jeton_expire": False,
            "chantrea_caminv_renouvellement": False, "chantrea_caminv_endpoint_id": False,
            "chantrea_caminv_tin": False, "chantrea_caminv_nom": False})

    def write(self, vals):
        """Adresse de l'API en https seulement ; changée (ou environnement changé), la connexion est oubliée : les
        jetons ne partent jamais vers une autre adresse que celle où ils ont été obtenus (F7)."""
        url = vals.get("chantrea_caminv_url")
        if url and not str(url).lower().startswith("https://"):
            raise UserError(self.env._("The CamInv API address must start with https://."))
        suivie = "chantrea_caminv_url" in vals or "chantrea_caminv_environnement" in vals
        avant = {societe.id: societe.sudo().chantrea_caminv_url for societe in self} if suivie else {}
        resultat = super().write(vals)
        if suivie:
            changees = self.filtered(lambda s: s.sudo().chantrea_caminv_url != avant[s.id])
            if changees:
                changees._chantrea_caminv_oublier()
        return resultat


class ResPartner(models.Model):
    _inherit = "res.partner"

    chantrea_caminv_endpoint_id = fields.Char(
        string="CamInv member ID", groups="account.group_account_invoice", tracking=True, help="Identifier of the customer on CamInv (KHUID…), if known: invoices are "
                                         "delivered to its CamInv inbox.")


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_caminv_environnement = fields.Selection(related="company_id.root_id.chantrea_caminv_environnement",
                                                     readonly=False)
    chantrea_caminv_url = fields.Char(related="company_id.root_id.chantrea_caminv_url", readonly=False)
    chantrea_caminv_client_id = fields.Char(related="company_id.root_id.chantrea_caminv_client_id", readonly=False)
    chantrea_caminv_client_secret = fields.Char(related="company_id.root_id.chantrea_caminv_client_secret",
                                                readonly=False)
    chantrea_caminv_actif = fields.Boolean(related="company_id.chantrea_caminv_actif")
    chantrea_caminv_nom = fields.Char(related="company_id.root_id.chantrea_caminv_nom")
    chantrea_caminv_endpoint_id = fields.Char(related="company_id.root_id.chantrea_caminv_endpoint_id")

    def action_chantrea_caminv_connecter(self):
        self.execute()  # identifiants saisis enregistrés d'abord
        return self.company_id.action_chantrea_caminv_connecter()

    def action_chantrea_caminv_deconnecter(self):
        return self.company_id.action_chantrea_caminv_deconnecter()
