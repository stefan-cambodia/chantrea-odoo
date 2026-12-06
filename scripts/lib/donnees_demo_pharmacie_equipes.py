# Démo pharmacie, lot 21 (équipes et pharmacien présent), à lancer après la démo de base :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --equipes
# - horaires d'ouverture des deux pharmacies (lundi-samedi 7 h 30 - 20 h, dimanche 8 h - 12 h) ;
# - employé du manager (code de validation 555555) : il autorise une vente sans pharmacien pointé ;
# - planning du mois dernier, de cette semaine et de la suivante (Phnom Penh sans pharmacien de 14 h à 20 h :
#   alerte de couverture), pointages du mois dernier (retards, un créneau manqué) pour le relevé des heures ;
# - Sokha pointé maintenant à Phnom Penh ; personne à Siem Reap : vente sur ordonnance bloquée et période
#   « sans pharmacien » ouverte.
import random
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import fields

Creneau = env["chantrea.equipe.creneau"]
if Creneau.search_count([("note", "=", "DEMO")]):
    print("Lot 21 : données de démo déjà chargées.")
else:
    aleatoire = random.Random(21)
    pharmacies = env["chantrea.pharmacie"].search([], order="id")
    pp, sr = pharmacies[0], pharmacies[1]
    Employe = env["hr.employee"]
    sokha = Employe.search([("name", "=", "Sokha Chan (DEMO)")], limit=1)
    dara = Employe.search([("name", "=", "Dara Kim (DEMO)")], limit=1)
    vanna = Employe.search([("name", "=", "Vanna Sok (DEMO)")], limit=1)
    sreymom = Employe.search([("name", "=", "Sreymom Ouk (DEMO)")], limit=1)
    manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
    if manager and not Employe.search_count([("user_id", "=", manager.id)]):
        Employe.create({"name": "Manager (DEMO)", "company_id": manager.company_id.id, "user_id": manager.id,
                        "job_title": "Pharmacies manager", "pin": "5555", "chantrea_code_validation": "555555"})

    for pharmacie in pharmacies:
        if not pharmacie.horaires_id:
            pharmacie.horaires_id = env["resource.calendar"].create({
                "name": f"{pharmacie.name} opening hours", "tz": "Asia/Phnom_Penh",
                "company_id": pharmacie.company_id.id,
                "attendance_ids": [(5, 0, 0)] + [
                    (0, 0, {"name": f"Day {jour}", "dayofweek": str(jour), "hour_from": 7.5, "hour_to": 20.0,
                            "day_period": "morning"}) for jour in range(6)] + [
                    (0, 0, {"name": "Sunday", "dayofweek": "6", "hour_from": 8.0, "hour_to": 12.0,
                            "day_period": "morning"})]})

    # Créneaux d'un jour ouvré (lundi-samedi) : (pharmacie, employé, début, fin).
    def creneaux_du_jour(jour):
        if jour.weekday() == 6:
            return [(pp, sokha, 8.0, 12.0), (sr, vanna, 8.0, 12.0)]
        lignes = [(pp, sokha, 7.5, 14.0), (pp, dara, 7.5, 14.0), (pp, dara, 14.5, 20.0), (sr, sreymom, 7.5, 14.0),
                  (sr, sreymom, 14.5, 20.0)]
        if jour.weekday() < 5:
            lignes.append((sr, vanna, 7.5, 20.0))  # le samedi, Siem Reap n'a pas de pharmacien
        return lignes

    aujourd_hui = fields.Date.today()
    premier = aujourd_hui.replace(day=1) - relativedelta(months=1)
    lundi = aujourd_hui - timedelta(days=aujourd_hui.weekday())
    jours = [premier + timedelta(days=n) for n in range((aujourd_hui.replace(day=1) - premier).days)]
    jours += [lundi + timedelta(days=n) for n in range(14)]
    valeurs = []
    for jour in sorted(set(jours)):
        for pharmacie, employe, debut, fin in creneaux_du_jour(jour):
            valeurs.append({"pharmacie_id": pharmacie.id, "employee_id": employe.id, "date": jour,
                            "heure_debut": debut, "heure_fin": fin, "note": "DEMO"})
    creneaux = Creneau.create(valeurs)

    # Pointages du mois dernier : arrivée de 10 minutes en avance à 25 minutes en retard, un créneau manqué par
    # employé.
    passes = creneaux.filtered(lambda c: c.date < aujourd_hui.replace(day=1))
    manques = {employe: aleatoire.choice(passes.filtered(lambda c: c.employee_id == employe).ids)
               for employe in passes.employee_id}
    pointages = []
    for creneau in passes:
        if creneau.id == manques[creneau.employee_id]:
            continue
        arrivee = creneau.debut + timedelta(minutes=aleatoire.choice([-10, -5, -2, 0, 3, 5, 8, 15, 25]))
        depart = creneau.fin + timedelta(minutes=aleatoire.randint(0, 15))
        pointages.append({"employee_id": creneau.employee_id.id, "check_in": arrivee, "check_out": depart,
                          "in_mode": "kiosk", "out_mode": "kiosk"})
    env["hr.attendance"].create(pointages)

    # Aujourd'hui : Sokha pointé à Phnom Penh depuis une heure ; personne à Siem Reap.
    if not env["hr.attendance"].search_count([("employee_id", "=", sokha.id), ("check_out", "=", False)]):
        env["hr.attendance"].create({"employee_id": sokha.id, "in_mode": "kiosk",
                                     "check_in": fields.Datetime.now() - timedelta(hours=1)})
    env["chantrea.equipe.periode"]._cron_releve()
    env.cr.commit()
    print(f"Lot 21 : {len(creneaux)} créneaux, {len(pointages)} pointages, horaires des pharmacies, "
          "Sokha pointé à Phnom Penh.")
