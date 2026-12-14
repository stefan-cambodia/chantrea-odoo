# Base de CHARGE, lots 30 et 32 (lot 33, D148), poste local uniquement : ajoute à la base de charge des pharmacies
# (scripts/charge_pharmacie.sh) environ trois mois d'activité des modules des lots 30 et 32, pour les mesurer
# (scripts/mesures_pharmacie.sh, docs/pharmacy/PERFORMANCES.md). Exécuté dans « odoo shell » par
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-30-32
# Un seul processus. Relançable : chaque étape terminée est notée, les semaines aussi.
#
# - clients pros (lot 13) : 30 cliniques, ONG et entreprises avec un plafond ; ventes à crédit aux caisses, facturées
#   chaque mois ;
# - règlements de dettes (lot 30) : chaque semaine et dans chaque pharmacie, des règlements à la caisse (espèces ou
#   KHQR) des factures les plus anciennes, parfois en partie ; lettrage à la clôture de chaque session ;
# - KHQR (lot 30) : moyens KHQR sur toutes les pharmacies, ventes payées par KHQR chaque jour ; un relevé CSV par
#   mois et par pharmacie, importé et rapproché (quelques paiements absents, quelques virements) ;
# - stock : 50 médicaments sans ordonnance par pharmacie, dont 12 en lots courts (à risque de péremption) ;
# - déstockage (lot 32) : calcul de la nuit cinq semaines avant la fin, la moitié des propositions validées, ventes
#   des lots en déstockage ensuite ; calcul de la nuit à la fin, propositions laissées à valider.
import base64
import os
import random

import uuid
from collections import defaultdict
from datetime import datetime, time, timedelta

import pytz
from freezegun import freeze_time

from odoo import fields
from odoo.exceptions import UserError

JOURS = int(os.environ.get("CHARGE_JOURS") or 91)
KHQR_PAR_JOUR = float(os.environ.get("CHARGE_KHQR") or 4)  # ventes KHQR, par jour et pharmacie
FUSEAU = pytz.timezone("Asia/Phnom_Penh")
random.seed(33)


def utc(jour, heure, minute=0):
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
SEMAINE_DESTOCKAGE = max(0, len(semaines) - 5)  # calcul de nuit et validations au début de cette semaine
etapes = set(filter(None, (Parametre.get_param("chantrea.charge_lots30_32_etapes") or "").split(",")))
mesures = defaultdict(list)


def etape_faite(nom):
    etapes.add(nom)
    Parametre.set_param("chantrea.charge_lots30_32_etapes", ",".join(sorted(etapes)))
    env.cr.commit()


def duree(debut):  # os.times() : horloge que freezegun ne fige pas
    return f"{os.times().elapsed - debut:.1f} s"


# --- Clients pros et moyens de paiement --------------------------------------------------------------------------
Partenaire = env["res.partner"]
if "clients" not in etapes:
    types = ["clinique"] * 10 + ["ong"] * 10 + ["entreprise"] * 10
    for rang, type_ in enumerate(types, start=1):
        Partenaire.create({"name": f"Professional customer {rang:02d} (LOAD)", "is_company": True,
                           "chantrea_client_pro": type_, "chantrea_plafond_credit": random.choice([300, 500, 1000])})
    for pharmacie in pharmacies:
        if not pharmacie.chantrea_khqr_methode_ids:
            pharmacie.write({"chantrea_bakong_id": f"pharmacy_{pharmacie.code.lower()}@aclb",
                             "city": pharmacie.city or "Phnom Penh"})
            pharmacie.action_configurer_khqr()
    caisses = pharmacies.mapped(lambda p: p.config_ids.sorted("id")[:1])
    caisses._chantrea_assurer_compte_client()
    etape_faite("clients")
clients = Partenaire.search([("name", "like", "(LOAD)"), ("chantrea_client_pro", "!=", False)], order="id")
caisses = {pharmacie.id: pharmacie.config_ids.sorted("id")[:1] for pharmacie in pharmacies}


def methode(caisse, quoi):
    methodes = caisse.payment_method_ids
    if quoi == "especes":
        return methodes.filtered("is_cash_count")[:1]
    if quoi == "khqr":
        return methodes.filtered(lambda m: m.payment_method_type == "qr_code" and not m.chantrea_khqr_riels)[:1]
    return methodes.filtered(lambda m: m._chantrea_est_credit())[:1]


# --- Stock : la base de charge sort des ventes du lot 31 presque vide en médicaments sans ordonnance --------------
produits = env["product.product"].search([("chantrea_medicament", "=", True), ("chantrea_delivrance", "in",
                                                                                ("libre", "conseil"))])
