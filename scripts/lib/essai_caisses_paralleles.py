"""Plusieurs caisses d'une même pharmacie rejouent leur file en même temps (lot 23, D115).

Lancé par scripts/essai_caisses_paralleles.sh dans `odoo shell`, trois modes (variable MODE) :
  preparer : une pharmacie, trois caisses à session ouverte, un médicament en un seul lot ;
  vendre   : une caisse (CAISSE = 0, 1, 2) envoie ses ventes par paquets, comme après une coupure ;
  verifier : aucune vente perdue ni en double, stock exact.
Lot 33 (D148), si le déstockage est installé : une vente sur quatre vend un second lot en déstockage (remise validée,
arrêtée pendant la coupure) ; ces lignes sont reliées à la remise et la vente est signalée (vendue hors ligne).
Lot 36 (D155), si le stock mis de côté (lot 34) est installé : une commande à distance met de côté 90 des 100 unités
d'un troisième lot pendant la coupure ; les caisses en vendent 12 : les deux ventes qui entament la réserve sont
signalées et la commande avertie. Une patiente enceinte achète un médicament contre-indiqué, approuvé par le
pharmacien : avec le jeton du serveur (approuvé avant la coupure), la vente passe ; avec le seul PIN, elle est à
vérifier.
Ne touche qu'une copie jetable de la base de test."""
import json
import os
import time
import uuid
from datetime import timedelta

from psycopg2 import OperationalError

from odoo import fields

from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

env = env(user=2, su=True, context=dict(env.context, allowed_company_ids=env["res.company"].search([]).ids))  # l'administrateur (le super-utilisateur du shell ne peut pas ouvrir une session de caisse)
MODE = os.environ["MODE"]
CAISSES = 3
VENTES = int(os.environ.get("VENTES", 40))
PAQUET = 10
STOCK = 10000
FICHIER = "/essai/essai_caisses.json"
DESTOCKAGE = "chantrea.destockage" in env.registry
RESERVE = "chantrea.stock.reserve" in env.registry and "chantrea.commande.distance" in env.registry
STOCK_RESERVE, MIS_DE_COTE = 100, 90


def produit_et_lot(nom="ESP-LOT"):
    produit = env["product.product"].search([("name", "=", "Essai parallèle")], limit=1)
    return produit, env["stock.lot"].search([("product_id", "=", produit.id), ("name", "=", nom)], limit=1)


def produit_contre_indique():
    produit = env["product.product"].search([("name", "=", "Essai contre-indiqué")], limit=1)
    return produit, env["stock.lot"].search([("product_id", "=", produit.id), ("name", "=", "ESP-CI")], limit=1)


def acteurs():
    return (env["hr.employee"].search([("name", "=", "Pharmacien essai parallèle")], limit=1),
            env["res.partner"].search([("name", "=", "Patiente essai parallèle")], limit=1))


def destockage():
    return env["chantrea.destockage"].search([("lot_nom", "=", "ESP-COURT")], limit=1) if DESTOCKAGE else None


