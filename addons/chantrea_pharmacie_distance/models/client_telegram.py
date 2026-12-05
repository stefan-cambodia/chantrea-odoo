"""Appels à l'API des bots Telegram (https://core.telegram.org/bots/api), lot 19, D96.

Relevé par interrogation (getUpdates) : le serveur d'une pharmacie n'a pas d'adresse publique pour un webhook.
Les tests remplacent `_appel` et `_telecharger` par un faux Telegram.
"""
import json
import logging

import requests

from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

URL = "https://api.telegram.org"
PARAM_JETON = "chantrea_pharmacie_distance.telegram_jeton"
PARAM_DECALAGE = "chantrea_pharmacie_distance.telegram_decalage"
TAILLE_MAX = 10 * 1024 * 1024  # 10 Mo par fichier (D96)


class ErreurTelegram(UserError):
    pass


class ClientTelegram:

    def __init__(self, env):
        self.env = env
        self.jeton = (env["ir.config_parameter"].sudo().get_param(PARAM_JETON) or "").strip()

    @property
    def actif(self):
        return bool(self.jeton)

    def _sans_jeton(self, erreur):
        """Texte d'une erreur réseau sans le jeton du bot (l'adresse appelée le contient ; journal, D9)."""
        texte = str(erreur)
        return texte.replace(self.jeton, "<token>") if self.jeton else texte

    def _appel(self, methode, donnees=None, fichiers=None):
        """POST https://api.telegram.org/bot<jeton>/<methode> → résultat (champ « result »)."""
        try:
            reponse = requests.post(f"{URL}/bot{self.jeton}/{methode}", data=donnees, files=fichiers, timeout=30)
        except requests.RequestException as erreur:
            raise ErreurTelegram(self.env._("Telegram cannot be reached: %s", self._sans_jeton(erreur))) from None
        try:
            resultat = reponse.json()
        except ValueError:
            resultat = {}
        if not resultat.get("ok"):
            raise ErreurTelegram(self.env._("Telegram refused %(method)s: %(message)s", method=methode,
                                            message=resultat.get("description") or reponse.status_code))
        return resultat.get("result")

    def _telecharger(self, chemin):
        try:
            reponse = requests.get(f"{URL}/file/bot{self.jeton}/{chemin}", timeout=60, stream=True)
            reponse.raise_for_status()
            contenu = b""
            for morceau in reponse.iter_content(65536):
                contenu += morceau
                if len(contenu) > TAILLE_MAX:
                    return None
            return contenu
        except requests.RequestException as erreur:
            raise ErreurTelegram(self.env._("Telegram cannot be reached: %s", self._sans_jeton(erreur))) from None

    # ------------------------------------------------------------------
    def nouvelles(self, decalage):
        """Messages reçus depuis le dernier relevé (sans attente : la tâche planifiée revient chaque minute)."""
        return self._appel("getUpdates", {
            "offset": decalage, "timeout": 0, "limit": 100,
            "allowed_updates": json.dumps(["message", "callback_query"])}) or []

    def envoyer(self, chat_id, texte, boutons=None, clavier=None):
        """Message texte ; `boutons` : [[(libellé, donnée)]] sous le message ; `clavier` : clavier de réponse
        (dict Telegram) ou False pour le retirer."""
        donnees = {"chat_id": chat_id, "text": texte[:4000]}
        if boutons:
            donnees["reply_markup"] = json.dumps({"inline_keyboard": [
                [{"text": libelle, "callback_data": valeur} for libelle, valeur in rangee] for rangee in boutons]})
        elif clavier:
            donnees["reply_markup"] = json.dumps(clavier)
        elif clavier is False:
            donnees["reply_markup"] = json.dumps({"remove_keyboard": True})
        return self._appel("sendMessage", donnees)

    def envoyer_image(self, chat_id, image, legende=""):
        return self._appel("sendPhoto", {"chat_id": chat_id, "caption": legende[:1000]},
                           {"photo": ("khqr.png", image, "image/png")})

    def repondre_bouton(self, identifiant):
        try:
            self._appel("answerCallbackQuery", {"callback_query_id": identifiant})
        except ErreurTelegram as erreur:  # sans conséquence : le bouton reste « en cours » chez le patient
            _logger.info("answerCallbackQuery : %s", erreur)

    def fichier(self, file_id, taille=0):
        """Contenu d'un fichier envoyé par le patient, None s'il dépasse 10 Mo."""
        if taille and taille > TAILLE_MAX:
            return None
        info = self._appel("getFile", {"file_id": file_id}) or {}
        if not info.get("file_path") or (info.get("file_size") or 0) > TAILLE_MAX:
            return None
        return self._telecharger(info["file_path"])
