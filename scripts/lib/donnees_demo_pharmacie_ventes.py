# Historique de DÉMONSTRATION des pharmacies (poste local) : plusieurs semaines de ventes de caisse,
# pour les analyses (ventes par pharmacie, caisse, session, vendeur, marge ; ordonnances, dérogations ;
# registre des stupéfiants ; stock). Exécuté par scripts/donnees_demo_pharmacie.sh dans « odoo shell »,
# après les données de base (donnees_demo_pharmacie.py). Refusé s'il a déjà été chargé.
#
# Chaque jour, pour chaque caisse : session ouverte le matin, ventes à leur heure (horloge figée par
# freezegun, déjà présent dans l'image Odoo, pour dater stock et comptabilité), session clôturée le
# soir. Le lundi, réapprovisionnement chez le fournisseur des médicaments qui baissent (nouveaux lots).
# Ventes : à la pièce ou par boîte, avec ou sans client, ordonnance pour une partie des médicaments
# « sur ordonnance » et toujours pour le diazépam, quelques dérogations ; espèces en dollars (monnaie en
# riels), dollars + riels, riels, KHQR en dollars ou en riels. Noms marqués « DEMO ».
import math
import os
import random
from collections import defaultdict
import uuid
from datetime import datetime, time, timedelta

import pytz
from freezegun import freeze_time

from odoo import fields

from odoo.addons.chantrea_caisse.models.pos_config import arrondir_riels
from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

random.seed(2026)
JOURS = int(os.environ.get("DEMO_JOURS") or 42)
FUSEAU = pytz.timezone("Asia/Phnom_Penh")


def utc(jour, heure, minute=0):
    return FUSEAU.localize(datetime.combine(jour, time(heure, minute))).astimezone(pytz.utc).replace(tzinfo=None)


