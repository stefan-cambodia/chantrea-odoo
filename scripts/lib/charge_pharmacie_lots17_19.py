# Base de CHARGE, lots 17 à 19 (lot 20, D102), poste local uniquement : ajoute à la base de charge des pharmacies
# (scripts/charge_pharmacie.sh) environ trois mois d'activité des modules des lots 17 à 19, pour les mesurer
# (scripts/mesures_pharmacie.sh, docs/pharmacy/PERFORMANCES.md). Exécuté dans « odoo shell » par
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-17-19
# Un seul processus (mémoire du poste). Relançable : reprend après la dernière semaine terminée.
#
# - taux USD/KHR de la GDT de chaque jour (les déclarations convertissent chaque écriture au taux de son jour) ;
# - tiers payant : quatre organismes, des cartes pour une partie des patients, quelques ventes par jour et par
#   pharmacie avec la part du tiers calculée par le serveur (comme la caisse) ; une session par semaine et par
#   pharmacie, clôturée (créances sur les organismes) ; bordereaux de chaque mois, envoyés sauf le dernier, refus ;
# - commandes à distance : zones, quelques commandes par jour et par pharmacie (saisies ou venues de Telegram),
#   préparées, livrées ou retirées et encaissées à la caisse, quelques annulées ; à la fin, des commandes ouvertes ;
# - déclarations : factures des achats reçus de la période, factures de TVA à des clients assujettis.
import base64
import io
import os
import random
import uuid
from collections import defaultdict
from datetime import datetime, time, timedelta

import pytz
from dateutil.relativedelta import relativedelta
from freezegun import freeze_time
from PIL import Image

from odoo import Command, fields
from odoo.exceptions import UserError

JOURS = int(os.environ.get("CHARGE_JOURS") or 91)
TIERS_PAR_JOUR = float(os.environ.get("CHARGE_TIERS") or 4)  # ventes en tiers payant, par jour et par pharmacie
DISTANCE_PAR_JOUR = float(os.environ.get("CHARGE_DISTANCE") or 3)  # commandes à distance, par jour et par pharmacie
FUSEAU = pytz.timezone("Asia/Phnom_Penh")
random.seed(20)


def utc(jour, heure, minute=0):
    return FUSEAU.localize(datetime.combine(jour, time(heure, minute))).astimezone(pytz.utc).replace(tzinfo=None)


admin = env.ref("base.user_admin")
pharmacies = env["chantrea.pharmacie"].search([], order="id")
if len(pharmacies) < 3:
    raise SystemExit("Base de charge absente : lancer d'abord scripts/charge_pharmacie.sh.")
