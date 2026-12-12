# Base de CHARGE, lots 21 à 27 (lot 31, D133), poste local uniquement : ajoute à la base de charge des pharmacies
# (scripts/charge_pharmacie.sh) environ trois mois d'activité des modules des lots 21 à 27, pour les mesurer
# (scripts/mesures_pharmacie.sh, docs/pharmacy/PERFORMANCES.md). Exécuté dans « odoo shell » par
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-21-27
# Un seul processus (mémoire du poste). Relançable : chaque étape terminée est notée, les semaines de ventes aussi.
#
# - équipes (lot 21) : horaires d'ouverture, deux pharmaciens et deux assistants par pharmacie, manager avec un code
#   de validation, planning des 13 dernières semaines et des deux suivantes, pointages (retards, créneaux manqués),
#   périodes sans pharmacien des créneaux manqués ;
# - ventes (lots 21 et 25) : chaque jour et dans chaque pharmacie, des ventes de médicaments « conseil » envoyées comme
#   par la caisse, dont celles d'un créneau sans pharmacien (à vérifier, parfois avec l'accord du manager) ; une
#   session par semaine et par pharmacie ; ventes à vérifier de plus de cinq jours vérifiées par le manager ;
# - alertes (lot 23) : le manager pour toutes les pharmacies, résumé et alertes ;
# - équilibrage (lot 26) : toutes les pharmacies reliées entre elles, calcul, environ la moitié des propositions
#   validées et reçues, quelques refus ;
# - prix (lot 27) : politique de la démo, calcul il y a trois mois puis appliqué par le manager, deux achats par mois
#   à d'autres prix (propositions à la confirmation), en partie appliqués ; historique daté en conséquence.
import os
import random
import time as chrono
import uuid
from collections import defaultdict
from datetime import datetime, time, timedelta

import pytz
from freezegun import freeze_time

from odoo import Command, fields
from odoo.exceptions import UserError

from odoo.addons.chantrea_pharmacie_equipes.models.hr_employee import jeton_sans_pharmacien

JOURS = int(os.environ.get("CHARGE_JOURS") or 91)
VENTES_PAR_JOUR = float(os.environ.get("CHARGE_VENTES_CONSEIL") or 6)  # ventes « conseil », par jour et pharmacie
FUSEAU = pytz.timezone("Asia/Phnom_Penh")
random.seed(31)


def utc(jour, heure, minute=0):
    """Heure locale (décimale : 7.5 = 7 h 30) d'un jour → UTC sans fuseau, comme Odoo les garde."""
    local = datetime.combine(jour, time(0)) + timedelta(hours=heure, minutes=minute)
    return FUSEAU.localize(local).astimezone(pytz.utc).replace(tzinfo=None)


admin = env.ref("base.user_admin")
pharmacies = env["chantrea.pharmacie"].search([], order="id")
if len(pharmacies) < 3:
    raise SystemExit("Base de charge absente : lancer d'abord scripts/charge_pharmacie.sh.")
mere = pharmacies[:1].company_id.root_id
env = env(user=admin, context=dict(env.context, allowed_company_ids=(mere | pharmacies.company_id).ids))
pharmacies = pharmacies.with_env(env)
Parametre = env["ir.config_parameter"]
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
if not manager:
    raise SystemExit("Manager de démo introuvable dans la base de charge.")