if MODE == "preparer":
    pharmacie = env["chantrea.pharmacie"].create({"name": "Essai parallèle", "code": "ESP", "city": "Phnom Penh"})
    env.user.sudo().company_ids = [(4, pharmacie.company_id.id)]
    env = env(context=dict(env.context, allowed_company_ids=env["res.company"].search([]).ids))
    mere = pharmacie.company_id.root_id
    if not pharmacie.company_id.chart_template and mere.chart_template:  # plan comptable de la société mère
        env["account.chart.template"].try_loading(mere.chart_template, company=pharmacie.company_id, install_demo=False)
    configs = [env["pos.config"].browse(pharmacie.action_nouvelle_caisse()["res_id"]) for _ in range(CAISSES)]
    produit = env["product.template"].create({
        "name": "Essai parallèle", "chantrea_medicament": True, "list_price": 1.0, "available_in_pos": True,
        "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-ESP"}).product_variant_id
    lot = env["stock.lot"].create({"name": "ESP-LOT", "product_id": produit.id,
                                   "expiration_date": fields.Datetime.now().replace(year=2030)})
    env["stock.quant"]._update_available_quantity(produit, pharmacie.warehouse_id.lot_stock_id, STOCK, lot_id=lot)
    if DESTOCKAGE:  # second lot, vendu 0,60 $ au lieu de 1,00 $ depuis hier
        lot_court = env["stock.lot"].create({"name": "ESP-COURT", "product_id": produit.id,
                                             "expiration_date": fields.Datetime.now() + timedelta(days=60)})
        env["stock.quant"]._update_available_quantity(produit, pharmacie.warehouse_id.lot_stock_id, STOCK,
                                                      lot_id=lot_court)
        env["chantrea.destockage"].create({
            "pharmacie_id": pharmacie.id, "product_id": produit.id, "lot_id": lot_court.id, "state": "en_cours",
            "palier": 1, "remise_palier": 40, "prix_public": 1.0, "prix_reduit": 0.6,
            "debut": fields.Datetime.now() - timedelta(days=1)})
    if RESERVE:  # troisième lot (mis de côté pendant la coupure) ; médicament contre-indiqué pendant la grossesse
        lot_res = env["stock.lot"].create({"name": "ESP-RES", "product_id": produit.id,
                                           "expiration_date": fields.Datetime.now().replace(year=2030)})
        env["stock.quant"]._update_available_quantity(produit, pharmacie.warehouse_id.lot_stock_id, STOCK_RESERVE,
                                                      lot_id=lot_res)
        contre = env["product.template"].create({
            "name": "Essai contre-indiqué", "chantrea_medicament": True, "list_price": 2.0, "available_in_pos": True,
            "taxes_id": [(5, 0, 0)], "chantrea_visa_numero": "V-ESP-CI", "chantrea_grossesse": "contre_indique",
        }).product_variant_id
        lot_ci = env["stock.lot"].create({"name": "ESP-CI", "product_id": contre.id,
                                          "expiration_date": fields.Datetime.now().replace(year=2030)})
        env["stock.quant"]._update_available_quantity(contre, pharmacie.warehouse_id.lot_stock_id, STOCK, lot_id=lot_ci)
        env["res.partner"].create({"name": "Patiente essai parallèle", "chantrea_consentement_sante": True,
                                   "chantrea_terme_grossesse": fields.Date.today() + timedelta(days=90)})
        env["hr.employee"].create({"name": "Pharmacien essai parallèle", "company_id": pharmacie.company_id.id,
                                   "chantrea_pharmacien": True})
    sessions = []
    for config in configs:
        config.with_company(pharmacie.company_id).open_ui()
        config.current_session_id.set_opening_control(0, None)
        sessions.append(config.current_session_id.id)
    especes = [c.payment_method_ids.filtered("is_cash_count")[:1].id for c in configs]  # une par caisse
    env.cr.commit()
    json.dump({"pharmacie": pharmacie.id, "sessions": sessions, "especes": especes, "produit": produit.id,
               "pricelist": configs[0].pricelist_id.id, "config": configs[0].id}, open(FICHIER, "w"))
    print("PREPARE ok", sessions)

