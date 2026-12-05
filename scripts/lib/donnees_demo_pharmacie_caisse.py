# Démo pharmacie, lot 11 (contrôle de caisse), à lancer après l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --caisse
# Sur les 45 derniers jours (les ventes de l'historique ne changent pas de montant) :
# - clôtures comptées en dollars et en riels, quelques écarts et leur motif, responsable de session ;
# - dépôts en banque chaque semaine ; ceux de la dernière semaine restent à faire (rappel) ;
# - paiements KHQR vérifiés par Bakong, confirmés à la main, quelques-uns introuvables (signalés) ;
# - remises : sous le plafond, approuvées par un pharmacien, et trois sans accord (signalées) ;
# - lignes effacées avant le paiement, journalisées.
import json
import random
from datetime import timedelta

from odoo import fields
from odoo.addons.chantrea_pharmacie_pos.models.hr_employee import jeton_validation

hasard = random.Random(11)
Pharmacie = env["chantrea.pharmacie"]
pharmacies = Pharmacie.search([("code", "in", ("PNH", "REP"))])
pharmacienne = env["res.users"].search([("login", "=", "pharmacist@demo.example")], limit=1)
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
maintenant = fields.Datetime.now()
depuis = maintenant - timedelta(days=45)
MOTIFS = ["Change given twice to a customer", "Note found under the drawer the next morning",
          "Riels counted twice", "Customer paid by KHQR, recorded as cash"]

if env["chantrea.depot.banque"].search_count([("note", "=", "DEMO deposit")]):
    print("Lot 11 : données de démo déjà chargées.")