aujourd_hui = fields.Date.context_today(admin)
lundi = aujourd_hui - timedelta(days=JOURS)
lundi -= timedelta(days=lundi.weekday())
semaines = [lundi + timedelta(weeks=n) for n in range((aujourd_hui - lundi).days // 7 + 1)]
etapes = set(filter(None, (Parametre.get_param("chantrea.charge_lots21_27_etapes") or "").split(",")))


def etape_faite(nom):
    etapes.add(nom)
    Parametre.set_param("chantrea.charge_lots21_27_etapes", ",".join(sorted(etapes)))
    env.cr.commit()


def duree(debut):
    return f"{chrono.perf_counter() - debut:.1f} s"


# --- Équipes (lot 21) --------------------------------------------------------------------------------------------
Employe = env["hr.employee"]
Creneau = env["chantrea.equipe.creneau"]


def equipe(pharmacie):
    """(pharmaciens, assistants) de la pharmacie, deux de chaque, créés s'il en manque."""
    employes = Employe.search([("company_id", "=", pharmacie.company_id.id)], order="id")
    pharmaciens = employes.filtered("chantrea_pharmacien")
    assistants = employes - pharmaciens
    nouveaux = []
    for n in range(len(pharmaciens), 2):
        nouveaux.append({"name": f"Pharmacist {pharmacie.code}-{n + 1} (LOAD)", "chantrea_pharmacien": True,
                         "company_id": pharmacie.company_id.id, "pin": f"{pharmacie.id % 10}{n}11",
                         "chantrea_code_validation": f"{pharmacie.id % 10}{n}1111"})
    for n in range(len(assistants), 2):
        nouveaux.append({"name": f"Assistant {pharmacie.code}-{n + 1} (LOAD)", "company_id": pharmacie.company_id.id,
                         "pin": f"{pharmacie.id % 10}{n}22", "chantrea_code_validation": f"{pharmacie.id % 10}{n}2222"})
    if nouveaux:
        Employe.create(nouveaux)
        employes = Employe.search([("company_id", "=", pharmacie.company_id.id)], order="id")
        pharmaciens = employes.filtered("chantrea_pharmacien")
        assistants = employes - pharmaciens
    return pharmaciens[:2], assistants[:2]


equipes = {pharmacie.id: equipe(pharmacie) for pharmacie in pharmacies}
employe_manager = Employe.search([("user_id", "=", manager.id)], limit=1)
if not employe_manager:
    employe_manager = Employe.create({"name": "Manager (LOAD)", "company_id": manager.company_id.id,
                                      "user_id": manager.id, "pin": "5555", "chantrea_code_validation": "555555"})


def creneaux_du_jour(pharmacie, jour):
    """[(employé, début, fin)] : deux équipes (matin, soir) du lundi au samedi, le dimanche matin seulement."""
    pharmaciens, assistants = equipes[pharmacie.id]
    if jour.weekday() == 6:
        return [(pharmaciens[jour.isocalendar()[1] % 2], 8.0, 12.0), (assistants[0], 8.0, 12.0)]
    matin, soir = (0, 1) if jour.isocalendar()[1] % 2 else (1, 0)
    return [(pharmaciens[matin], 7.5, 14.0), (pharmaciens[soir], 14.0, 20.0),
            (assistants[matin], 7.5, 14.0), (assistants[soir], 14.0, 20.0)]


manques = set()  # (pharmacie, jour, heure de début) des créneaux de pharmacien manqués
if "equipes" not in etapes:
    debut = chrono.perf_counter()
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
    jours = [lundi + timedelta(days=n) for n in range((aujourd_hui - lundi).days + 14)]
    valeurs = [{"pharmacie_id": pharmacie.id, "employee_id": employe.id, "date": jour, "heure_debut": de,
                "heure_fin": a, "note": "LOAD"}
               for jour in jours for pharmacie in pharmacies for employe, de, a in creneaux_du_jour(pharmacie, jour)]
    creneaux = Creneau.create(valeurs)
    # Pointages des créneaux passés : de 10 minutes d'avance à 25 minutes de retard ; un créneau sur 60 manqué.
    pointages, periodes = [], []
    for creneau in creneaux.filtered(lambda c: c.date < aujourd_hui):
        if random.random() < 1 / 60:
            if creneau.pharmacien:
                periodes.append({"pharmacie_id": creneau.pharmacie_id.id, "debut": creneau.debut,
                                 "fin": creneau.fin, "note": "LOAD"})
            continue
        arrivee = creneau.debut + timedelta(minutes=random.choice([-10, -5, -2, 0, 0, 3, 5, 8, 15, 25]))
        depart = creneau.fin + timedelta(minutes=random.randint(0, 15))
        pointages.append({"employee_id": creneau.employee_id.id, "check_in": arrivee, "check_out": depart,
                          "in_mode": "kiosk", "out_mode": "kiosk"})
    env["hr.attendance"].create(pointages)  # odoo shell : superutilisateur, pointages de la borne (contrôlés)
    env["chantrea.equipe.periode"].sudo().create(periodes)
    etape_faite("equipes")
    print(f"Équipes : {len(creneaux)} créneaux, {len(pointages)} pointages, {len(periodes)} périodes sans "
          f"pharmacien ({duree(debut)}).", flush=True)

# --- Alertes (lot 23) : le manager reçoit tout, par courriel --------------------------------------------------------
if "alertes" not in etapes:
    Destinataire = env["chantrea.alerte.destinataire"]
    for pharmacie in pharmacies:
        if not Destinataire.search_count([("pharmacie_id", "=", pharmacie.id), ("user_id", "=", manager.id)]):
            Destinataire.create({"pharmacie_id": pharmacie.id, "user_id": manager.id})
    etape_faite("alertes")

# --- Ventes « conseil » envoyées comme par la caisse (lots 21 et 25) ------------------------------------------------
produits = env["product.product"].search([("chantrea_medicament", "=", True), ("chantrea_delivrance", "=", "conseil")])
taxes_produit = {p.id: p.taxes_id.filtered(lambda t: t.company_id == mere) for p in produits}
stock = defaultdict(list)


def charger_stock():
    stock.clear()
    for pharmacie in pharmacies:
        for produit, lot, quantite in env["stock.quant"]._read_group(
                [("location_id", "=", pharmacie.warehouse_id.lot_stock_id.id), ("lot_id", "!=", False),
                 ("quantity", ">", 5), ("product_id", "in", produits.ids)],
                ["product_id", "lot_id"], ["quantity:sum"]):
            stock[(pharmacie.id, produit.id)].append([lot.name, lot.expiration_date, quantite])
    for lots in stock.values():
        lots.sort(key=lambda l: l[1] or datetime.max)


def articles(pharmacie, moment, nombre):
    """[(produit, quantité, lot)] pris dans le stock de la pharmacie (FEFO, en mémoire)."""
    choisis = []
    for produit in random.sample(list(produits), min(len(produits), nombre * 15)):
        for lot in stock[(pharmacie.id, produit.id)]:
            if lot[2] >= 1 and (not lot[1] or lot[1] > moment):
                lot[2] -= 1
                choisis.append((produit, 1, lot[0]))
                break
        if len(choisis) == nombre:
            break
    return choisis


def ligne_vente(produit, qte, prix, lot):
    taxes = taxes_produit[produit.id]
    calcul = taxes.compute_all(prix, mere.currency_id, qte, product=produit)
    return [0, 0, {"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": qte, "price_unit": prix,
                   "price_subtotal": calcul["total_excluded"], "price_subtotal_incl": calcul["total_included"],
                   "tax_ids": [[6, 0, taxes.ids]], "pack_lot_ids": [[0, 0, {"lot_name": lot}]]}], taxes


def envoyer(caisse, session, moment, employe, choisis, **autres):
    lignes = [ligne_vente(p, q, p.lst_price, lot) for p, q, lot in choisis]
    groupes = defaultdict(float)
    for ligne, taxes in lignes:
        groupes[tuple(taxes.ids)] += ligne[2]["price_unit"] * ligne[2]["qty"]
    total = taxe = 0.0
    for cle, base in groupes.items():
        calcul = env["account.tax"].browse(cle).compute_all(base, mere.currency_id, 1.0)
        total += calcul["total_included"]
        taxe += calcul["total_included"] - calcul["total_excluded"]
    total, taxe = round(total, 2), round(taxe, 2)
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    commande = {"uuid": autres.pop("uuid", None) or str(uuid.uuid4()), "name": "/", "session_id": session.id,
                "user_id": session.user_id.id, "employee_id": employe.id, "pricelist_id": caisse.pricelist_id.id,
                "date_order": fields.Datetime.to_string(moment), "state": "paid", "amount_total": total,
                "amount_tax": taxe, "amount_paid": total, "amount_return": 0.0, "lines": [l for l, _t in lignes],
                "payment_ids": [[0, 0, {"payment_method_id": especes.id, "amount": total,
                                        "chantrea_especes_usd": total, "name": fields.Datetime.to_string(moment)}]],
                "chantrea_taux": caisse.chantrea_taux_caisse or 4000, "chantrea_mode_rendu": "mixte",
                "chantrea_rendu_usd": 0.0, "chantrea_rendu_khr": 0.0, **autres}
    try:
        with env.cr.savepoint():
            return env["pos.order"].with_company(caisse.company_id).sync_from_ui([commande])
    except UserError as erreur:
        print(f"Vente sautée ({moment:%d/%m/%Y}) : {erreur}")
        return None


faites = int(Parametre.get_param("chantrea.charge_lots21_27_semaines") or 0)
if faites < len(semaines):
    caisses = pharmacies.mapped(lambda p: p.config_ids.sorted("id")[:1])
    caisses._chantrea_assurer_especes()
    pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "closing"})
    env.cr.commit()
    charger_stock()
    periodes = env["chantrea.equipe.periode"].sudo().search([("note", "=", "LOAD")])
    for rang, debut_semaine in enumerate(semaines):
        if rang < faites:
            continue
        debut = chrono.perf_counter()
        nb_ventes = nb_sans = 0
        for pharmacie in pharmacies:
            caisse = pharmacie.config_ids.sorted("id")[:1]
            with freeze_time(utc(debut_semaine, 7)):
                caisse.with_company(pharmacie.company_id).open_ui()
                session = caisse.current_session_id
                session.set_opening_control(50.0, None)
            trous = periodes.filtered(lambda p, ph=pharmacie: p.pharmacie_id == ph)
            for jour in (debut_semaine + timedelta(days=n) for n in range(7)):
                if jour >= aujourd_hui:
                    break
                fin_jour = 12 if jour.weekday() == 6 else 20
                moments = [utc(jour, random.uniform(8, fin_jour - 0.2)) for _ in
                           range(max(0, round(random.gauss(VENTES_PAR_JOUR, 1.5))))]
                # Une vente au moins pendant chaque période sans pharmacien du jour.
                moments += [p.debut + timedelta(minutes=random.randint(20, 90)) for p in trous
                            if p.debut.date() == utc(jour, 12).date()]
                for moment in sorted(moments):
                    choisis = articles(pharmacie, moment, random.choice([1, 1, 2]))
                    if not choisis:
                        continue
                    autres = {}
                    sans = any(p.debut <= moment <= p.fin for p in trous)
                    if sans and random.random() < 0.5:  # accord du manager avec son code (D104)
                        autres["uuid"] = str(uuid.uuid4())
                        autres.update(chantrea_sans_pharmacien_manager=employe_manager.id,
                                      chantrea_sans_pharmacien_motif="Pharmacist at the hospital (LOAD)",
                                      chantrea_sans_pharmacien_jeton=jeton_sans_pharmacien(
                                          env, autres["uuid"], employe_manager.id))
                    with freeze_time(moment):
                        envoyer(caisse, session, moment, random.choice(equipes[pharmacie.id][1]), choisis, **autres)
                    nb_ventes += 1
                    nb_sans += sans
            fin = min(debut_semaine + timedelta(days=6), aujourd_hui - timedelta(days=1))
            with freeze_time(utc(fin, 21)):
                session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
                resultat = session.close_session_from_ui()
                if not resultat.get("successful"):
                    raise SystemExit(f"Clôture impossible ({caisse.name}, {fin}) : {resultat.get('message')}")
        Parametre.set_param("chantrea.charge_lots21_27_semaines", str(rang + 1))
        env.cr.commit()
        print(f"Semaine du {debut_semaine:%d/%m/%Y} : {nb_ventes} ventes « conseil », {nb_sans} sans pharmacien "
              f"({duree(debut)}).", flush=True)
    pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "real"})
    env.cr.commit()