if "stock" not in etapes:
    debut_destockage = semaines[SEMAINE_DESTOCKAGE]
    Lot = env["stock.lot"]
    for pharmacie in pharmacies:
        emplacement = pharmacie.warehouse_id.lot_stock_id
        choisis = random.sample(list(produits), 50)
        for rang, produit in enumerate(choisis):
            court = rang < 12  # lots courts : à risque de péremption au calcul de la nuit (déstockage)
            peremption = (datetime.combine(debut_destockage, time(12)) + timedelta(days=random.randint(65, 130))
                          if court else datetime.combine(aujourd_hui, time(12)) + timedelta(days=random.randint(400, 900)))
            lot = Lot.create({"name": f"{pharmacie.code}-L33-{rang:02d}", "product_id": produit.id,
                              "expiration_date": peremption})
            env["stock.quant"]._update_available_quantity(produit, emplacement, 60 if court else 120, lot_id=lot)
    etape_faite("stock")

# --- Ventes envoyées comme par la caisse --------------------------------------------------------------------------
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
    choisis = []
    for produit in random.sample(list(produits), min(len(produits), nombre * 15)):
        for lot in stock[(pharmacie.id, produit.id)]:
            if lot[2] >= 1 and (not lot[1] or lot[1] > moment):
                lot[2] -= 1
                choisis.append((produit, 1, lot[0], 0.0, produit.lst_price))
                break
        if len(choisis) == nombre:
            break
    return choisis


def ligne_vente(produit, qte, prix, lot, remise=0.0, destockage=0.0):
    taxes = taxes_produit.get(produit.id) or produit.taxes_id.filtered(lambda t: t.company_id == mere)
    paye = round(prix * (1 - remise / 100.0), 2)  # la caisse mène au prix réduit validé, au centime
    calcul = taxes.compute_all(paye, mere.currency_id, qte, product=produit)
    return [0, 0, {"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": qte, "price_unit": prix,
                   "discount": remise, "chantrea_destockage_remise": destockage,
                   "price_subtotal": calcul["total_excluded"], "price_subtotal_incl": calcul["total_included"],
                   "tax_ids": [[6, 0, taxes.ids]], "pack_lot_ids": [[0, 0, {"lot_name": lot}]]}], taxes, paye * qte


def envoyer(caisse, session, moment, choisis, paiement="especes", **autres):
    """Vente (ou règlement sans article) envoyée à sync_from_ui ; ``paiement`` : moyen, ou liste de paiements."""
    lignes = [ligne_vente(p, q, prix, lot, remise, remise) for p, q, lot, remise, prix in choisis]
    # Taxe calculée sur la base regroupée par taxes, comme l'écriture de clôture de la session (sinon un centime
    # d'écart la déséquilibre).
    groupes = defaultdict(float)
    for _ligne, taxes, base in lignes:
        groupes[tuple(taxes.ids)] += base
    total = taxe = 0.0
    for cle, base in groupes.items():
        calcul = env["account.tax"].browse(cle).compute_all(base, mere.currency_id, 1.0)
        total += calcul["total_included"]
        taxe += calcul["total_included"] - calcul["total_excluded"]
    total, taxe = round(total, 2), round(taxe, 2)
    if isinstance(paiement, list):
        paiements = [[0, 0, {"payment_method_id": m.id, "amount": montant, "name": fields.Datetime.to_string(moment)}]
                     for m, montant in paiement]
    else:
        moyen = methode(caisse, paiement)
        valeurs = {"payment_method_id": moyen.id, "amount": total, "name": fields.Datetime.to_string(moment)}
        if paiement == "khqr":
            valeurs["chantrea_khqr_md5"] = uuid.uuid4().hex
        paiements = [[0, 0, valeurs]]
    commande = {"uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": session.user_id.id,
                "pricelist_id": caisse.pricelist_id.id, "date_order": fields.Datetime.to_string(moment),
                "state": "paid", "amount_total": total, "amount_tax": taxe, "amount_paid": total, "amount_return": 0.0,
                "lines": [l[0] for l in lignes], "payment_ids": paiements,
                "chantrea_taux": caisse.chantrea_taux_caisse or 4000, "chantrea_mode_rendu": "mixte",
                "chantrea_rendu_usd": 0.0, "chantrea_rendu_khr": 0.0, **autres}
    try:
        with env.cr.savepoint():
            resultat = env["pos.order"].with_company(caisse.company_id).sync_from_ui([commande])
            return env["pos.order"].browse(resultat["pos.order"][0]["id"])
    except UserError as erreur:
        print(f"Vente sautée ({moment:%d/%m/%Y}) : {erreur}")
        return None