aujourd_hui = fields.Date.context_today(env.user)
debut = aujourd_hui - timedelta(days=JOURS)
Pharmacie = env["chantrea.pharmacie"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
if not (pp and sr):
    raise SystemExit("Données de base absentes : lancer d'abord la démo pharmacie (donnees_demo_pharmacie.py).")
if env["pos.order"].search_count([("config_id.chantrea_pharmacie_id", "!=", False),
                                  ("date_order", "<", utc(aujourd_hui - timedelta(days=2), 0))]):
    raise SystemExit("Historique des ventes déjà chargé.")
# L'administrateur (manager des pharmacies, administrateur de la caisse) ouvre et clôture les caisses.
admin = env.ref("base.user_admin")
admin.company_ids |= pp.company_id | sr.company_id
env = env(user=admin, context=dict(env.context, allowed_company_ids=(admin.company_id | pp.company_id | sr.company_id).ids))
Pharmacie = env["chantrea.pharmacie"]
pp, sr = pp.with_env(env), sr.with_env(env)
(pp | sr).config_ids._chantrea_assurer_especes()  # caisses créées avant ce correctif

# --- Clients, prescripteurs, fournisseur ------------------------------------------------------------
CLIENTS = {
    pp: [("Sok Dara", "km_KH"), ("Chan Sopheap", "km_KH"), ("Lim Bunthoeun", "km_KH"), ("Keo Malis", "km_KH"),
         ("Heng Vuthy", "km_KH"), ("John Miller", "en_US"), ("Marie Dubois", "fr_FR"), ("Wang Lei", "zh_CN")],
    sr: [("Phan Sreyleak", "km_KH"), ("Meas Kosal", "km_KH"), ("Tep Rithy", "km_KH"), ("Emma Wilson", "en_US"),
         ("Olga Ivanova", "ru_RU"), ("Nhem Chanthy", "km_KH")],
}
clients = {pharmacie: env["res.partner"].create([{"name": f"{nom} (DEMO)", "lang": langue, "city": pharmacie.city,
                                                  "country_id": env.ref("base.kh").id}
                                                 for nom, langue in liste])
           for pharmacie, liste in CLIENTS.items()}
PRESCRIPTEURS = {
    pp: [("Dr Sok Pisey", "Phnom Penh Referral Hospital (DEMO)"), ("Dr Chea Vannak", "Sen Sok Clinic (DEMO)"),
         ("Dr Kim Sreymom", "Toul Kork Medical Centre (DEMO)")],
    sr: [("Dr Ly Sovann", "Siem Reap Provincial Hospital (DEMO)"), ("Dr Ouk Rotha", "Angkor Clinic (DEMO)")],
}
MOTIFS = ["Renewal of a long-term treatment, regular patient",
          "Prescription forgotten at home, confirmed by phone with the doctor",
          "Same treatment as last month, prescription expired"]
POSOLOGIES = ["1 tablet 3 times a day for 5 days", "1 tablet twice a day after meals", "1 tablet at night",
              "2 tablets every 6 hours if pain, max 8 a day", "1 sachet in 200 ml of water after each loose stool",
              "10 ml 3 times a day"]
fournisseur = env["res.partner"].create({"name": "MediSupply Cambodia (DEMO)", "is_company": True,
                                         "supplier_rank": 1, "city": "Phnom Penh"})

# --- Médicaments : popularité, quantités vendues -------------------------------------------------------
POPULARITE = {"Paracetamol": 10, "Oral rehydration salts": 6, "Ibuprofen": 6, "Ascorbic acid": 5, "Loratadine": 4,
              "Omeprazole": 4, "Dextromethorphan": 4, "Zinc sulfate": 3, "Hydrocortisone": 2, "Amoxicillin": 5,
              "Azithromycin": 3, "Ciprofloxacin": 2, "Metronidazole": 3, "Chloramphenicol": 2, "Metformin": 4,
              "Insulin glargine": 1, "Losartan": 3, "Salbutamol": 2, "Artesunate + mefloquine": 2, "Diazepam": 1}
modeles = env["product.template"].search([("chantrea_medicament", "=", True), ("name", "ilike", "(DEMO)")])
produits = [m.product_variant_id for m in modeles]
poids = [POPULARITE.get(m.chantrea_dci, 2) for m in modeles]  # recalculé chaque jour (saisons)

# Saisons du Cambodge : pluies (juin à octobre : diarrhées, dengue, paludisme), saison fraîche (novembre à
# février : toux, infections respiratoires), saison chaude (mars à mai : déshydratation, peau, yeux).
PLUIES, FRAICHE, CHAUDE = (6, 7, 8, 9, 10), (11, 12, 1, 2), (3, 4, 5)
SAISONS = {
    "Oral rehydration salts": {PLUIES: 2.0, CHAUDE: 1.5}, "Zinc sulfate": {PLUIES: 2.0},
    "Metronidazole": {PLUIES: 1.6}, "Ciprofloxacin": {PLUIES: 1.4},
    "Paracetamol": {PLUIES: 1.4, FRAICHE: 1.2}, "Artesunate + mefloquine": {PLUIES: 2.5, FRAICHE: 0.6, CHAUDE: 0.5},
    "Dextromethorphan": {FRAICHE: 2.2, PLUIES: 0.8, CHAUDE: 0.6}, "Salbutamol": {FRAICHE: 1.6},
    "Amoxicillin": {FRAICHE: 1.4, PLUIES: 1.2}, "Azithromycin": {FRAICHE: 1.3}, "Ascorbic acid": {FRAICHE: 1.3},
    "Loratadine": {FRAICHE: 1.3, CHAUDE: 1.4}, "Hydrocortisone": {CHAUDE: 1.4, PLUIES: 1.2},
    "Chloramphenicol": {CHAUDE: 1.5},
}


def facteur_saison(dci, mois):
    return next((f for saison, f in SAISONS.get(dci, {}).items() if mois in saison), 1.0)


# Fêtes (pharmacies presque vides) : Nouvel An khmer (14-16 avril), Pchum Ben (dates lunaires, approchées).
FETES = {(4, 14), (4, 15), (4, 16)}
PCHUM_BEN = {2025: [(9, 21), (9, 22), (9, 23)], 2026: [(10, 10), (10, 11), (10, 12)], 2027: [(9, 29), (9, 30), (10, 1)]}


def affluence_du_jour(pharmacie, jour):
    facteur = 1.3 if jour.weekday() >= 5 else 1.0  # plus de monde le week-end
    if (jour.month, jour.day) in FETES:
        facteur *= 0.35
    if (jour.month, jour.day) in PCHUM_BEN.get(jour.year, []):
        facteur *= 0.5
    if pharmacie.code == "REP":  # Siem Reap : haute saison touristique de novembre à mars
        facteur *= 1.3 if jour.month in (11, 12, 1, 2, 3) else 0.85 if jour.month in (5, 6, 7, 8, 9) else 1.0
    return facteur * (1 + 0.2 * (jour - debut).days / max(JOURS, 1))  # +20 % sur la période (croissance)


# Quantités vendues par pharmacie et produit, jour par jour (achats d'après les ventes récentes), et lots
# déjà pris dans la journée (le stock n'est mis à jour qu'à la clôture de la session, voir plus bas).
ventes_jour = defaultdict(lambda: defaultdict(float))
pris = defaultdict(float)
# Coût des médicaments : propre à chaque société dans Odoo ; repris dans les branches (marge juste).
for pharmacie in (pp, sr):
    for produit in produits:
        if not produit.with_company(pharmacie.company_id).standard_price:
            produit.with_company(pharmacie.company_id).standard_price = produit.standard_price


def quantite(produit):
    modele = produit.product_tmpl_id
    if not modele.uom_ids:  # flacon, tube, stylo, inhalateur
        return random.choice([1, 1, 1, 2])
    boites = [round(u.factor / modele.uom_id.factor) for u in modele.uom_ids]
    return random.choice([1, 2, 2, 4, 6, 6, 8, 10, 10, 12, 20] + boites)


def lot_fefo(pharmacie, produit, qte, moment):
    """Lot non périmé à ce moment, qui périme le premier, avec assez de stock (comme la caisse), déduction
    faite de ce que la journée a déjà pris."""
    quants = env["stock.quant"].search([
        ("product_id", "=", produit.id), ("location_id", "=", pharmacie.warehouse_id.lot_stock_id.id),
        ("quantity", ">", 0), ("lot_id", "!=", False)])
    quants = quants.filtered(lambda q: (not q.lot_id.expiration_date or q.lot_id.expiration_date > moment)
                             and q.quantity - pris[(pharmacie.id, q.lot_id.id)] >= qte)
    lot = quants.sorted(lambda q: q.lot_id.expiration_date or datetime.max)[:1].lot_id
    if lot:
        pris[(pharmacie.id, lot.id)] += qte
        ventes_jour[(pharmacie.id, produit.id)][moment.date()] += qte
    return lot


# --- Une vente telle que la caisse l'envoie (sync_from_ui) -------------------------------------------
def vente(pharmacie, caisse, session, moment, employe):
    societe = pharmacie.company_id
    devise = societe.currency_id
    client = random.choice(clients[pharmacie]) if random.random() < 0.3 else env["res.partner"]
    lignes, delivrances, correspondances = [], [], {}
    ordonnance = None
    for produit in random.choices(produits, weights=poids, k=random.choice([1, 1, 1, 2, 2, 3])):
        if any(l[2]["product_id"] == produit.id for l in lignes):
            continue
        qte = quantite(produit)
        lot = lot_fefo(pharmacie, produit, qte, moment)
        if not lot:
            continue
        taxes = produit.taxes_id
        prix = taxes.compute_all(produit.list_price, devise, qte, product=produit)
        uuid_ligne = str(uuid.uuid4())
        valeurs = {"uuid": uuid_ligne, "product_id": produit.id, "qty": qte, "price_unit": produit.list_price,
                   "price_subtotal": prix["total_excluded"], "price_subtotal_incl": prix["total_included"],
                   "tax_ids": [[6, 0, taxes.ids]], "pack_lot_ids": [[0, 0, {"lot_name": lot.name}]]}
        if random.random() < 0.25:
            valeurs["customer_note"] = random.choice(POSOLOGIES)
        classe = produit.chantrea_delivrance
        # Délivrance : diazépam toujours sur ordonnance ; sinon ordonnance présentée une fois sur trois.
        tirage = random.random()
        if classe == "stupefiant" or (classe == "ordonnance" and tirage < 0.35):
            if not ordonnance:
                prescripteur, etablissement = random.choice(PRESCRIPTEURS[pharmacie])
                ordonnance = {
                    "uuid": str(uuid.uuid4()), "type": "ordonnance",
                    "patient_nom": client.name or random.choice(CLIENTS[pharmacie])[0],
                    "patient_age": random.randint(4, 80), "prescripteur_nom": prescripteur,
                    "prescripteur_etablissement": etablissement,
                    "date_ordonnance": fields.Date.to_string(moment.date() - timedelta(days=random.randint(0, 3))),
                    "numero_ordonnance": f"RX-{moment:%y%m%d}-{random.randint(100, 999)}",
                    "employe_validateur_id": pharmacie.pharmacien_responsable_id.id,
                    "date_validation": fields.Datetime.to_string(moment)}
                delivrances.append(ordonnance)
            correspondances[uuid_ligne] = {"chantrea_delivrance_id": ordonnance["uuid"]}
        elif classe == "ordonnance" and tirage < 0.40:
            derogation = {"uuid": str(uuid.uuid4()), "type": "derogation",
                          "patient_nom": client.name or random.choice(CLIENTS[pharmacie])[0],
                          "motif_derogation": random.choice(MOTIFS),
                          "employe_validateur_id": pharmacie.pharmacien_responsable_id.id,
                          "date_validation": fields.Datetime.to_string(moment)}
            delivrances.append(derogation)
            correspondances[uuid_ligne] = {"chantrea_delivrance_id": derogation["uuid"]}
        lignes.append([0, 0, valeurs])
    if not lignes:
        return None
    # Code du pharmacien vérifié par le serveur (D43) ; quelques validations hors ligne, signalées.
    for delivrance in delivrances:
        if random.random() > 0.03:
            delivrance["jeton_validation"] = jeton_validation(env, delivrance["uuid"], delivrance["employe_validateur_id"])
    # Totaux calculés comme Odoo (arrondi global de la TVA, réglage de la société) : la taxe s'applique
    # à la somme hors taxe de chaque groupe de taxes, sinon Odoo trouve un centime d'écart.
    groupes = {}
    for ligne in lignes:
        cle = tuple(ligne[2]["tax_ids"][0][2])
        groupes[cle] = groupes.get(cle, 0.0) + ligne[2]["price_unit"] * ligne[2]["qty"]
    total = taxe = 0.0
    for cle, base in groupes.items():
        calcul = env["account.tax"].browse(cle).compute_all(base, devise, 1.0)
        total += calcul["total_included"]
        taxe += calcul["total_included"] - calcul["total_excluded"]
    total, taxe = devise.round(total), devise.round(taxe)
    taux = caisse.chantrea_taux_caisse or 4000
    paiement = {"name": fields.Datetime.to_string(moment)}
    commande = {"chantrea_taux": taux, "chantrea_mode_rendu": "mixte", "chantrea_rendu_usd": 0.0,
                "chantrea_rendu_khr": 0.0}
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    khqr = caisse.payment_method_ids.filtered(lambda m: m.payment_method_type == "qr_code")
    mode = random.choices(["dollars", "mixte", "riels", "khqr_usd", "khqr_khr"], weights=[45, 20, 12, 15, 8])[0]
    if mode.startswith("khqr") and not khqr:
        mode = "dollars"
    if mode == "dollars":  # billets en dollars, monnaie : dollars entiers + riels
        recu = max(1, -(-total // 1)) if total < 5 else -(-total // 5) * 5
        rendu = devise.round(recu - total)
        commande["chantrea_rendu_usd"] = int(rendu)
        commande["chantrea_rendu_khr"] = arrondir_riels((rendu - int(rendu)) * taux, 100)
        paiement.update(payment_method_id=especes.id, amount=recu, chantrea_especes_usd=recu)
    elif mode == "mixte":  # dollars entiers + le reste en riels
        usd = int(total)
        khr = arrondir_riels((total - usd) * taux, 100, "haut")
        recu = devise.round(usd + khr / taux)
        paiement.update(payment_method_id=especes.id, amount=recu, chantrea_especes_usd=usd, chantrea_montant_khr=khr)
    elif mode == "riels":
        khr = arrondir_riels(total * taux, 100, "haut")
        recu = devise.round(khr / taux)
        paiement.update(payment_method_id=especes.id, amount=recu, chantrea_especes_usd=0, chantrea_montant_khr=khr)
    else:
        en_riels = mode == "khqr_khr"
        methode = khqr.filtered(lambda m: m.chantrea_khqr_riels == en_riels)[:1] or khqr[:1]
        recu = total
        paiement.update(payment_method_id=methode.id, amount=total,
                        chantrea_montant_khr=arrondir_riels(total * taux, 100, "haut") if en_riels else 0)
    commande.update({
        "uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": session.user_id.id,
        "employee_id": employe.id, "pricelist_id": caisse.pricelist_id.id, "partner_id": client.id or False,
        "date_order": fields.Datetime.to_string(moment), "state": "paid",
        "amount_total": total, "amount_tax": taxe, "amount_paid": recu, "amount_return": devise.round(total - recu),
        "lines": lignes, "payment_ids": [[0, 0, paiement]], "chantrea_delivrance_ids": [[0, 0, d] for d in delivrances],
        "relations_uuid_mapping": {"pos.order.line": correspondances} if correspondances else {},
    })
    return commande


# --- Réapprovisionnement chez le fournisseur ------------------------------------------------------------
def reapprovisionner(pharmacie, jour):
    entrepot = pharmacie.warehouse_id
    lignes = []
    for produit in produits:
        stock = sum(env["stock.quant"].search([("product_id", "=", produit.id),
                                               ("location_id", "=", entrepot.lot_stock_id.id)]).mapped("quantity"))
        a_la_piece = bool(produit.product_tmpl_id.uom_ids)
        # Ventes des 3 dernières semaines : commande pour 3 semaines quand il reste moins de 10 jours.
        ventes = ventes_jour[(pharmacie.id, produit.id)]
        par_jour = sum(q for d, q in ventes.items() if (jour - d).days <= 21) / 21
        if stock < max(400 if a_la_piece else 15, par_jour * 10):
            lignes.append((produit, max(1000 if a_la_piece else 40, math.ceil(par_jour * 21 - stock))))
    if not lignes:
        return
    achat = env["purchase.order"].with_company(pharmacie.company_id).create({
        "partner_id": fournisseur.id, "company_id": pharmacie.company_id.id, "picking_type_id": entrepot.in_type_id.id,
        "order_line": [(0, 0, {"product_id": p.id, "product_qty": q, "price_unit": p.standard_price}) for p, q in lignes],
    })
    achat.button_confirm()
    for reception in achat.picking_ids:
        for mouvement in reception.move_ids:
            if not mouvement.move_line_ids:
                env["stock.move.line"].create({
                    "move_id": mouvement.id, "picking_id": reception.id, "product_id": mouvement.product_id.id,
                    "product_uom_id": mouvement.product_uom.id, "location_id": mouvement.location_id.id,
                    "location_dest_id": mouvement.location_dest_id.id})
            mouvement.move_line_ids.write({
                "lot_name": f"{pharmacie.code}-{mouvement.product_id.default_code}-{jour:%y%m%d}",
                "expiration_date": utc(jour, 12) + timedelta(days=random.randint(300, 900)),
                "quantity": mouvement.product_uom_qty,
            })
            mouvement.picked = True
        reception.button_validate()


# --- Jour par jour -----------------------------------------------------------------------------------
EMPLOYES = {
    pp: env["hr.employee"].search([("company_id", "=", pp.company_id.id)]),
    sr: env["hr.employee"].search([("company_id", "=", sr.company_id.id)]),
}
# Affluence de 7 h à 20 h : avant le travail, à midi et en fin de journée ; creux l'après-midi.
HEURES = list(range(7, 21))
AFFLUENCE = [9, 12, 8, 6, 7, 9, 6, 4, 4, 6, 10, 13, 11, 6]
nb_ventes = 0
jour = debut
# Pendant la génération, le stock est mis à jour à la clôture de chaque session (un bon de livraison par
# session au lieu d'un par vente : 18 mois en une à deux heures) ; « en temps réel » remis après (D9).
(pp | sr).company_id.write({"point_of_sale_update_stock_quantities": "closing"})
while jour < aujourd_hui:
    pris.clear()
    poids = [POPULARITE.get(m.chantrea_dci, 2) * facteur_saison(m.chantrea_dci, jour.month) for m in modeles]
    for pharmacie in (pp, sr):
        if jour.weekday() == 0 or jour == debut:
            with freeze_time(utc(jour, 7, 30)):
                reapprovisionner(pharmacie, jour)
        if pharmacie == sr and jour == debut + timedelta(days=JOURS // 2):
            with freeze_time(utc(jour, 8, 0)):
                transfert = env["chantrea.transfert.pharmacie"].create({
                    "destination_id": sr.id, "source_id": pp.id,
                    "ligne_ids": [(0, 0, {"product_id": produits[0].id, "quantite": 200})]})
                pickings = env["stock.picking"].browse(transfert.action_demander()["domain"][0][2])
                for picking in pickings.sorted(lambda p: p.company_id != pp.company_id):
                    picking.action_assign()
                    picking.move_ids.picked = True
                    picking.button_validate()
        affluence = affluence_du_jour(pharmacie, jour)
        for caisse in pharmacie.config_ids:
            base = 13 if pharmacie == pp else 9
            nombre = max(3, round(random.gauss(base * affluence, 3)))
            with freeze_time(utc(jour, 7, 0)):
                caisse.with_company(pharmacie.company_id).open_ui()
                session = caisse.current_session_id
                session.set_opening_control(50.0, None)
            heures = sorted(utc(jour, random.choices(HEURES, weights=AFFLUENCE)[0], random.randint(0, 59))
                            for _ in range(nombre))
            for moment in heures:
                with freeze_time(moment):
                    commande = vente(pharmacie, caisse, session, moment, random.choice(EMPLOYES[pharmacie]))
                    if commande:
                        env["pos.order"].with_company(pharmacie.company_id).sync_from_ui([commande])
                        nb_ventes += 1
            with freeze_time(utc(jour, 21, 0)):
                attendu = session.get_closing_control_data()["default_cash_details"]["amount"]
                session.post_closing_cash_details(attendu)
                resultat = session.close_session_from_ui()
                if not resultat.get("successful"):
                    raise SystemExit(f"Clôture impossible ({caisse.name}, {jour}) : {resultat.get('message')}")
    env.cr.commit()
    if jour.weekday() == 6:
        print(f"… {jour:%d/%m/%Y} : {nb_ventes} ventes")
    jour += timedelta(days=1)
(pp | sr).company_id.write({"point_of_sale_update_stock_quantities": "real"})
env.cr.commit()

# Risque de péremption (lot 7) : dans chaque pharmacie, un lot trop gros pour les ventes, qui périme bientôt.
for code, dci, nom_lot, quantite, jours in (("PNH", "Ciprofloxacin", "PNH-CIP-SLOW", 2000, 75),
                                            ("REP", "Chloramphenicol", "REP-CHL-SLOW", 120, 60)):
    pharmacie = Pharmacie.search([("code", "=", code)])
    produit = env["product.template"].search([("chantrea_dci", "=", dci), ("name", "ilike", "(DEMO)")], limit=1)
    lot = env["stock.lot"].create({"name": nom_lot, "product_id": produit.product_variant_id.id,
                                   "expiration_date": fields.Datetime.now() + timedelta(days=jours)})
    env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
        "product_id": produit.product_variant_id.id, "location_id": pharmacie.warehouse_id.lot_stock_id.id,
        "lot_id": lot.id, "inventory_quantity": quantite}).with_context(inventory_name="Opening stock").action_apply_inventory()
Pharmacie._cron_peremptions()  # rappels, quarantaine, risque de péremption
env.cr.commit()
print(f"Historique : {nb_ventes} ventes sur {JOURS} jours ({debut:%d/%m/%Y} → {aujourd_hui - timedelta(days=1):%d/%m/%Y}), "
      f"{env['purchase.order'].search_count([('partner_id', '=', fournisseur.id)])} achats, "
      f"{env['chantrea.delivrance'].search_count([])} délivrances, "
      f"{env['chantrea.ordonnance'].search_count([])} ordonnances.")
