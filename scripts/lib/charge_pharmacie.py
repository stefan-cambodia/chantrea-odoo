# Base de CHARGE des pharmacies (lot 16, D81), poste local uniquement : mesurer les écrans avec le volume
# d'un client de 10 pharmacies. Exécuté par scripts/charge_pharmacie.sh dans « odoo shell », après les données
# de base de la démo (deux pharmacies, utilisateurs). Peut être relancé : il reprend après la dernière session
# clôturée.
#
# Ajoute des pharmacies (une caisse, un pharmacien responsable, un caissier chacune) et des médicaments
# (environ quatre par nom générique, popularité très inégale), un stock d'ouverture par lot, puis période par
# période : une session par caisse (par jour sur les 90 derniers jours, par semaine avant), les ventes de chaque
# jour envoyées comme par la caisse (sync_from_ui, en un envoi par jour), clôture ; tous les 14 jours, commande
# au grossiste et réception avec de nouveaux lots. Lots suivis en mémoire, horloge figée une fois par envoi.
# Réglages : CHARGE_PHARMACIES, CHARGE_MEDICAMENTS, CHARGE_JOURS, CHARGE_VENTES (ventes par jour et par
# pharmacie, en moyenne), CHARGE_ETAPE et CHARGE_CODES (posés par le script).
import math
import os
import random
import time as horloge
import uuid
from collections import defaultdict
from datetime import datetime, time, timedelta

import pytz
from freezegun import freeze_time

from odoo import fields

from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

NB_PHARMACIES = int(os.environ.get("CHARGE_PHARMACIES") or 10)
NB_MEDICAMENTS = int(os.environ.get("CHARGE_MEDICAMENTS") or 1500)
JOURS = int(os.environ.get("CHARGE_JOURS") or 730)
VENTES = int(os.environ.get("CHARGE_VENTES") or 50)
FUSEAU = pytz.timezone("Asia/Phnom_Penh")
random.seed(16)


def utc(jour, heure, minute=0):
    return FUSEAU.localize(datetime.combine(jour, time(heure, minute))).astimezone(pytz.utc).replace(tzinfo=None)


aujourd_hui = fields.Date.context_today(env.user)
debut = aujourd_hui - timedelta(days=JOURS)
admin = env.ref("base.user_admin")
Pharmacie = env["chantrea.pharmacie"]
if not Pharmacie.search_count([("code", "=", "PNH")]):
    raise SystemExit("Données de base absentes : lancer d'abord scripts/lib/donnees_demo_pharmacie.py.")
mere = env.company.root_id

# --- Pharmacies --------------------------------------------------------------------------------------
VILLES = [("Battambang", "chantrea_kh.state_kh_02"), ("Kampot", "chantrea_kh.state_kh_07"),
          ("Sihanoukville", "chantrea_kh.state_kh_18"), ("Kampong Cham", "chantrea_kh.state_kh_03"),
          ("Takeo", "chantrea_kh.state_kh_21"), ("Kep", "chantrea_kh.state_kh_23"),
          ("Poipet", "chantrea_kh.state_kh_01"), ("Phnom Penh", "chantrea_kh.state_kh_12")]
for n in range(3, NB_PHARMACIES + 1):
    code = f"C{n:02d}"
    if Pharmacie.search_count([("code", "=", code)]):
        continue
    ville, province = VILLES[(n - 3) % len(VILLES)]
    pharmacie = Pharmacie.create({"name": f"{ville} Pharmacy {n:02d} (LOAD)", "code": code, "city": ville,
                                  "state_id": (env.ref(province, raise_if_not_found=False) or env["res.country.state"]).id,
                                  "country_id": env.ref("base.kh").id, "phone": f"+855 00 000 1{n:02d}"})
    env.user.company_ids |= pharmacie.company_id
    pharmacie.action_nouvelle_caisse()
    pharmacien = env["hr.employee"].create({
        "name": f"Pharmacist {code} (LOAD)", "company_id": pharmacie.company_id.id, "chantrea_pharmacien": True,
        "chantrea_numero_ordre": f"LOAD-PH-{n:03d}", "pin": f"{n:02d}11", "chantrea_code_validation": f"{n:02d}1111"})
    env["hr.employee"].create({"name": f"Cashier {code} (LOAD)", "company_id": pharmacie.company_id.id,
                               "pin": f"{n:02d}22"})
    pharmacie.pharmacien_responsable_id = pharmacien
    env.cr.commit()