def regler(caisse, session, moment, client):
    """Règlement des factures les plus anciennes du client (la dernière parfois en partie), comme à la caisse."""
    dettes = client._chantrea_dettes()
    if not dettes["lignes"]:
        return None
    choisies = dettes["lignes"][:random.choice([1, 1, 2, 3])]
    montant = round(sum(d["reste"] for d in choisies), 2)
    if random.random() < 0.3:
        montant = round(montant * random.uniform(0.3, 0.9), 2)
    if montant <= 0:
        return None
    moyen = methode(caisse, random.choice(["especes", "especes", "khqr"]))
    return envoyer(caisse, session, moment, [], paiement=[(moyen, montant), (methode(caisse, "credit"), -montant)],
                   partner_id=client.id, chantrea_reglement=True,
                   chantrea_reglement_factures=",".join(str(d["id"]) for d in choisies))


def facturer(jour):
    debut = os.times().elapsed
    with freeze_time(utc(jour, 6)):
        for client in clients:
            if env["pos.order"]._chantrea_credits_a_facturer(partenaires=client):
                try:
                    with env.cr.savepoint():
                        client.with_user(manager).with_context(
                            allowed_company_ids=manager.company_ids.ids).action_chantrea_facturer_credits()
                except UserError as erreur:
                    print(f"Facturation sautée ({client.name}) : {erreur}")
    mesures["facturation du mois (30 clients)"].append(os.times().elapsed - debut)


# --- Déstockage (lot 32) --------------------------------------------------------------------------------------------
Destockage = env["chantrea.destockage"]
en_destockage = defaultdict(list)  # pharmacie → [(produit, lot, remise)]


def nuit_destockage(moment, valider):
    with freeze_time(moment):
        env.flush_all()
        debut = os.times().elapsed
        env["chantrea.risque.peremption"]._chantrea_recalculer()
        env["chantrea.equilibrage"]._chantrea_recalculer()
        propositions = Destockage._chantrea_nuit()
        mesures["calcul de la nuit : risque, équilibrage, déstockage"].append(os.times().elapsed - debut)
        if valider:
            choisies = propositions.filtered(lambda d: d.state == "proposee" and not d.sous_le_cout)
            choisies = choisies[:max(1, len(choisies) // 2)] if choisies else choisies
        if valider and choisies:
            debut = os.times().elapsed
            choisies.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids).action_valider()
            mesures["validation par le manager"].append(os.times().elapsed - debut)
        env.cr.commit()
        print(f"Déstockage ({moment:%d/%m/%Y}) : {len(propositions)} proposition(s).", flush=True)


def charger_destockages():
    en_destockage.clear()
    for destockage in Destockage.search([("state", "=", "en_cours")]):
        # Comme la caisse : remise qui mène du prix normal au prix réduit validé (D142).
        prix = destockage.prix_public or destockage.product_id.lst_price
        en_destockage[destockage.pharmacie_id.id].append(
            (destockage.product_id, destockage.lot_nom, (1 - destockage.prix_reduit / prix) * 100.0, prix))


# --- Semaines : ventes KHQR, ventes à crédit, règlements, ventes en déstockage, clôture ---------------------------
faites = int(Parametre.get_param("chantrea.charge_lots30_32_semaines") or 0)
if faites < len(semaines):
    pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "closing"})
    env.cr.commit()
    charger_stock()
    charger_destockages()
    for rang, debut_semaine in enumerate(semaines):
        if rang < faites:
            continue
        if rang == SEMAINE_DESTOCKAGE and "destockage_milieu" not in etapes:
            nuit_destockage(utc(debut_semaine, 2), valider=True)
            etape_faite("destockage_milieu")
            charger_destockages()
        if rang and rang % 4 == 0:
            facturer(debut_semaine)
        debut = os.times().elapsed
        compteurs = defaultdict(int)
        for pharmacie in pharmacies:
            caisse = caisses[pharmacie.id]
            with freeze_time(utc(debut_semaine, 7)):
                caisse.with_company(pharmacie.company_id).open_ui()
                session = caisse.current_session_id
                session.set_opening_control(50.0, None)
            for jour in (debut_semaine + timedelta(days=n) for n in range(7)):
                if jour >= aujourd_hui:
                    break
                moments = [utc(jour, random.uniform(8, 19.8)) for _ in
                           range(max(0, round(random.gauss(KHQR_PAR_JOUR, 1))))]
                for moment in sorted(moments):
                    choisis = articles(pharmacie, moment, random.choice([1, 2]))
                    if choisis:
                        with freeze_time(moment):
                            compteurs["khqr"] += bool(envoyer(caisse, session, moment, choisis, "khqr"))
                if random.random() < 0.3:  # vente à crédit d'un client pro
                    moment = utc(jour, random.uniform(9, 17))
                    choisis = articles(pharmacie, moment, random.choice([2, 3, 4]))
                    if choisis:
                        with freeze_time(moment):
                            compteurs["credit"] += bool(envoyer(caisse, session, moment, choisis, "credit",
                                                                partner_id=random.choice(clients).id))
                if random.random() < 0.3:  # règlement d'une dette
                    moment = utc(jour, random.uniform(9, 17))
                    with freeze_time(moment):
                        compteurs["reglement"] += bool(regler(caisse, session, moment, random.choice(clients)))
                for produit, lot, remise, prix in en_destockage[pharmacie.id]:
                    if random.random() < 0.15:
                        moment = utc(jour, random.uniform(8, 19.8))
                        with freeze_time(moment):
                            compteurs["destockage"] += bool(envoyer(caisse, session, moment,
                                                                    [(produit, 1, lot, remise, prix)], "especes"))
            fin = min(debut_semaine + timedelta(days=6), aujourd_hui - timedelta(days=1))
            reglements = session.order_ids.filtered("chantrea_reglement")
            with freeze_time(utc(fin, 21)):
                session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
                debut_cloture = os.times().elapsed
                resultat = session.close_session_from_ui()
                if reglements:
                    mesures[f"clôture d'une session avec règlements"].append(os.times().elapsed - debut_cloture)
                if not resultat.get("successful"):
                    raise SystemExit(f"Clôture impossible ({caisse.name}, {fin}) : {resultat.get('message')}")
        Parametre.set_param("chantrea.charge_lots30_32_semaines", str(rang + 1))
        env.cr.commit()
        print(f"Semaine du {debut_semaine:%d/%m/%Y} : {dict(compteurs)} ({duree(debut)}).", flush=True)
    pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "real"})
    env.cr.commit()