# --- Ventes à vérifier (lot 25) : le manager vérifie chaque semaine celles de plus de cinq jours ---------------------
if "verifications" not in etapes:
    debut = chrono.perf_counter()
    Vente = env["pos.order"]
    anciennes = Vente.search([("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False),
                              ("date_order", "<", utc(aujourd_hui - timedelta(days=5), 0))], order="date_order")
    # Pas celles où il est impliqué (accord sans pharmacien) : un autre manager les vérifierait (audit du lot 31).
    anciennes = anciennes.filtered(lambda vente: not vente._chantrea_peut_verifier(manager))
    du_manager = anciennes.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    for n in range(0, len(du_manager), 500):
        paquet = du_manager[n:n + 500]
        paquet._chantrea_marquer_verifiees(random.choice(["justifiee", "justifiee", "corrigee", "signalee"]),
                                           "Weekly check (LOAD)")
        # Vérifiées au fil des semaines : quelques jours après la vente.
        env.cr.execute("""UPDATE pos_order SET chantrea_verifie_le = date_order + interval '1 day' * (2 + id %% 4)
                          WHERE id IN %s""", [tuple(paquet.ids)])
        env.cr.commit()
    etape_faite("verifications")
    restantes = Vente.search_count([("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False)])
    print(f"Ventes à vérifier : {len(anciennes)} vérifiées par le manager, {restantes} restent ({duree(debut)}).",
          flush=True)

# --- Équilibrage (lot 26) -------------------------------------------------------------------------------------------
Equilibrage = env["chantrea.equilibrage"]


def faire(transferts):
    """Sortie chez la source, puis réception chez la destination."""
    for picking in transferts.sorted(lambda p: p.picking_type_id.code != "outgoing"):
        picking = picking.with_context(allowed_company_ids=picking.company_id.ids)
        picking.action_assign()
        picking.move_ids.picked = True
        picking.with_context(skip_backorder=True).button_validate()


if "equilibrage" not in etapes:
    for pharmacie in pharmacies:
        pharmacie.approvisionnee_par_ids |= pharmacies - pharmacie
    env.cr.commit()
    debut = chrono.perf_counter()
    propositions = Equilibrage._chantrea_recalculer()
    print(f"Équilibrage : {len(propositions)} propositions, {len(propositions.ligne_ids)} lignes ({duree(debut)}).",
          flush=True)
    du_manager = propositions.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    validees = refusees = 0
    for proposition in du_manager:
        tirage = random.random()
        if tirage < 0.5:
            proposition.action_valider()
            faire(proposition.sudo().picking_ids)
            validees += 1
        elif tirage < 0.6:
            proposition.motif_refus = "Shelf space at the destination (LOAD)"
            proposition.action_refuser()
            refusees += 1
        env.cr.commit()
    debut = chrono.perf_counter()
    propositions = Equilibrage._chantrea_recalculer()
    etape_faite("equilibrage")
    print(f"Équilibrage : {validees} transferts validés et reçus, {refusees} refusés ; nouveau calcul : "
          f"{len(propositions)} propositions ({duree(debut)}).", flush=True)

# --- Prix (lot 27) --------------------------------------------------------------------------------------------------
Changement = env["chantrea.prix.changement"]


def dater_historique(depuis_id, moment):
    """Historique et décisions créés à l'instant, datés du moment voulu (create_date vient de PostgreSQL)."""
    env.cr.execute("UPDATE chantrea_prix_historique SET create_date = %s WHERE id > %s", [moment, depuis_id])
    env.cr.execute("UPDATE chantrea_prix_changement SET create_date = LEAST(create_date, %s), "
                   "decide_le = CASE WHEN decide_le IS NULL THEN NULL ELSE %s END WHERE decide_le >= now() - "
                   "interval '1 hour' OR create_date >= now() - interval '1 hour'", [moment, moment])


def dernier_historique():
    env.cr.execute("SELECT COALESCE(MAX(id), 0) FROM chantrea_prix_historique")
    return env.cr.fetchone()[0]


if "prix" not in etapes:
    mere.write({"chantrea_prix_coefficient": 1.6, "chantrea_prix_arrondi": 0.05, "chantrea_prix_seuil": 3.0})
    Classe = env["chantrea.pharmacie.classe"]
    for code, coefficient in (("J01", 1.5), ("A10", 1.4), ("R03", 1.5)):
        Classe.search([("code", "=", code)]).write({"chantrea_prix_coefficient": coefficient})
    debut = chrono.perf_counter()
    propositions = env["product.template"]._cron_prix()
    print(f"Prix : {len(propositions)} propositions au premier calcul ({duree(debut)}).", flush=True)
    avant = dernier_historique()
    du_manager = propositions.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    refus = du_manager.filtered(lambda c: c.ecart < 0)[:20]
    refus.write({"motif_refus": "Keep the price: competition (LOAD)"})
    refus.action_refuser()
    (du_manager - refus).action_appliquer()
    dater_historique(avant, utc(lundi, 9))
    env.cr.commit()
    # Deux achats par mois à d'autres prix : propositions à la confirmation, appliquées pour la plupart.
    fournisseur = env["purchase.order"].search([("state", "=", "purchase")], order="id desc", limit=1).partner_id
    vendus = env["product.product"].search([("chantrea_medicament", "=", True), ("purchase_ok", "=", True)])
    for rang, jour in enumerate(lundi + timedelta(days=n) for n in range(14, (aujourd_hui - lundi).days, 14)):
        pharmacie = pharmacies[rang % len(pharmacies)]
        echantillon = random.sample(list(vendus), min(60, len(vendus)))
        achat = env["purchase.order"].with_company(pharmacie.company_id).create({
            "partner_id": fournisseur.id, "company_id": pharmacie.company_id.id,
            "picking_type_id": pharmacie.warehouse_id.in_type_id.id, "order_line": [Command.create({
                "product_id": p.id, "product_qty": random.choice([10, 20, 50]),
                "price_unit": round(p.with_company(pharmacie.company_id).standard_price
                                    * random.uniform(0.85, 1.25) or 1.0, 4)}) for p in echantillon]})
        # Prix acceptés d'avance (alerte de marge, D78) : écrit comme le fait l'assistant.
        achat.sudo().write({"chantrea_prix_acceptes_par": admin.id, "chantrea_prix_acceptes_le": fields.Datetime.now()})
        avant = dernier_historique()
        with freeze_time(utc(jour, 9)):
            achat.button_confirm()
        nes = Changement.search([("purchase_order_id", "=", achat.id), ("state", "=", "proposee")])
        a_appliquer = nes.filtered(lambda c: random.random() < 0.7)
        if a_appliquer:
            a_appliquer.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids).action_appliquer()
        dater_historique(avant, utc(jour + timedelta(days=1), 9))
        env.cr.commit()
        print(f"Achat du {jour:%d/%m/%Y} ({pharmacie.code}) : {len(nes)} prix proposés, {len(a_appliquer)} "
              "appliqués.", flush=True)
    debut = chrono.perf_counter()
    propositions = env["product.template"]._cron_prix()
    etape_faite("prix")
    print(f"Prix : calcul de la nuit, {len(propositions)} propositions ouvertes ({duree(debut)}) ; "
          f"{env['chantrea.prix.historique'].search_count([])} lignes d'historique.", flush=True)

print(f"Lots 21 à 27 : {env['hr.attendance'].search_count([])} pointages, "
      f"{env['chantrea.equipe.creneau'].search_count([])} créneaux, "
      f"{env['chantrea.vente.ecart'].search_count([])} écarts, "
      f"{env['pos.order'].search_count([('chantrea_verifiee', '=', True)])} ventes vérifiées, "
      f"{Equilibrage.search_count([])} propositions d'équilibrage, "
      f"{Changement.search_count([])} prix changés, {env['chantrea.prix.historique'].search_count([])} historiques.")