elif MODE == "vendre":
    donnees = json.load(open(FICHIER))
    caisse = int(os.environ["CAISSE"])
    pharmacie = env["chantrea.pharmacie"].browse(donnees["pharmacie"])
    produit, lot = produit_et_lot()
    session = env["pos.session"].browse(donnees["sessions"][caisse])
    # Ventes faites pendant la coupure (il y a une heure), envoyées au retour du réseau.
    pendant = fields.Datetime.to_string(fields.Datetime.now() - timedelta(hours=1))
    ventes = []
    for i in range(VENTES):
        lignes = [{"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": 1, "price_unit": 1.0,
                   "price_subtotal": 1.0, "price_subtotal_incl": 1.0, "tax_ids": [],
                   "pack_lot_ids": [[0, 0, {"lot_name": lot.name}]]}]
        if DESTOCKAGE and i % 4 == 0:
            lignes.append({"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": 1, "price_unit": 1.0,
                           "discount": 40.0, "chantrea_destockage_remise": 40.0, "price_subtotal": 0.6,
                           "price_subtotal_incl": 0.6, "tax_ids": [],
                           "pack_lot_ids": [[0, 0, {"lot_name": "ESP-COURT"}]]})
        accord = {}
        if RESERVE and i % 10 == 1:  # le lot mis de côté pendant la coupure (la caisse ne le sait pas)
            lignes.append({"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": 1, "price_unit": 1.0,
                           "price_subtotal": 1.0, "price_subtotal_incl": 1.0, "tax_ids": [],
                           "pack_lot_ids": [[0, 0, {"lot_name": "ESP-RES"}]]})
        if RESERVE and i % 10 == 2:  # contre-indiqué, approuvé ; jeton du serveur une fois sur deux
            contre, lot_ci = produit_contre_indique()
            lignes.append({"uuid": str(uuid.uuid4()), "product_id": contre.id, "qty": 1, "price_unit": 2.0,
                           "price_subtotal": 2.0, "price_subtotal_incl": 2.0, "tax_ids": [],
                           "chantrea_controles": "grossesse", "pack_lot_ids": [[0, 0, {"lot_name": lot_ci.name}]]})
            pharmacien, patiente = acteurs()
            produits = str(contre.product_tmpl_id.id)
            accord = {"partner_id": patiente.id, "chantrea_ci_employe_id": pharmacien.id,
                      "chantrea_ci_produits": produits, "chantrea_ci_motif": "Seen by the doctor (test)"}
        uuid_vente = str(uuid.uuid4())
        if accord and i % 20 == 2:
            accord["chantrea_ci_jeton"] = jeton_validation(env, uuid_vente, accord["chantrea_ci_employe_id"],
                                                           "contre_indication", accord["chantrea_ci_produits"])
        total = round(sum(l["price_subtotal_incl"] for l in lignes), 2)
        ventes.append({**accord,
            "uuid": uuid_vente, "name": f"Essai {caisse}", "session_id": session.id, "user_id": env.uid,
            "pricelist_id": donnees["pricelist"], "date_order": pendant,
            "state": "paid", "amount_total": total, "amount_tax": 0.0, "amount_paid": total, "amount_return": 0.0,
            "lines": [[0, 0, ligne] for ligne in lignes],
            "payment_ids": [[0, 0, {"payment_method_id": donnees["especes"][caisse], "amount": total,
                                    "name": pendant}]],
            "chantrea_delivrance_ids": []})
    reprises, debut = 0, time.monotonic()
    for i in range(0, len(ventes), PAQUET):
        paquet = ventes[i:i + PAQUET]
        while True:  # la caisse renvoie le paquet tant que le serveur n'a pas répondu
            try:
                env["pos.order"].with_company(pharmacie.company_id).sync_from_ui(paquet)
                env.cr.commit()
                break
            except OperationalError:  # conflit de transactions (verrou, sérialisation) : on rejoue, comme la caisse
                env.cr.rollback()
                reprises += 1
                if reprises > 200:
                    raise
                time.sleep(0.2)
    print(f"CAISSE {caisse}: {VENTES} ventes en {time.monotonic() - debut:.1f} s, {reprises} paquet(s) rejoué(s)")

