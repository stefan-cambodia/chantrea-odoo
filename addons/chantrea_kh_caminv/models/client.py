"""Appels à l'API CamInv de la GDDE (lot 18, D94).

Documentation suivie : `developer.e-invoice.gov.kh` (miroir public `doc-caminv.netlify.app`). Flux « connect » :
la société autorise Odoo sur le portail CamInv, qui renvoie un `authToken` échangé contre un jeton d'accès (15 min)
et un jeton de renouvellement. Les appels d'administration (liste blanche des redirections, échange, renouvellement)
sont signés par l'identifiant et le secret du client (Basic) ; les autres par le jeton d'accès (Bearer).

Tous les appels passent par `_appel` : les tests le remplacent par un faux serveur.
"""
import base64
import logging
from datetime import timedelta
from urllib.parse import quote, urlencode

import requests

from odoo import fields
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)
DELAI = 30  # secondes
MARGE_JETON = timedelta(seconds=60)


class ErreurCamInv(UserError):
    """Réponse d'erreur de CamInv (ou serveur injoignable)."""


class ClientCamInv:

    def __init__(self, societe):
        self.societe = societe.sudo().root_id
        self.env = self.societe.env

    # ------------------------------------------------------------------
    # Transport
    # ------------------------------------------------------------------
    def _url(self, chemin):
        return f"{(self.societe.chantrea_caminv_url or '').rstrip('/')}{chemin}"

    def _entetes_basic(self):
        if not (self.societe.chantrea_caminv_client_id and self.societe.chantrea_caminv_client_secret):
            raise UserError(self.env._("Enter the CamInv client ID and secret in the settings first."))
        paire = f"{self.societe.chantrea_caminv_client_id}:{self.societe.chantrea_caminv_client_secret}"
        return {"Authorization": "Basic " + base64.b64encode(paire.encode()).decode()}

    def _appel(self, methode, chemin, entetes, json=None, params=None):
        """Un appel HTTP ; renvoie (statut, corps JSON ou texte)."""
        try:
            reponse = requests.request(methode, self._url(chemin), json=json, params=params, timeout=DELAI,
                                       headers={"Content-Type": "application/json", **entetes})
        except requests.RequestException as erreur:
            raise ErreurCamInv(self.env._("CamInv cannot be reached: %s", erreur)) from erreur
        try:
            corps = reponse.json()
        except ValueError:
            corps = reponse.text
        return reponse.status_code, corps

    def _verifier(self, statut, corps, quoi):
        if statut >= 400:
            message = corps.get("message") or corps.get("error_description") or corps if isinstance(corps, dict) \
                else corps
            _logger.warning("CamInv %s : %s %s", quoi, statut, message)
            raise ErreurCamInv(self.env._("CamInv refused %(what)s (%(status)s): %(message)s", what=quoi,
                                          status=statut, message=str(message)[:500]))
        return corps

    # ------------------------------------------------------------------
    # Connexion de la société (flux « connect »)
    # ------------------------------------------------------------------
    def configurer_redirection(self, url_retour):
        statut, corps = self._appel("POST", "/api/v1/configure/configure-redirect-url", self._entetes_basic(),
                                    json={"white_list_redirect_urls": [url_retour]})
        return self._verifier(statut, corps, "the redirect URL")

    def url_connexion(self, url_retour, etat):
        requete = urlencode({"client_id": self.societe.chantrea_caminv_client_id, "redirect_url": url_retour,
                             "state": etat})
        return self._url(f"/connect?{requete}")

    def echanger(self, jeton_autorisation):
        """authToken du portail → jetons et identité de la société sur CamInv."""
        statut, corps = self._appel("POST", "/api/v1/auth/authorize/connect", self._entetes_basic(),
                                    json={"auth_token": jeton_autorisation})
        corps = self._verifier(statut, corps, "the connection")
        if not isinstance(corps, dict) or not corps.get("access_token") or not corps.get("refresh_token"):
            raise ErreurCamInv(self.env._("CamInv did not return the connection tokens."))
        info = corps.get("business_info") or {}
        self.societe.write({
            "chantrea_caminv_jeton": corps["access_token"],
            "chantrea_caminv_jeton_expire": fields.Datetime.now() + timedelta(seconds=900),
            "chantrea_caminv_renouvellement": corps["refresh_token"],
            "chantrea_caminv_endpoint_id": info.get("endpoint_id"),
            "chantrea_caminv_tin": info.get("tin"),
            "chantrea_caminv_nom": info.get("company_name_en") or info.get("company_name_kh"),
        })
        return info

    def jeton(self):
        """Jeton d'accès valable, renouvelé s'il expire dans moins d'une minute."""
        societe = self.societe
        if not societe.chantrea_caminv_renouvellement:
            raise UserError(self.env._("Connect the company to CamInv first (Settings › CamInv)."))
        if societe.chantrea_caminv_jeton and societe.chantrea_caminv_jeton_expire and \
                societe.chantrea_caminv_jeton_expire > fields.Datetime.now() + MARGE_JETON:
            return societe.chantrea_caminv_jeton
        statut, corps = self._appel("POST", "/api/v1/auth/token", self._entetes_basic(),
                                    json={"refresh_token": societe.chantrea_caminv_renouvellement})
        corps = self._verifier(statut, corps, "the token renewal")
        jeton = isinstance(corps, dict) and (corps.get("token") or corps.get("access_token"))
        if not jeton:
            raise ErreurCamInv(self.env._("CamInv did not return an access token."))
        societe.write({"chantrea_caminv_jeton": jeton,
                       "chantrea_caminv_jeton_expire": fields.Datetime.now() + timedelta(
                           seconds=int(corps.get("expire_in") or corps.get("expires_in") or 900))})
        return jeton

    def _entetes_bearer(self):
        return {"Authorization": f"Bearer {self.jeton()}"}

    # ------------------------------------------------------------------
    # Documents
    # ------------------------------------------------------------------
    def soumettre(self, documents):
        """documents : [(type, xml en octets)] → (valides {index: {document_id, verification_link}},
        refusés {index: message})."""
        statut, corps = self._appel("POST", "/api/v1/document", self._entetes_bearer(), json={"documents": [
            {"document_type": type_, "document": base64.b64encode(xml).decode()} for type_, xml in documents]})
        if statut == 422:  # données refusées en bloc
            message = corps.get("message") if isinstance(corps, dict) else corps
            return {}, {i: str(message) for i in range(len(documents))}
        corps = self._verifier(statut, corps, "the documents")
        valides = {d["index"]: d for d in corps.get("valid_documents") or []}
        refuses = {d["index"]: d.get("message") or "" for d in corps.get("failed_documents") or []}
        return valides, refuses

    def detail(self, document_id):
        # Identifiant encodé : il ne peut viser un autre chemin de l'API (F5).
        statut, corps = self._appel("GET", f"/api/v1/document/{quote(str(document_id), safe='')}",
                                    self._entetes_bearer())
        return self._verifier(statut, corps, "the document details")

    def releve(self, depuis=None):
        """Documents modifiés depuis `depuis` : [{document_id, updated_at, type}]."""
        params = {"last_synced_at": fields.Datetime.to_string(depuis)} if depuis else None
        statut, corps = self._appel("GET", "/api/v1/document/poll", self._entetes_bearer(), params=params)
        corps = self._verifier(statut, corps, "the document updates")
        return corps if isinstance(corps, list) else corps.get("documents") or corps.get("data") or []