pharmacies = Pharmacie.search([], order="id")
branches = pharmacies.company_id
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
# Une seule fois (préparation) : les processus parallèles qui réécriraient ces utilisateurs se bloqueraient.
for utilisateur in (admin | manager).filtered(lambda u: branches - u.company_ids):
    utilisateur.company_ids |= branches
    env.cr.commit()
env = env(user=admin, context=dict(env.context, allowed_company_ids=(mere | branches).ids))
pharmacies = pharmacies.with_env(env)

# --- Médicaments -------------------------------------------------------------------------------------
Modele = env["product.template"]
existants = Modele.search_count([("chantrea_medicament", "=", True)])
unite = env.ref("uom.product_uom_unit")
blister10 = env["uom.uom"].search([("name", "=", "Blister of 10")], limit=1)
boite100 = env["uom.uom"].search([("name", "=", "Box of 100")], limit=1)
formes = env["chantrea.pharmacie.forme"].search([])
voies = env["chantrea.pharmacie.voie"].search([])
classes = env["chantrea.pharmacie.classe"].search([])
grossistes = env["res.partner"].search([("name", "like", "Wholesaler % (LOAD)")])
if not grossistes:
    grossistes = env["res.partner"].create([{"name": f"Wholesaler {c} (LOAD)", "is_company": True, "supplier_rank": 1,
                                             "city": "Phnom Penh"} for c in "ABC"])