else:
    racine = pharmacies[:1].company_id.root_id
    racine.write({"chantrea_depots_depuis": depuis.date(), "chantrea_depot_seuil": 500})
    nb_ecarts = 0
    for pharmacie in pharmacies:
        sessions = env["pos.session"].search([
            ("config_id.chantrea_pharmacie_id", "=", pharmacie.id), ("state", "=", "closed"),
            ("stop_at", ">=", depuis)], order="stop_at")
        employes = sessions.order_ids.employee_id
        for session in sessions:
            riels = session._chantrea_riels_du_tiroir()
            attendu_usd = session.currency_id.round(session.cash_register_balance_start + riels["dollars_session"])
            attendu_khr = int(round(riels["net"]))
            ecart_usd, ecart_khr = 0.0, 0
            if hasard.random() < 0.15:
                if hasard.random() < 0.5:
                    ecart_usd = -float(hasard.randint(1, 5))
                else:
                    ecart_khr = -hasard.choice((2000, 4000, 10000, 20000))
            taux = session.config_id.chantrea_taux_caisse or 4100
            valeur = round(ecart_usd + ecart_khr / taux, 2)
            signale = abs(valeur) > session.config_id.chantrea_ecart_signale
            responsable = session.order_ids.employee_id[:1] or employes[:1]
            session.write({
                "chantrea_fond_usd": session.cash_register_balance_start, "chantrea_fond_khr": 0,
                "chantrea_fond_taux": taux, "chantrea_comptage_fait": True,
                "chantrea_attendu_usd": attendu_usd, "chantrea_attendu_khr": attendu_khr,
                "chantrea_compte_usd": attendu_usd + ecart_usd, "chantrea_compte_khr": attendu_khr + ecart_khr,
                "chantrea_ecart_usd": ecart_usd, "chantrea_ecart_khr": ecart_khr, "chantrea_ecart_valeur": valeur,
                "chantrea_ecart_absolu": abs(valeur), "chantrea_ecart_signale": signale,
                "chantrea_responsable_id": responsable.id,
                "closing_notes": hasard.choice(MOTIFS) if signale else session.closing_notes,
            })
            nb_ecarts += bool(valeur)
        # Dépôts du lundi, sauf la dernière semaine.
        Depot = env["chantrea.depot.banque"]
        jour = depuis.date() + timedelta(days=(7 - depuis.weekday()) % 7)
        while jour < fields.Date.today() - timedelta(days=6):
            semaine = sessions.filtered(lambda s: jour - timedelta(days=7) <= s.stop_at.date() < jour)
            usd = sum(s.chantrea_compte_usd - s.chantrea_fond_usd for s in semaine)
            khr = sum(s.chantrea_compte_khr - s.chantrea_fond_khr for s in semaine)
            if usd > 0 or khr > 0:
                depot = Depot.create({
                    "pharmacie_id": pharmacie.id, "date": jour, "montant_usd": max(usd, 0), "montant_khr": max(khr, 0),
                    "banque": "ABA Bank (DEMO)", "reference": f"ABA-{pharmacie.code}-{jour:%y%m%d}",
                    "depose_par_id": (pharmacienne if pharmacie.code == "PNH" else manager).id, "note": "DEMO deposit"})
                depot.action_valider()
            jour += timedelta(days=7)

    # KHQR : vérifiés par Bakong pour la plupart, quelques-uns confirmés à la main, trois introuvables.
    paiements = env["pos.payment"].search([
        ("pos_order_id.config_id.chantrea_pharmacie_id", "in", pharmacies.ids), ("payment_date", ">=", depuis),
        ("payment_method_id.payment_method_type", "=", "qr_code"), ("is_change", "=", False)], order="payment_date")
    for paiement in paiements:
        manuel = hasard.random() < 0.12
        paiement.write({
            "chantrea_khqr_md5": "%032x" % hasard.getrandbits(128),
            "chantrea_khqr_etat": "manuel" if manuel else "bakong",
            "transaction_id": False if manuel else "%064x" % hasard.getrandbits(256),
            "chantrea_khqr_payeur": False if manuel else hasard.choice(("sokha@aba", "dara@acleda", "vanna@wing")),
        })
    introuvables = paiements.filtered(lambda p: p.chantrea_khqr_etat == "manuel")[-3:]
    introuvables.write({"chantrea_khqr_etat": "introuvable", "chantrea_khqr_verifie_le": maintenant})
    introuvables._chantrea_signaler_khqr()

    # Remises : le total de la ligne ne change pas (prix d'avant remise recalculé).
    commandes = env["pos.order"].search([
        ("config_id.chantrea_pharmacie_id", "in", pharmacies.ids), ("date_order", ">=", depuis),
        ("state", "in", ("paid", "done", "invoiced")), ("amount_total", ">", 0)])
    choisies = commandes.sorted(lambda c: hasard.random())[:60]
    pharmaciens = env["hr.employee"].search([("chantrea_pharmacien", "=", True)])
    sans_accord = env["pos.order"]
    for numero, commande in enumerate(choisies[:40]):
        ligne = commande.lines.filtered(lambda l: l.qty > 0)[:1]
        if not ligne:
            continue
        remise = 5.0 if numero < 25 else hasard.choice((15.0, 20.0))
        ligne.write({"discount": remise, "price_unit": ligne.price_unit / (1 - remise / 100)})
        if remise > 10:
            if numero < 37:
                pharmacien = pharmaciens.filtered(lambda e: e.company_id == commande.company_id)[:1]
                # Jeton signé par le serveur, comme quand la caisse a vérifié le code du pharmacien (D43).
                plafond = f"{remise:.2f}|0.00"
                commande.write({
                    "chantrea_accord_employe_id": pharmacien.id,
                    "chantrea_accord_motif": hasard.choice(("Regular customer", "Damaged box", "Staff purchase")),
                    "chantrea_accord_plafond": plafond,
                    "chantrea_accord_jeton": jeton_validation(env, commande.uuid, pharmacien.id, "accord", plafond)})
            else:
                sans_accord |= commande
    for commande in sans_accord:
        commande._chantrea_controler()
    # Lignes saisies puis effacées avant le paiement.
    for commande in choisies[40:]:
        produit = hasard.choice(commande.lines.product_id.ids)
        produit = env["product.product"].browse(produit)
        commande.chantrea_lignes_effacees = json.dumps([{
            "produit": produit.display_name, "qte": hasard.choice((0, 1, 2)), "prix": produit.lst_price,
            "heure": fields.Datetime.to_string(commande.date_order), "employe": commande.employee_id.name or ""}])
    env["chantrea.pharmacie"]._cron_rappel_depots()
    env.cr.commit()

    for pharmacie in pharmacies:
        print(f"Lot 11 : {pharmacie.name} — à déposer {pharmacie.a_deposer_usd:.2f} $ et {pharmacie.a_deposer_khr} ៛")
    print(f"Lot 11 : {nb_ecarts} clôtures avec écart sur 45 jours, {len(paiements)} paiements KHQR "
          f"({len(introuvables)} introuvables), 40 remises dont {len(sans_accord)} sans accord, "
          f"{len(choisies[40:])} ventes avec une ligne effacée")