mere = pharmacies[:1].company_id.root_id
env = env(user=admin, context=dict(env.context, allowed_company_ids=(mere | pharmacies.company_id).ids))
pharmacies = pharmacies.with_env(env)
Parametre = env["ir.config_parameter"]
aujourd_hui = fields.Date.context_today(admin)
lundi = aujourd_hui - timedelta(days=JOURS)
lundi -= timedelta(days=lundi.weekday())
semaines = [lundi + timedelta(weeks=n) for n in range((aujourd_hui - lundi).days // 7)]
faites = int(Parametre.get_param("chantrea.charge_lots17_19_semaines") or 0)
# Les dates de l'historique ont été décalées après coup (PERFORMANCES.md) : les numéros des écritures ne
# correspondent plus à leur année. Odoo prévoit ce réglage pour les journaux « dérangés » ; base de charge seulement.
Parametre.set_param("sequence.mixin.constraint_start_date", "2100-01-01")

# --- Taux GDT de chaque jour (mère : les déclarations le lisent pour toute la société) ------------------------
khr = env.ref("base.KHR")
Taux = env["res.currency.rate"]
deja = set(Taux.search([("currency_id", "=", khr.id), ("company_id", "=", mere.id)]).mapped("name"))
taux, valeurs = 4050.0, []
for n in range((aujourd_hui - lundi).days + 40):
    jour = lundi - timedelta(days=40) + timedelta(days=n)
    taux = min(4120.0, max(3990.0, taux + random.choice([-3, -1, 0, 0, 1, 2, 3])))
    if jour not in deja and jour < aujourd_hui:
        valeurs.append({"currency_id": khr.id, "company_id": mere.id, "name": jour, "rate": taux,
                        "chantrea_source": "gdt"})
Taux.create(valeurs)
env.cr.commit()

# --- Organismes, cartes, zones (une seule fois) ---------------------------------------------------------------
Tiers = env["chantrea.tiers.payant"]
organismes = Tiers.search([("name", "like", "% (LOAD)")], order="id")
if not organismes:
    partenaires = env["res.partner"].create([
        {"name": nom, "is_company": True, "email": f"claims{n}@load.example", "city": "Phnom Penh"}
        for n, nom in enumerate(["Mekong Insurance (LOAD)", "Forte Health (LOAD)", "Garment Fund (LOAD)",
                                 "Health NGO (LOAD)"])])
    vitamines = env["chantrea.pharmacie.classe"].search([("code", "=", "A11")], limit=1)
    organismes = Tiers.create([
        {"name": "Mekong Insurance (LOAD)", "type": "assureur", "partner_id": partenaires[0].id, "taux": 80.0,
         "plafond_annuel": 300.0, "delai_paiement": 30},
        {"name": "Forte Health (LOAD)", "type": "assureur", "partner_id": partenaires[1].id, "taux": 70.0,
         "plafond_vente": 20.0, "plafond_annuel": 250.0, "delai_paiement": 45},
        {"name": "Garment Fund (LOAD)", "type": "employeur", "partner_id": partenaires[2].id, "taux": 100.0,
         "plafond_vente": 15.0, "plafond_annuel": 150.0, "delai_paiement": 15,
         "classe_exclue_ids": [Command.set(vitamines.ids)]},
        {"name": "Health NGO (LOAD)", "type": "ong", "partner_id": partenaires[3].id, "taux": 100.0,
         "plafond_annuel": 120.0, "delai_paiement": 30},
    ])
    patients = env["res.partner"].search([("name", "like", "Patient % (LOAD)")], order="id")
    # Deux patients sur cinq ont une carte (un organisme chacun).
    env["chantrea.adhesion"].create([
        {"partner_id": patient.id, "tiers_id": organismes[rang % len(organismes)].id,
         "numero": f"LOAD-{rang:04d}", "date_fin": aujourd_hui + timedelta(days=365)}
        for rang, patient in enumerate(patients) if (rang // len(pharmacies)) % 5 < 2])
    mere.chantrea_distance_coursier = True
    env["chantrea.distance.zone"].create([
        {"name": nom, "pharmacie_id": pharmacie.id, "frais": frais, "sequence": sequence}
        for pharmacie in pharmacies
        for sequence, (nom, frais) in enumerate([("Town centre", 1.0), ("Up to 5 km", 1.5), ("Up to 15 km", 3.0)])])
    clients = env["res.partner"].create([
        {"name": f"Clinic {pharmacie.code}-{n} (LOAD)", "is_company": True, "vat": f"K001-9{pharmacie.id:04d}{n:04d}",
         "city": pharmacie.city} for pharmacie in pharmacies for n in (1, 2)])
    env.cr.commit()
    print(f"{len(organismes)} organismes, {env['chantrea.adhesion'].search_count([])} cartes, zones et cliniques.")
cartes = env["chantrea.adhesion"].search([("numero", "like", "LOAD-")])
patients = env["res.partner"].search([("name", "like", "Patient % (LOAD)")], order="id")
cartes_de = {p.id: cartes.filtered(lambda c, rang=rang: c.partner_id in patients[rang::len(pharmacies)])
             for rang, p in enumerate(pharmacies)}
patients_de = {p.id: patients[rang::len(pharmacies)] for rang, p in enumerate(pharmacies)}
zones_de = {p.id: env["chantrea.distance.zone"].search([("pharmacie_id", "=", p.id)]) for p in pharmacies}
cliniques_de = {p.id: env["res.partner"].search([("name", "like", f"Clinic {p.code}-% (LOAD)")]) for p in pharmacies}
employes = {p.id: env["hr.employee"].search([("company_id", "=", p.company_id.id)]) for p in pharmacies}
modele = env["account.chart.template"].with_company(mere)
tva_vente = modele.ref("l10n_kh_tax_sale_10_m_t")
frais_livraison = env.ref("chantrea_pharmacie_distance.produit_frais_livraison")

# Médicaments libres et de conseil (ni ordonnance ni délivrance à enregistrer), stock suivi en mémoire (FEFO).
produits = env["product.product"].search([("chantrea_medicament", "=", True),
                                          ("chantrea_delivrance", "in", ("libre", "conseil"))])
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


def prendre(pharmacie, produit, qte, moment):
    for lot in stock[(pharmacie.id, produit.id)]:
        if lot[2] >= qte and (not lot[1] or lot[1] > moment):
            lot[2] -= qte
            return lot[0]
    return None


def articles(pharmacie, moment, nombre):
    """[(produit, quantité, lot)] pris dans le stock de la pharmacie."""
    choisis = []
    for produit in random.sample(list(produits), nombre * 15):
        qte = random.choice([1, 2, 5, 10]) if produit.product_tmpl_id.uom_ids else 1
        lot = prendre(pharmacie, produit, qte, moment)
        if lot:
            choisis.append((produit, qte, lot))
        if len(choisis) == nombre:
            break
    return choisis


def ligne_vente(produit, qte, prix, lot=None):
    taxes = taxes_produit.get(produit.id) or produit.taxes_id.filtered(lambda t: t.company_id == mere)
    calcul = taxes.compute_all(prix, mere.currency_id, qte, product=produit)
    valeurs = {"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": qte, "price_unit": prix,
               "price_subtotal": calcul["total_excluded"], "price_subtotal_incl": calcul["total_included"],
               "tax_ids": [[6, 0, taxes.ids]]}
    if lot:
        valeurs["pack_lot_ids"] = [[0, 0, {"lot_name": lot}]]
    return [0, 0, valeurs], taxes, calcul["total_included"]


def envoyer(caisse, session, moment, employe, lignes_taxes, paiements_avant=(), **autres):
    """Vente envoyée comme par la caisse ; les espèces paient le reste."""
    groupes = defaultdict(float)
    for ligne, taxes, _ttc in lignes_taxes:
        groupes[tuple(taxes.ids)] += ligne[2]["price_unit"] * ligne[2]["qty"]
    total = taxe = 0.0
    for cle, base in groupes.items():
        calcul = env["account.tax"].browse(cle).compute_all(base, mere.currency_id, 1.0)
        total += calcul["total_included"]
        taxe += calcul["total_included"] - calcul["total_excluded"]
    total, taxe = round(total, 2), round(taxe, 2)
    paiements = [[0, 0, p] for p in paiements_avant]
    reste = round(total - sum(p["amount"] for p in paiements_avant), 2)
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    if reste > 0:
        paiements.append([0, 0, {"payment_method_id": especes.id, "amount": reste, "chantrea_especes_usd": reste,
                                 "name": fields.Datetime.to_string(moment)}])
    commande = {"uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": session.user_id.id,
                "employee_id": employe.id, "pricelist_id": caisse.pricelist_id.id,
                "date_order": fields.Datetime.to_string(moment), "state": "paid", "amount_total": total,
                "amount_tax": taxe, "amount_paid": total, "amount_return": 0.0,
                "lines": [l for l, _t, _ttc in lignes_taxes], "payment_ids": paiements,
                "chantrea_taux": caisse.chantrea_taux_caisse or 4000, "chantrea_mode_rendu": "mixte",
                "chantrea_rendu_usd": 0.0, "chantrea_rendu_khr": 0.0, **autres}
    try:
        with env.cr.savepoint():
            return env["pos.order"].with_company(caisse.company_id).sync_from_ui([commande])
    except UserError as erreur:  # arrondi rare du reste à payer : la vente est sautée, la charge continue
        print(f"Vente sautée ({moment:%d/%m/%Y}) : {erreur}")
        return None


def vente_tiers(pharmacie, caisse, session, moment, employe):
    carte = random.choice(cartes_de[pharmacie.id]) if cartes_de[pharmacie.id] else None
    choisis = articles(pharmacie, moment, random.choice([1, 1, 2, 3])) if carte else []
    if not choisis:
        return
    lignes = [ligne_vente(p, q, p.lst_price, lot) for p, q, lot in choisis]
    donnees = [{"product_id": l[0][2]["product_id"], "montant": l[2], "ordonnance": False} for l in lignes]
    part = carte.chantrea_part_tiers(donnees, caisse.id)["montant"]
    methode = caisse.payment_method_ids.filtered("chantrea_tiers_payant")[:1]
    avant = [{"payment_method_id": methode.id, "amount": part, "name": fields.Datetime.to_string(moment)}] \
        if part > 0 else []
    envoyer(caisse, session, moment, employe, lignes, avant, partner_id=carte.partner_id.id, chantrea_carte=carte.id)


IMAGE = None


def photo():
    global IMAGE
    if IMAGE is None:
        tampon = io.BytesIO()
        Image.new("RGB", (900, 1200), "white").save(tampon, "JPEG", quality=70)
        IMAGE = tampon.getvalue()
    return IMAGE


def commande_distance(pharmacie, jour, numero, etat_final="remise"):
    """Commande à distance d'un jour, menée jusqu'à « etat_final » ; rend (commande, vente à envoyer ou None)."""
    Commande = env["chantrea.commande.distance"]
    patient = random.choice(patients_de[pharmacie.id])
    mode = random.choices(["retrait", "livraison", "coursier"], weights=[60, 35, 5])[0]
    valeurs = {"pharmacie_id": pharmacie.id, "partner_id": patient.id, "mode_remise": mode,
               "demande": f"Order {numero} for {patient.name}: something for a cough, vitamins (LOAD)"}
    if mode != "retrait":
        zone = random.choice(zones_de[pharmacie.id])
        valeurs.update(zone_id=zone.id, adresse=f"House {numero}, street {random.randint(1, 600)}")
        if mode == "coursier":
            valeurs["frais"] = 2.5
    if random.random() < 0.6:
        conversation = env["chantrea.telegram.conversation"].search([("partner_id", "=", patient.id)], limit=1)
        if not conversation:
            conversation = env["chantrea.telegram.conversation"].sudo().create({
                "chat_id": str(700000000 + patient.id), "nom_telegram": patient.name, "partner_id": patient.id,
                "langue": "km_KH", "etape": "commande", "pharmacie_id": pharmacie.id})
        valeurs.update(canal="telegram", conversation_id=conversation.id)
    if random.random() < 0.15:
        valeurs["piece_ids"] = [Command.create({"name": "photo.jpg", "raw": photo(), "mimetype": "image/jpeg"})]
    with freeze_time(utc(jour, random.randint(7, 11), random.randint(0, 59))):
        # Commande du bot : créée en sudo, comme par le bot (canal et conversation sont des champs du serveur).
        commande = (Commande.sudo().create(valeurs).sudo(False) if valeurs.get("conversation_id")
                    else Commande.create(valeurs))
    if etat_final == "nouvelle":
        return commande, None
    if random.random() < 0.05 and etat_final == "remise":
        with freeze_time(utc(jour, 12)):
            commande.action_annuler("Patient bought elsewhere (LOAD)")
        return commande, None
    moment = utc(jour, random.randint(11, 13), random.randint(0, 59))
    with freeze_time(moment):
        commande.action_preparer()
    if etat_final == "preparation":
        return commande, None
    choisis = articles(pharmacie, moment, random.choice([1, 2, 2, 3]))
    if not choisis:  # rien en stock : annulée (sinon le patient atteindrait la limite de commandes ouvertes)
        with freeze_time(moment):
            commande.action_annuler("Out of stock (LOAD)")
        return commande, None
    caisse = pharmacie.config_ids.sorted("id")[:1]
    with freeze_time(moment + timedelta(minutes=20)):
        commande.chantrea_caisse_prete([{"product_id": p.id, "qty": q, "price_unit": p.lst_price, "lot": lot}
                                        for p, q, lot in choisis], caisse.id)
    if mode != "retrait" and etat_final in ("en_route", "remise"):
        with freeze_time(utc(jour, 15)):
            commande.action_en_route()
    if etat_final != "remise":
        return commande, None
    lignes = [ligne_vente(l.product_id, l.quantite, l.prix_unitaire, l.lot_nom) for l in commande.ligne_ids]
    if commande.frais:
        lignes.append(ligne_vente(frais_livraison, 1, commande.frais))
    return commande, lignes


# --- Semaines : session hebdomadaire par pharmacie -----------------------------------------------------------
caisses = pharmacies.mapped(lambda p: p.config_ids.sorted("id")[:1])
caisses._chantrea_assurer_tiers_payant()
caisses._chantrea_assurer_especes()
pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "closing"})
env.cr.commit()
charger_stock()
# Commandes restées en préparation faute de stock (version précédente du script) : annulées.
if faites < len(semaines):
    env["chantrea.commande.distance"].search([("state", "=", "preparation"), ("demande", "like", "(LOAD)")]) \
        .action_annuler("Out of stock (LOAD)")
env.cr.commit()
for rang, debut in enumerate(semaines):
    if rang < faites:
        continue
    nb_tiers = nb_distance = 0
    for pharmacie in pharmacies:
        caisse = pharmacie.config_ids.sorted("id")[:1]
        with freeze_time(utc(debut, 7)):
            caisse.with_company(pharmacie.company_id).open_ui()
            session = caisse.current_session_id
            session.set_opening_control(50.0, None)
        for jour in (debut + timedelta(days=n) for n in range(7)):
            if jour >= aujourd_hui:
                break
            for _ in range(max(0, round(random.gauss(TIERS_PAR_JOUR, 1.5)))):
                moment = utc(jour, random.randint(7, 20), random.randint(0, 59))
                with freeze_time(moment):
                    vente_tiers(pharmacie, caisse, session, moment, random.choice(employes[pharmacie.id]))
                nb_tiers += 1
            for _ in range(max(0, round(random.gauss(DISTANCE_PAR_JOUR, 1)))):
                commande, lignes = commande_distance(pharmacie, jour, nb_distance)
                nb_distance += 1
                if lignes:
                    moment = utc(jour, random.randint(16, 19), random.randint(0, 59))
                    with freeze_time(moment):
                        envoyer(caisse, session, moment, random.choice(employes[pharmacie.id]), lignes,
                                partner_id=commande.partner_id.id, chantrea_commande_distance=commande.id)
            # Factures de TVA à une clinique assujettie (deux par semaine environ).
            if random.random() < 0.3 and cliniques_de[pharmacie.id]:
                with freeze_time(utc(jour, 10)):
                    facture = env["account.move"].with_company(pharmacie.company_id).create({
                        "move_type": "out_invoice", "partner_id": random.choice(cliniques_de[pharmacie.id]).id,
                        "invoice_date": jour, "partner_bank_id": False, "invoice_line_ids": [Command.create({
                            "name": "Medical supplies (LOAD)", "quantity": random.randint(1, 20),
                            "price_unit": round(random.uniform(2, 40), 2), "tax_ids": [Command.set(tva_vente.ids)]})]})
                    facture.action_post()
        fin = min(debut + timedelta(days=6), aujourd_hui - timedelta(days=1))
        with freeze_time(utc(fin, 21)):
            session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
            resultat = session.close_session_from_ui()
            if not resultat.get("successful"):
                raise SystemExit(f"Clôture impossible ({caisse.name}, {fin}) : {resultat.get('message')}")
    Parametre.set_param("chantrea.charge_lots17_19_semaines", str(rang + 1))
    env.cr.commit()
    print(f"Semaine du {debut:%d/%m/%Y} : {nb_tiers} ventes en tiers payant, {nb_distance} commandes à distance.",
          flush=True)

# --- Rattrapage (base de charge du 05/12/2026) : la première version ne donnait des cartes qu'aux patients de 4
# pharmacies sur 10 (patients répartis un sur dix, cartes deux sur cinq). Cartes manquantes, puis les ventes en
# tiers payant des semaines déjà faites pour les pharmacies qui n'en ont aucune, et leurs bordereaux.
if os.environ.get("CHARGE_RATTRAPAGE"):
    avec_carte = cartes.partner_id
    nouvelles = env["chantrea.adhesion"].create([
        {"partner_id": patient.id, "tiers_id": organismes[rang % len(organismes)].id,
         "numero": f"LOAD-R{rang:04d}", "date_fin": aujourd_hui + timedelta(days=365)}
        for rang, patient in enumerate(patients)
        if (rang // len(pharmacies)) % 5 < 2 and patient not in avec_carte])
    env.cr.commit()
    cartes |= nouvelles
    for rang, p in enumerate(pharmacies):
        cartes_de[p.id] = cartes.filtered(lambda c, rang=rang: c.partner_id in patients[rang::len(pharmacies)])
    sans_prise = pharmacies.filtered(lambda p: not env["chantrea.prise.en.charge"].search_count(
        [("pharmacie_id", "=", p.id)]))
    print(f"Rattrapage : {len(nouvelles)} cartes, pharmacies {', '.join(sans_prise.mapped('code'))}.", flush=True)
    for debut in semaines:
        nb_tiers = 0
        for pharmacie in sans_prise:
            caisse = pharmacie.config_ids.sorted("id")[:1]
            with freeze_time(utc(debut, 7)):
                caisse.with_company(pharmacie.company_id).open_ui()
                session = caisse.current_session_id
                session.set_opening_control(50.0, None)
            for jour in (debut + timedelta(days=n) for n in range(7)):
                if jour >= aujourd_hui:
                    break
                for _ in range(max(0, round(random.gauss(TIERS_PAR_JOUR, 1.5)))):
                    moment = utc(jour, random.randint(7, 20), random.randint(0, 59))
                    with freeze_time(moment):
                        vente_tiers(pharmacie, caisse, session, moment, random.choice(employes[pharmacie.id]))
                    nb_tiers += 1
            fin = min(debut + timedelta(days=6), aujourd_hui - timedelta(days=1))
            with freeze_time(utc(fin, 21)):
                session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
                resultat = session.close_session_from_ui()
                if not resultat.get("successful"):
                    raise SystemExit(f"Clôture impossible ({caisse.name}, {fin}) : {resultat.get('message')}")
        env.cr.commit()
        print(f"Rattrapage, semaine du {debut:%d/%m/%Y} : {nb_tiers} ventes en tiers payant.", flush=True)
    mois = (lundi + relativedelta(months=1)).replace(day=1)
    while mois <= aujourd_hui:
        with freeze_time(utc(mois, 6)):
            prepares = env["chantrea.tiers.bordereau"]._preparer(mois - timedelta(days=1), sans_prise)
            if mois + relativedelta(months=1) <= aujourd_hui:
                prepares.action_envoyer()
        mois += relativedelta(months=1)
    env.cr.commit()

# --- Fin (une seule fois) : factures d'achat, bordereaux, refus, commandes ouvertes ------------------------------
if not Parametre.get_param("chantrea.charge_lots17_19_fin"):
    achats = env["purchase.order"].search([("state", "=", "purchase"), ("invoice_status", "=", "to invoice"),
                                           ("date_approve", ">=", utc(lundi, 0))])
    for achat in achats:
        jour = fields.Datetime.context_timestamp(admin, achat.date_approve).date() + timedelta(days=3)
        with freeze_time(utc(min(jour, aujourd_hui - timedelta(days=1)), 9)):
            achat.with_company(achat.company_id).action_create_invoice()
            for facture in achat.invoice_ids.filtered(lambda f: f.state == "draft"):
                facture.invoice_date = fields.Date.context_today(admin)
                facture.action_post()
    env.cr.commit()
    print(f"{len(achats)} factures d'achat validées.")
    Bordereau = env["chantrea.tiers.bordereau"]
    mois = (lundi + relativedelta(months=1)).replace(day=1)
    bordereaux = Bordereau
    while mois <= aujourd_hui:
        with freeze_time(utc(mois, 6)):
            prepares = Bordereau._preparer(mois - timedelta(days=1), pharmacies)
            if mois + relativedelta(months=1) <= aujourd_hui:
                prepares.action_envoyer()
        bordereaux |= prepares
        mois += relativedelta(months=1)
    prises = bordereaux.filtered(lambda b: b.state == "sent").prise_ids
    for prise in random.sample(list(prises), min(12, len(prises))):
        env["chantrea.tiers.refus"].create({"prise_ids": [Command.set(prise.ids)], "type": "patient",
                                            "motif": "Card not valid on the day of the sale (LOAD)"}).action_refuser()
    env.cr.commit()
    print(f"{len(bordereaux)} bordereaux, {min(12, len(prises))} refus.")
    # Commandes ouvertes ces derniers jours, dans tous les états.
    for pharmacie in pharmacies:
        for n, etat in enumerate(["nouvelle", "nouvelle", "preparation", "prete", "prete", "en_route"]):
            commande_distance(pharmacie, aujourd_hui - timedelta(days=n % 3 + 1), 90000 + n, etat)
    Parametre.set_param("chantrea.charge_lots17_19_fin", "1")
    env.cr.commit()
pharmacies.company_id.write({"point_of_sale_update_stock_quantities": "real"})
env.cr.commit()
print(f"Lots 17 à 19 : {env['chantrea.prise.en.charge'].search_count([])} prises en charge, "
      f"{env['chantrea.commande.distance'].search_count([])} commandes à distance, "
      f"{env['chantrea.tiers.bordereau'].search_count([])} bordereaux, "
      f"{env['account.move'].search_count([('move_type', 'in', ('out_invoice', 'in_invoice'))])} factures.")