if existants < NB_MEDICAMENTS:
    a_creer, valeurs = NB_MEDICAMENTS - existants, []
    for i in range(a_creer):
        n = existants + i + 1
        dci = f"Generic {i // 4 + 1:03d}"  # quatre marques par nom générique (équivalents)
        forme = formes[(i // 4) % len(formes)]
        en_comprimes = "tablet" in (forme.name or "").lower() or "capsule" in (forme.name or "").lower()
        prix = max(0.02, round(math.exp(random.gauss(-1.6 if en_comprimes else 0.6, 1.0)), 2))
        delivrance = random.choices(["libre", "conseil", "ordonnance", "stupefiant"], weights=[35, 30, 34, 1])[0]
        cout = round(prix * random.uniform(0.5, 0.75), 4)
        valeurs.append({
            "name": f"{dci} brand {i % 4 + 1} (LOAD)", "chantrea_medicament": True, "chantrea_dci": dci,
            "chantrea_dosage": f"{random.choice([5, 10, 20, 50, 100, 250, 500])} mg",
            "chantrea_forme_id": forme.id, "chantrea_voie_id": random.choice(voies).id,
            "chantrea_classe_id": random.choice(classes).id, "chantrea_delivrance": delivrance,
            "list_price": prix, "standard_price": cout, "uom_id": unite.id,
            "uom_ids": [(6, 0, (blister10 | boite100).ids)] if en_comprimes else [],
            "available_in_pos": True, "default_code": f"LD{n:05d}", "barcode": f"29{n:010d}",
            "chantrea_visa_numero": f"LOAD-VISA-{n:05d}",
            "chantrea_visa_expiration": aujourd_hui + timedelta(days=random.randint(200, 1500)),
            "seller_ids": [(0, 0, {"partner_id": g.id, "price": round(cout * random.uniform(0.92, 1.08), 4),
                                   "delay": random.choice([2, 3, 5]), "company_id": False})
                           for g in random.sample(list(grossistes), random.choice([1, 2, 2, 3]))],
        })
    for lot in range(0, len(valeurs), 200):
        Modele.create(valeurs[lot:lot + 200])
        env.cr.commit()
    print(f"{a_creer} médicaments créés.")
modeles = Modele.search([("chantrea_medicament", "=", True)], order="id")
produits = modeles.product_variant_id
# Popularité très inégale (loi de Zipf) : quelques médicaments font l'essentiel des ventes.
ordre = list(produits)
random.Random(7).shuffle(ordre)
poids = {p.id: 1 / (rang + 1) ** 0.9 for rang, p in enumerate(ordre)}
somme_poids = sum(poids.values())
par_piece = {p.id: bool(p.product_tmpl_id.uom_ids) for p in produits}
qte_moyenne = {pid: (6.0 if piece else 1.3) for pid, piece in par_piece.items()}
LIGNES_PAR_VENTE = 1.7


def attendu_par_jour(produit_id):
    """Unités vendues par jour en moyenne dans une pharmacie."""
    return VENTES * LIGNES_PAR_VENTE * poids[produit_id] / somme_poids * qte_moyenne[produit_id]


# Coût dans chaque branche (propre à la société dans Odoo) : marge juste.
cout_fait = env["ir.config_parameter"].get_param("chantrea.charge_couts")
if cout_fait != str(len(produits) * len(pharmacies)):
    for societe in branches:
        for produit in produits.with_company(societe):
            if not produit.standard_price:
                produit.standard_price = produit.product_tmpl_id.with_company(mere).standard_price
        env.cr.commit()
    env["ir.config_parameter"].set_param("chantrea.charge_couts", str(len(produits) * len(pharmacies)))

# --- Stock d'ouverture (45 jours de ventes), au début de la période -------------------------------------
Quant = env["stock.quant"]
for pharmacie in pharmacies:
    emplacement = pharmacie.warehouse_id.lot_stock_id
    deja = set(Quant.search([("location_id", "=", emplacement.id), ("lot_id", "!=", False)]).product_id.ids)
    manquants = produits.filtered(lambda p: p.id not in deja)
    if not manquants:
        continue
    with freeze_time(utc(debut, 6)):
        lots = env["stock.lot"].create([{
            "name": f"{pharmacie.code}-{p.default_code}-OPEN", "product_id": p.id,
            "expiration_date": utc(debut, 12) + timedelta(days=random.randint(400, 900))} for p in manquants])
        quants = Quant.with_company(pharmacie.company_id).with_context(inventory_mode=True).create([{
            "product_id": lot.product_id.id, "location_id": emplacement.id, "lot_id": lot.id,
            "inventory_quantity": max(10 if par_piece[lot.product_id.id] else 3,
                                      math.ceil(attendu_par_jour(lot.product_id.id) * 45))} for lot in lots])
        quants.with_context(inventory_name="Opening stock").action_apply_inventory()
    env.cr.commit()
    print(f"{pharmacie.code} : stock d'ouverture de {len(manquants)} médicaments.")

# --- Stock suivi en mémoire : lots vendables par pharmacie et médicament (FEFO) -------------------------
stock = defaultdict(list)  # (pharmacie, produit) -> [[nom du lot, péremption, quantité]]


def charger_stock():
    stock.clear()
    for pharmacie in pharmacies:
        for produit, lot, quantite in Quant._read_group(
                [("location_id", "=", pharmacie.warehouse_id.lot_stock_id.id), ("lot_id", "!=", False),
                 ("quantity", ">", 0)], ["product_id", "lot_id"], ["quantity:sum"]):
            stock[(pharmacie.id, produit.id)].append([lot.name, lot.expiration_date, quantite])
    for lots in stock.values():
        lots.sort(key=lambda l: l[1] or datetime.max)


def prendre(pharmacie, produit_id, qte, moment):
    for lot in stock[(pharmacie.id, produit_id)]:
        if lot[2] >= qte and (not lot[1] or lot[1] > moment):
            lot[2] -= qte
            return lot[0]
    return None


def reapprovisionner(pharmacie, jour):
    """Commande au grossiste de ce qui couvre moins de 15 jours, pour 30 jours ; réception avec de nouveaux lots."""
    lignes = []
    for produit in produits:
        par_jour = attendu_par_jour(produit.id)
        reste = sum(l[2] for l in stock[(pharmacie.id, produit.id)])
        if reste < par_jour * 15:
            lignes.append((produit, max(10 if par_piece[produit.id] else 2, math.ceil(par_jour * 30 - reste))))
    par_grossiste = defaultdict(list)
    for produit, qte in lignes:
        par_grossiste[produit.seller_ids[:1].partner_id or grossistes[0]].append((produit, qte))
    for grossiste, lignes_g in par_grossiste.items():
        achat = env["purchase.order"].with_company(pharmacie.company_id).create({
            "partner_id": grossiste.id, "company_id": pharmacie.company_id.id,
            "picking_type_id": pharmacie.warehouse_id.in_type_id.id,
            "order_line": [(0, 0, {"product_id": p.id, "product_qty": q}) for p, q in lignes_g]})
        achat.button_confirm()
        for reception in achat.picking_ids:
            valeurs = []
            for mouvement in reception.move_ids:
                mouvement.move_line_ids.unlink()
                peremption = utc(jour, 12) + timedelta(days=random.randint(300, 900))
                nom = f"{pharmacie.code}-{mouvement.product_id.default_code}-{jour:%y%m%d}"
                valeurs.append({"move_id": mouvement.id, "picking_id": reception.id,
                                "product_id": mouvement.product_id.id, "product_uom_id": mouvement.product_uom.id,
                                "location_id": mouvement.location_id.id,
                                "location_dest_id": mouvement.location_dest_id.id, "quantity": mouvement.product_uom_qty,
                                "lot_name": nom, "expiration_date": peremption})
                stock[(pharmacie.id, mouvement.product_id.id)].append([nom, peremption, mouvement.product_uom_qty])
                stock[(pharmacie.id, mouvement.product_id.id)].sort(key=lambda l: l[1] or datetime.max)
            env["stock.move.line"].create(valeurs)
            reception.move_ids.picked = True
            reception.with_context(skip_backorder=True).button_validate()


# --- Patients et ventes ---------------------------------------------------------------------------------
patients = env["res.partner"].search([("name", "like", "Patient % (LOAD)")])
if not patients:
    patients = env["res.partner"].create([{"name": f"Patient {i:04d} (LOAD)", "lang": "km_KH",
                                           "country_id": env.ref("base.kh").id} for i in range(400)])
# Patients propres à chaque pharmacie : une vente fait monter le rang de client du patient (écriture sur sa fiche),
# des patients partagés bloqueraient les processus parallèles les uns contre les autres.
patients_de = {p.id: patients[rang::len(pharmacies)] or patients for rang, p in enumerate(pharmacies)}
ids_produits = produits.ids
liste_poids = [poids[pid] for pid in ids_produits]
produit_par_id = {p.id: p for p in produits}
classe_delivrance = {p.id: p.chantrea_delivrance for p in produits}
taxes_produit = {p.id: p.taxes_id for p in produits}


def vente(pharmacie, caisse, session, moment, employe, devise):
    lignes, delivrances, correspondances, ordonnance = [], [], {}, None
    for pid in set(random.choices(ids_produits, weights=liste_poids, k=random.choice([1, 1, 1, 2, 2, 3]))):
        qte = random.choice([1, 2, 4, 6, 10, 10, 20]) if par_piece[pid] else random.choice([1, 1, 1, 2])
        lot = prendre(pharmacie, pid, qte, moment)
        if not lot:
            continue
        produit = produit_par_id[pid]
        taxes = taxes_produit[pid]
        calcul = taxes.compute_all(produit.lst_price, devise, qte, product=produit)
        uuid_ligne = str(uuid.uuid4())
        lignes.append([0, 0, {"uuid": uuid_ligne, "product_id": pid, "qty": qte, "price_unit": produit.lst_price,
                              "price_subtotal": calcul["total_excluded"], "price_subtotal_incl": calcul["total_included"],
                              "tax_ids": [[6, 0, taxes.ids]], "pack_lot_ids": [[0, 0, {"lot_name": lot}]]}])
        if classe_delivrance[pid] in ("ordonnance", "stupefiant") and (
                classe_delivrance[pid] == "stupefiant" or random.random() < 0.35):
            if not ordonnance:
                ordonnance = {"uuid": str(uuid.uuid4()), "type": "ordonnance", "patient_nom": "Patient (LOAD)",
                              "patient_age": random.randint(4, 80), "prescripteur_nom": "Dr Load (LOAD)",
                              "date_ordonnance": fields.Date.to_string(moment.date()),
                              "employe_validateur_id": pharmacie.pharmacien_responsable_id.id,
                              "date_validation": fields.Datetime.to_string(moment)}
                ordonnance["jeton_validation"] = jeton_validation(env, ordonnance["uuid"], ordonnance["employe_validateur_id"])
                delivrances.append(ordonnance)
            correspondances[uuid_ligne] = {"chantrea_delivrance_id": ordonnance["uuid"]}
    if not lignes:
        return None
    groupes = defaultdict(float)
    for ligne in lignes:
        groupes[tuple(ligne[2]["tax_ids"][0][2])] += ligne[2]["price_unit"] * ligne[2]["qty"]
    total = taxe = 0.0
    for cle, base in groupes.items():
        calcul = env["account.tax"].browse(cle).compute_all(base, devise, 1.0)
        total += calcul["total_included"]
        taxe += calcul["total_included"] - calcul["total_excluded"]
    total, taxe = devise.round(total), devise.round(taxe)
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    khqr = caisse.payment_method_ids.filtered(lambda m: m.payment_method_type == "qr_code")[:1]
    paiement = {"name": fields.Datetime.to_string(moment), "amount": total}
    if khqr and random.random() < 0.3:
        paiement["payment_method_id"] = khqr.id
    else:
        paiement.update(payment_method_id=especes.id, chantrea_especes_usd=total)
    client = random.choice(patients_de[pharmacie.id]) if random.random() < 0.2 else env["res.partner"]
    return {"uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": session.user_id.id,
            "employee_id": employe.id, "pricelist_id": caisse.pricelist_id.id, "partner_id": client.id or False,
            "date_order": fields.Datetime.to_string(moment), "state": "paid", "amount_total": total,
            "amount_tax": taxe, "amount_paid": total, "amount_return": 0.0, "lines": lignes,
            "payment_ids": [[0, 0, paiement]], "chantrea_taux": caisse.chantrea_taux_caisse or 4000,
            "chantrea_mode_rendu": "mixte", "chantrea_rendu_usd": 0.0, "chantrea_rendu_khr": 0.0,
            "chantrea_delivrance_ids": [[0, 0, d] for d in delivrances],
            "relations_uuid_mapping": {"pos.order.line": correspondances} if correspondances else {}}


# --- Ventes, période par période --------------------------------------------------------------------------
# Une session par caisse et par jour sur les 90 derniers jours ; avant, une session par semaine (la clôture
# coûte par produit vendu, pas par vente : l'historique va ainsi plusieurs fois plus vite, avec autant de ventes).
# Étapes (scripts/charge_pharmacie.sh) : « preparation » (pharmacies, médicaments, stock) en un seul processus,
# puis plusieurs processus en parallèle, chacun pour ses pharmacies (CHARGE_CODES), puis « fin ».
from psycopg2.extensions import TransactionRollbackError

ETAPE = os.environ.get("CHARGE_ETAPE") or "tout"
toutes = pharmacies
caisses = toutes.config_ids
if ETAPE in ("preparation", "tout"):
    caisses._chantrea_assurer_especes()
    branches.write({"point_of_sale_update_stock_quantities": "closing"})
    env.cr.commit()
    if ETAPE == "preparation":
        print("Préparation terminée.")
        raise SystemExit(0)
if ETAPE == "fin":
    branches.write({"point_of_sale_update_stock_quantities": "real"})
    env.cr.commit()
    Pharmacie._cron_peremptions()
    env.cr.commit()
    print(f"Base de charge : {len(toutes)} pharmacies, {len(produits)} médicaments, "
          f"{env['pos.order'].search_count([])} ventes, {env['purchase.order'].search_count([])} achats.")
    raise SystemExit(0)
codes = [code for code in (os.environ.get("CHARGE_CODES") or "").split(",") if code]
if codes:
    pharmacies = toutes.filtered(lambda p: p.code in codes)
QUOTIDIEN_DEPUIS = aujourd_hui - timedelta(days=90)
employes = {p.id: env["hr.employee"].search([("company_id", "=", p.company_id.id)]) for p in pharmacies}
HEURES, AFFLUENCE = list(range(7, 21)), [9, 12, 8, 6, 7, 9, 6, 4, 4, 6, 10, 13, 11, 6]


def fin_de_periode(jour):
    """Dernier jour de la session qui s'ouvre ce jour : le jour même, ou le dimanche (historique ancien)."""
    if jour >= QUOTIDIEN_DEPUIS:
        return jour
    return min(jour + timedelta(days=6 - jour.weekday()), QUOTIDIEN_DEPUIS - timedelta(days=1),
               aujourd_hui - timedelta(days=1))


def generer_periode(premier, dernier, pharmacies):
    """Sessions ouvertes le premier jour, ventes de chaque jour, clôture le dernier soir. Rend le nombre de ventes."""
    nombre_ventes = 0
    jours = [premier + timedelta(days=n) for n in range((dernier - premier).days + 1)]
    for pharmacie in pharmacies:
        rang = toutes.ids.index(pharmacie.id)
        devise = pharmacie.company_id.currency_id
        sessions = {}
        for caisse in pharmacie.config_ids:
            with freeze_time(utc(premier, 7, 0)):
                caisse.with_company(pharmacie.company_id).open_ui()
                sessions[caisse] = caisse.current_session_id
                sessions[caisse].set_opening_control(50.0, None)
        for jour in jours:
            if (jour - debut).days % 14 == rang % 14:
                with freeze_time(utc(jour, 7, 30)):
                    reapprovisionner(pharmacie, jour)
            affluence = (1.3 if jour.weekday() >= 5 else 1.0) * (0.8 + 0.4 * (jour - debut).days / max(JOURS, 1))
            for caisse, session in sessions.items():
                nombre = max(3, round(random.gauss(VENTES * affluence / len(sessions), 4)))
                moments = sorted(utc(jour, random.choices(HEURES, weights=AFFLUENCE)[0], random.randint(0, 59))
                                 for _ in range(nombre))
                commandes = [c for c in (vente(pharmacie, caisse, session, m, random.choice(employes[pharmacie.id]),
                                               devise) for m in moments) if c]
                with freeze_time(utc(jour, 14, 0)):
                    env["pos.order"].with_company(pharmacie.company_id).sync_from_ui(commandes)
                nombre_ventes += len(commandes)
        for caisse, session in sessions.items():
            with freeze_time(utc(dernier, 21, 0)):
                session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
                resultat = session.close_session_from_ui()
                if not resultat.get("successful"):
                    raise SystemExit(f"Clôture impossible ({caisse.name}, {dernier}) : {resultat.get('message')}")
    return nombre_ventes


if os.environ.get("CHARGE_PROFIL"):
    # Profil d'une journée de la première pharmacie (rien n'est gardé) : où passe le temps de la génération.
    import cProfile
    import pstats
    charger_stock()
    profil = cProfile.Profile()
    depart = horloge.time()
    profil.enable()
    nb = generer_periode(aujourd_hui - timedelta(days=1), aujourd_hui - timedelta(days=1), pharmacies[:1])
    profil.disable()
    print(f"{nb} ventes en {horloge.time() - depart:.1f} s")
    pstats.Stats(profil).sort_stats(os.environ.get("CHARGE_PROFIL_TRI") or "cumulative").print_stats(45)
    if os.environ.get("CHARGE_PROFIL_APPELES"):
        pstats.Stats(profil).sort_stats("cumulative").print_callees(os.environ["CHARGE_PROFIL_APPELES"])
    env.cr.rollback()
    raise SystemExit(0)

# Reprise au lendemain de la dernière session clôturée de ces pharmacies.
derniere = env["pos.session"].search([("config_id", "in", pharmacies.config_ids.ids), ("state", "=", "closed")],
                                     order="stop_at desc", limit=1)
jour = max(debut, derniere.stop_at.date() + timedelta(days=1)) if derniere else debut
charger_stock()
nb_ventes, depart = 0, horloge.time()
etiquette = ",".join(pharmacies.mapped("code"))
while jour < aujourd_hui:
    dernier = fin_de_periode(jour)
    for essai in range(6):
        try:
            nb = generer_periode(jour, dernier, pharmacies)
            env.cr.commit()
            break
        except TransactionRollbackError as erreur:
            # Écriture concurrente d'un autre processus (tarif fournisseur commun…) : la période est refaite.
            env.cr.rollback()
            env.invalidate_all()
            charger_stock()
            print(f"[{etiquette}] {jour:%d/%m/%Y} refait ({type(erreur).__name__})", flush=True)
            horloge.sleep(random.uniform(1, 5))
    else:
        raise SystemExit(f"[{etiquette}] {jour:%d/%m/%Y} : conflits répétés, arrêt.")
    nb_ventes += nb
    if dernier.weekday() == 6 or dernier >= QUOTIDIEN_DEPUIS:
        duree = horloge.time() - depart
        if dernier.weekday() == 6:
            print(f"[{etiquette}] … {dernier:%d/%m/%Y} : {nb_ventes} ventes en {duree / 60:.0f} min "
                  f"({nb_ventes / max(duree, 1):.1f}/s)", flush=True)
    jour = dernier + timedelta(days=1)
if ETAPE == "tout":
    branches.write({"point_of_sale_update_stock_quantities": "real"})
    env.cr.commit()
    Pharmacie._cron_peremptions()
    env.cr.commit()
print(f"[{etiquette}] terminé : {nb_ventes} ventes générées.")
