"""Plusieurs caisses d'une même pharmacie rejouent leur file en même temps (lot 23, D115).

Lancé par scripts/essai_caisses_paralleles.sh dans `odoo shell`, trois modes (variable MODE) :
  preparer : une pharmacie, trois caisses à session ouverte, un médicament en un seul lot ;
  vendre   : une caisse (CAISSE = 0, 1, 2) envoie ses ventes par paquets, comme après une coupure ;
  verifier : aucune vente perdue ni en double, stock exact.
Lot 33 (D148), si le déstockage est installé : une vente sur quatre vend un second lot en déstockage (remise validée,
arrêtée pendant la coupure) ; ces lignes sont reliées à la remise et la vente est signalée (vendue hors ligne).
Ne touche qu'une copie jetable de la base de test."""
import json
import os
import time
import uuid
from datetime import timedelta

from psycopg2 import OperationalError

from odoo import fields

env = env(user=2, su=True, context=dict(env.context, allowed_company_ids=env["res.company"].search([]).ids))  # l'administrateur (le super-utilisateur du shell ne peut pas ouvrir une session de caisse)
MODE = os.environ["MODE"]
CAISSES = 3
VENTES = int(os.environ.get("VENTES", 40))
PAQUET = 10
STOCK = 10000
FICHIER = "/essai/essai_caisses.json"
DESTOCKAGE = "chantrea.destockage" in env.registry


def produit_et_lot(nom="ESP-LOT"):
    produit = env["product.product"].search([("name", "=", "Essai parallèle")], limit=1)
    return produit, env["stock.lot"].search([("product_id", "=", produit.id), ("name", "=", nom)], limit=1)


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
    sessions = []
    for config in configs:
        config.with_company(pharmacie.company_id).open_ui()
        config.current_session_id.set_opening_control(0, None)
        sessions.append(config.current_session_id.id)
    especes = [c.payment_method_ids.filtered("is_cash_count")[:1].id for c in configs]  # une par caisse
    env.cr.commit()
    json.dump({"pharmacie": pharmacie.id, "sessions": sessions, "especes": especes, "produit": produit.id,
               "pricelist": configs[0].pricelist_id.id}, open(FICHIER, "w"))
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
        total = round(sum(l["price_subtotal_incl"] for l in lignes), 2)
        ventes.append({
            "uuid": str(uuid.uuid4()), "name": f"Essai {caisse}", "session_id": session.id, "user_id": env.uid,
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
    print("VERIFICATION:", "ECHEC " + "; ".join(erreurs) if erreurs else f"ok ({len(commandes)} ventes, stock {stock}"
          + (f", {len(vendues)} lignes en déstockage reliées et signalées" if remise else "") + ")")


elif MODE == "arreter":  # la remise du lot en déstockage est arrêtée pendant la coupure
    remise = destockage()
    if remise:
        remise.write({"state": "arretee", "fin": fields.Datetime.now() - timedelta(minutes=30)})
        env.cr.commit()
        print("ARRET ok", remise.name)