elif MODE == "verifier":
    donnees = json.load(open(FICHIER))
    produit, lot = produit_et_lot()
    pharmacie = env["chantrea.pharmacie"].browse(donnees["pharmacie"])
    commandes = env["pos.order"].search([("session_id", "in", donnees["sessions"])])
    attendu = CAISSES * VENTES
    quants = env["stock.quant"].search([("lot_id", "=", lot.id),
                                        ("location_id", "=", pharmacie.warehouse_id.lot_stock_id.id)])
    stock = sum(quants.mapped("quantity"))
    erreurs = []
    if len(commandes) != attendu:
        erreurs.append(f"{len(commandes)} ventes au lieu de {attendu}")
    if len(set(commandes.mapped("uuid"))) != len(commandes):
        erreurs.append("ventes en double")
    if stock != STOCK - attendu:
        erreurs.append(f"stock {stock} au lieu de {STOCK - attendu}")
    if commandes.filtered(lambda c: c.state not in ("paid", "done")):
        erreurs.append("vente pas payée")
    remise = destockage()
    if remise:
        _p, lot_court = produit_et_lot("ESP-COURT")
        vendues = commandes.lines.filtered(lambda l: l.pack_lot_ids.lot_name == "ESP-COURT")
        attendues = CAISSES * len(range(0, VENTES, 4))
        if len(vendues) != attendues:
            erreurs.append(f"{len(vendues)} lignes en déstockage au lieu de {attendues}")
        if vendues.filtered(lambda l: l.chantrea_destockage_id != remise):
            erreurs.append("ligne en déstockage pas reliée à la remise")
        signalees = vendues.order_id.filtered(lambda c: "destockage" in (c.chantrea_ecart_ids.mapped("cause")))
        if signalees != vendues.order_id:
            erreurs.append(f"{len(vendues.order_id - signalees)} vente(s) en déstockage reçue(s) après l'arrêt "
                           "non signalée(s)")
        if commandes.filtered(lambda c: not c.lines.filtered(lambda l: l.pack_lot_ids.lot_name == "ESP-COURT")
                              and "destockage" in c.chantrea_ecart_ids.mapped("cause")):
            erreurs.append("vente sans déstockage signalée")
        stock_court = sum(env["stock.quant"].search([
            ("lot_id", "=", lot_court.id), ("location_id", "=", pharmacie.warehouse_id.lot_stock_id.id)
        ]).mapped("quantity"))
        if stock_court != STOCK - attendues:
            erreurs.append(f"stock du lot en déstockage {stock_court} au lieu de {STOCK - attendues}")
    detail_reserve = ""
    if RESERVE:
        _p, lot_res = produit_et_lot("ESP-RES")
        avec_res = commandes.filtered(lambda c: c.lines.filtered(lambda l: l.pack_lot_ids.lot_name == "ESP-RES"))
        vendues_res = len(range(1, VENTES, 10)) * CAISSES
        signalees_res = avec_res.filtered(lambda c: any("ESP-RES" in e.texte for e in c.chantrea_ecart_ids
                                                        if e.cause == "distance"))
        attendues_res = max(vendues_res - (STOCK_RESERVE - MIS_DE_COTE), 0)
        if len(avec_res) != vendues_res:
            erreurs.append(f"{len(avec_res)} ventes du lot mis de côté au lieu de {vendues_res}")
        if len(signalees_res) != attendues_res:
            erreurs.append(f"{len(signalees_res)} ventes signalées pour le lot mis de côté au lieu de {attendues_res}")
        commande = env["chantrea.commande.distance"].search([("demande", "=", "Essai parallèle (réserve)")], limit=1)
        if attendues_res and "ESP-RES" not in " ".join(commande.activity_ids.mapped("summary")):
            erreurs.append("commande à distance pas avertie")
        contre, _lot = produit_contre_indique()
        ci = commandes.filtered(lambda c: c.lines.filtered(lambda l: l.product_id == contre))
        avec_jeton = ci.filtered("chantrea_ci_verifie")
        conseil = ci.filtered(lambda c: "conseil" in c.chantrea_ecart_ids.mapped("cause"))
        if len(ci) != len(range(2, VENTES, 10)) * CAISSES:
            erreurs.append(f"{len(ci)} ventes du contre-indiqué")
        if len(avec_jeton) != len(range(2, VENTES, 20)) * CAISSES:
            erreurs.append(f"{len(avec_jeton)} accords vérifiés par le serveur")
        if conseil != ci - avec_jeton:
            erreurs.append(f"{len(conseil)} ventes du contre-indiqué à vérifier au lieu de {len(ci - avec_jeton)}")
        detail_reserve = (f", lot mis de côté : {len(avec_res)} ventes dont {len(signalees_res)} signalées, commande "
                          f"avertie ; contre-indiqué : {len(avec_jeton)} accords vérifiés, {len(conseil)} au PIN à "
                          "vérifier")
    print("VERIFICATION:", "ECHEC " + "; ".join(erreurs) if erreurs else f"ok ({len(commandes)} ventes, stock {stock}"
          + (f", {len(vendues)} lignes en déstockage reliées et signalées" if remise else "") + detail_reserve + ")")


elif MODE == "arreter":  # pendant la coupure : remise de déstockage arrêtée, commande à distance prête
    remise = destockage()
    if remise:
        remise.write({"state": "arretee", "fin": fields.Datetime.now() - timedelta(minutes=30)})
        env.cr.commit()
        print("ARRET ok", remise.name)
    if RESERVE:
        donnees = json.load(open(FICHIER))
        produit, lot_res = produit_et_lot("ESP-RES")
        _pharmacien, patiente = acteurs()
        commande = env["chantrea.commande.distance"].create({
            "pharmacie_id": donnees["pharmacie"], "partner_id": patiente.id, "mode_remise": "retrait",
            "demande": "Essai parallèle (réserve)"})
        commande.action_preparer()
        commande.chantrea_caisse_prete([{"product_id": produit.id, "qty": MIS_DE_COTE, "price_unit": 1.0,
                                         "lot": lot_res.name}], donnees["config"])
        env.cr.commit()
        print("ARRET ok", commande.name, "prête,", MIS_DE_COTE, "mis de côté")
