# Démo pharmacie, lot 23 (alertes poussées), à lancer après la démo de base :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --alertes
# - destinataires : le manager pour les deux pharmacies (résumé et alertes, par courriel), Sokha (pharmacien
#   responsable de Phnom Penh, utilisateur de démo) pour la sienne ; Vanna n'a pas d'utilisateur : Siem Reap n'a que
#   le manager ;
# - alertes immédiates des trois derniers jours de l'historique (dérogations, stupéfiants, ventes à vérifier, rappels
#   actifs) : celles d'avant aujourd'hui sont marquées envoyées, celles du jour partent groupées par la tâche
#   « instant alerts » (chaque minute) ;
# - résumé quotidien envoyé tout de suite à chaque destinataire.
# Les courriels arrivent dans le Mailpit de la démo.
from datetime import timedelta

from odoo import fields

Destinataire = env["chantrea.alerte.destinataire"]
if Destinataire.search_count([]):
    print("Lot 23 : données de démo déjà chargées.")
else:
    pharmacies = env["chantrea.pharmacie"].search([], order="id")
    pp = pharmacies[0]
    manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
    sokha = env["res.users"].search([("login", "=", "pharmacist@demo.example")], limit=1)
    for pharmacie in pharmacies:
        Destinataire.create({"pharmacie_id": pharmacie.id, "user_id": manager.id})
    if sokha:
        Destinataire.create({"pharmacie_id": pp.id, "user_id": sokha.id})

    # Alertes immédiates rejouées sur l'historique récent (le générateur de ventes ne passe pas par la caisse).
    # Trois derniers jours de l'historique, qui peut s'arrêter avant aujourd'hui (démo chargée il y a quelques jours).
    derniere = env["pos.order"].search([], order="date_order desc", limit=1).date_order or fields.Datetime.now()
    ventes = env["pos.order"].search([("date_order", ">=", derniere - timedelta(days=3)), ("state", "!=", "cancel"),
                                      ("config_id.chantrea_pharmacie_id", "!=", False)], order="date_order")
    for vente in ventes:
        vente._chantrea_alerter()
    Alerte = env["chantrea.alerte"]
    for rappel in env["chantrea.rappel"].search([("state", "=", "active")]):
        for pharmacie in rappel.pharmacie_ids:
            Alerte._declarer(pharmacie, "rappel", rappel.name)
    debut_du_jour = fields.Datetime.to_datetime(fields.Date.context_today(manager.with_env(env)))
    for alerte in Alerte.search([("envoyee_le", "=", False)]):
        vente = env["pos.order"].search([("name", "=", alerte.reference)], limit=1)
        if vente:
            alerte.date = vente.date_order
        if alerte.date < debut_du_jour:
            alerte.envoyee_le = alerte.date
    en_attente = Alerte.search_count([("envoyee_le", "=", False)])

    # Résumé quotidien : tout de suite, sans attendre l'heure réglée.
    aujourd_hui = pharmacies._alertes_maintenant().date()
    for pharmacie in pharmacies:
        destinataires = Destinataire.search([("pharmacie_id", "=", pharmacie.id), ("resume", "=", True)])
        pharmacie._alertes_envoyer(destinataires, pharmacie._alertes_fabrique_resume)
        pharmacie.chantrea_resume_envoye = aujourd_hui
    env.cr.commit()
    print(f"Lot 23 : {Destinataire.search_count([])} destinataires, {Alerte.search_count([])} alertes "
          f"({en_attente} du jour, envoyées groupées dans la minute), résumés envoyés (voir Mailpit).")