# --- Relevés KHQR (lot 30) : un par mois et par pharmacie ---------------------------------------------------------
if "releves" not in etapes:
    format_ = env.ref("chantrea_pharmacie_banque.format_type")
    debut_mois = (lundi + timedelta(days=7)).replace(day=1)
    mois = []
    while debut_mois < aujourd_hui.replace(day=1):
        suivant = (debut_mois + timedelta(days=32)).replace(day=1)
        mois.append((debut_mois, suivant))
        debut_mois = suivant
    for pharmacie in pharmacies:
        methodes = pharmacie.with_env(env)._chantrea_methodes_khqr()
        for debut_m, fin_m in mois:
            paiements = env["pos.payment"].search([
                ("payment_method_id", "in", methodes.ids), ("payment_date", ">=", utc(debut_m, 0)),
                ("payment_date", "<", utc(fin_m, 0)), ("is_change", "=", False)], order="payment_date")
            if not paiements:
                continue
            lignes = ["Date,Credit,Debit,Currency,Reference,Description"]
            for paiement in paiements:
                if random.random() < 0.01:
                    continue  # absent du relevé
                instant = pytz.utc.localize(paiement.payment_date + timedelta(minutes=random.randint(0, 3)))
                montant, devise = paiement._chantrea_montant_banque()
                reference = paiement.transaction_id[:8] if paiement.transaction_id and random.random() < 0.5 else ""
                lignes.append(f"{instant.astimezone(FUSEAU):%d/%m/%Y %H:%M:%S},{montant:.2f},,{devise.name},"
                              f"{reference},KHQR payment")
            for _n in range(3):  # virements de clients
                jour = debut_m + timedelta(days=random.randint(0, 27))
                lignes.append(f"{jour:%d/%m/%Y} 10:00:00,{random.randint(50, 400)}.00,,USD,,Transfer from a clinic")
            releve = env["chantrea.releve"].with_user(manager).with_context(
                allowed_company_ids=manager.company_ids.ids).create({
                    "pharmacie_id": pharmacie.id, "format_id": format_.id, "nom_fichier": f"{debut_m:%Y-%m}.csv",
                    "fichier": base64.b64encode(("\n".join(lignes) + "\n").encode())})
            debut = os.times().elapsed
            releve.action_importer()
            mesures["import et rapprochement d'un relevé d'un mois"].append(os.times().elapsed - debut)
            print(f"Relevé {pharmacie.code} {debut_m:%m/%Y} : {len(paiements)} paiement(s) KHQR, "
                  f"{len(releve.manquant_ids)} absent(s) ({duree(debut)}).", flush=True)
            env.cr.commit()
    etape_faite("releves")

# --- Déstockage à la fin : calcul de la nuit, propositions laissées à valider -------------------------------------
if "destockage_fin" not in etapes:
    nuit_destockage(utc(aujourd_hui, 2), valider=False)
    etape_faite("destockage_fin")

for nom, valeurs in mesures.items():
    print(f"{nom} : {len(valeurs)} fois, moyenne {sum(valeurs) / len(valeurs):.2f} s, au plus {max(valeurs):.2f} s")
print("Lots 30 et 32 : base de charge complétée.")
