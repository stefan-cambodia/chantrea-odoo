"""Lot 25 (fin de la mise à jour, toutes les extensions de la caisse chargées) : ventes à vérifier d'avant les causes (D119) reprises, une ligne par écart (cause retrouvée, sinon « autre ») ; activités
« Check the sale » closes (D121 : plus d'activité par vente)."""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    commandes = env["pos.order"].search([("chantrea_a_verifier", "=", True), ("chantrea_ecart_ids", "=", False)])
    valeurs = []
    for commande in commandes:
        # Cause retrouvée en refaisant le contrôle dans la langue où il avait été écrit (celle du pharmacien
        # responsable) : un écart dont le texte n'est plus produit à l'identique garde la cause « autre ».
        destinataire = commande.config_id.chantrea_pharmacie_id._destinataire_des_rappels()
        try:
            causes = {str(texte): getattr(texte, "cause", "autre") for texte in commande.with_context(
                lang=destinataire.lang or "en_US")._chantrea_anomalies()}
        except Exception:  # noqa: BLE001 — une vente illisible ne bloque pas la mise à jour
            _logger.warning("Lot 25 : causes de %s non retrouvées.", commande.name, exc_info=True)
            causes = {}
        valeurs += [{"order_id": commande.id, "cause": causes.get(texte, "autre"), "texte": texte}
                    for texte in (commande.chantrea_anomalie or "").split("\n") if texte.strip()]
    env["chantrea.vente.ecart"].create(valeurs)
    activites = env["mail.activity"].search([("res_model", "=", "chantrea.pharmacie"),
                                             ("note", "like", "data-oe-model"), ("note", "like", "pos.order")])
    nombre = len(activites)
    activites.unlink()
    _logger.info("Lot 25 : %d écart(s) repris sur %d vente(s), %d activité(s) « Check the sale » closes.",
                 len(valeurs), len(commandes), nombre)
