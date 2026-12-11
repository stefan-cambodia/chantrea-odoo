# Démo pharmacie, lot 25 (ventes à vérifier), à lancer après l'historique des ventes et avant les alertes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --verifications
# L'historique ancien a été vérifié au fil des semaines par le manager (jamais impliqué dans les ventes de démo) :
# ventes de plus de cinq jours vérifiées (« justified », « corrected » pour les ordonnances), en lot comme le fait
# l'assistant « Mark as checked ». Restent à vérifier les cinq derniers jours, dont les plus anciens (au-delà du délai
# de trois jours) sont en retard : liste « Sales to check », tableau de bord et résumé quotidien.
from datetime import timedelta

from odoo import fields

Vente = env["pos.order"]
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
if Vente.search_count([("chantrea_verifiee", "=", True)]):
    print("Lot 25 : vérifications de démo déjà chargées.")
elif not manager:
    print("Lot 25 : pas de manager de démo, rien à vérifier.")
else:
    derniere = Vente.search([], order="date_order desc", limit=1).date_order or fields.Datetime.now()
    anciennes = Vente.search([("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False),
                              ("date_order", "<", derniere - timedelta(days=5))], order="date_order")
    ordonnances = anciennes.filtered(lambda v: "delivrance" in v.sudo().chantrea_ecart_ids.mapped("cause"))
    (anciennes - ordonnances).with_user(manager)._chantrea_marquer_verifiees(
        "justifiee", "Reviewed at the weekly check (demo).")
    ordonnances.with_user(manager)._chantrea_marquer_verifiees(
        "corrigee", "Prescription details completed from the paper copy (demo).")
    env.cr.commit()
    restantes = Vente.search([("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False)])
    print(f"Lot 25 : {len(anciennes)} ventes anciennes vérifiées par le manager, {len(restantes)} à vérifier dont "
          f"{len(restantes.filtered('chantrea_en_retard'))} en retard.")
