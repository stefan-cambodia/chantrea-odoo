"""Lot 25 (fin de la mise à jour, toutes les extensions de la caisse chargées) : ventes à vérifier d'avant les
causes (D119) reprises, une ligne par écart ; activités « Check the sale » closes (D121 : plus d'activité par vente)."""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def _debut(texte):
    """Début d'un texte d'écart, avant ses détails (« Sold without a pharmacist checked in: … »)."""
    return texte.split(":", 1)[0].strip()


def reprendre_ecarts(env):
    """Cause de chaque écart retrouvée en refaisant le contrôle dans chaque langue active (le texte a été écrit dans
    celle du destinataire de l'époque) ; à défaut, par le début du texte vu sur les autres ventes (les données
    ont pu changer depuis : pointages, stock). Sinon « autre »."""
    commandes = env["pos.order"].search([("chantrea_a_verifier", "=", True), ("chantrea_ecart_ids", "=", False)])
    langues = env["res.lang"].search([("active", "=", True)]).mapped("code")
    causes_par_commande, debuts = {}, {}
    for commande in commandes:
        causes = {}
        for langue in langues:
            try:
                with env.cr.savepoint():  # une erreur SQL n'interrompt pas toute la mise à jour
                    anomalies = commande.with_context(lang=langue)._chantrea_anomalies()
            except Exception:  # noqa: BLE001 — une vente illisible ne bloque pas la mise à jour
                _logger.warning("Lot 25 : causes de %s non retrouvées.", commande.name, exc_info=True)
                break
            for texte in anomalies:
                cause = getattr(texte, "cause", "autre")
                causes[str(texte)] = cause
                debuts.setdefault(_debut(str(texte)), set()).add(cause)
        causes_par_commande[commande] = causes
    debuts = {debut: next(iter(c)) for debut, c in debuts.items() if len(c) == 1}
    valeurs = []
    for commande, causes in causes_par_commande.items():
        for texte in (commande.chantrea_anomalie or "").split("\n"):
            if texte.strip():
                cause = causes.get(texte) or debuts.get(_debut(texte), "autre")
                valeurs.append({"order_id": commande.id, "cause": cause, "texte": texte})
    env["chantrea.vente.ecart"].create(valeurs)
    return len(valeurs), len(commandes)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    nb_ecarts, nb_commandes = reprendre_ecarts(env)
    activites = env["mail.activity"].search([("res_model", "=", "chantrea.pharmacie"),
                                             ("note", "like", 'data-oe-model="pos.order"')])
    nombre = len(activites)
    activites.unlink()
    _logger.info("Lot 25 : %d écart(s) repris sur %d vente(s), %d activité(s) « Check the sale » closes.",
                 nb_ecarts, nb_commandes, nombre)
