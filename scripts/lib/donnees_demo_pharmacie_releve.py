# Démo pharmacie, lot 30 (relevé bancaire KHQR, D138), à lancer après l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --releve
# Relevé CSV FICTIF des 7 derniers jours de ventes de la première pharmacie, fabriqué depuis ses paiements KHQR : presque tous
# présents (un sur cinq avec la référence Bakong, les autres quelques minutes plus tard), deux absents, un virement
# d'une clinique sans paiement de caisse ; importé et rapproché par le manager de démo.
import base64
import random
from datetime import timedelta

from odoo import fields
from odoo.addons.chantrea_pharmacie_banque.models.releve import fuseau_de

import pytz

random.seed(30)
Releve = env["chantrea.releve"]
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
pharmacie = env["chantrea.pharmacie"].search([], order="id", limit=1)

if Releve.search_count([]):
    print("Lot 30 : relevé de démo déjà chargé.")
elif not manager or not pharmacie:
    print("Lot 30 : pas de manager ou de pharmacie de démo, rien à faire.")
else:
    methodes = pharmacie._chantrea_methodes_khqr()
    dernier = env["pos.payment"].search([("payment_method_id", "in", methodes.ids)], order="payment_date desc",
                                        limit=1).payment_date or fields.Datetime.now()
    debut = dernier - timedelta(days=7)
    paiements = env["pos.payment"].search([("payment_method_id", "in", methodes.ids), ("payment_date", ">=", debut),
                                           ("is_change", "=", False)], order="payment_date")
    fuseau = fuseau_de(pharmacie)
    absents = set(random.sample(paiements.ids, min(2, len(paiements))))
    lignes = []
    for numero, paiement in enumerate(paiements):
        if paiement.id in absents:
            continue
        montant, devise = paiement._chantrea_montant_banque()
        instant = pytz.utc.localize(paiement.payment_date + timedelta(minutes=random.randint(0, 6))).astimezone(fuseau)
        reference = (paiement.transaction_id or f"{random.getrandbits(64):016x}")[:8].upper() if numero % 5 == 0 \
            else f"FT{random.randint(10**8, 10**9)}"
        if numero % 5 == 0 and not paiement.transaction_id:
            paiement.transaction_id = reference.lower() + f"{random.getrandbits(96):024x}"  # référence Bakong fictive
        lignes.append(f"{instant:%d/%m/%Y %H:%M:%S},{montant:.2f},,{devise.name},{reference},KHQR payment DEMO")
    if lignes:
        derniere = lignes[-1].split(",")[0]
        lignes.append(f"{derniere},120.00,,USD,FT555000111,Transfer from Sokha Clinic DEMO")
    texte = "Date,Credit,Debit,Currency,Reference,Description\n" + "\n".join(sorted(
        lignes, key=lambda l: (l[6:10], l[3:5], l[0:2], l[11:19]))) + "\n"
    du_manager = Releve.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    releve = du_manager.create({
        "pharmacie_id": pharmacie.id, "format_id": env.ref("chantrea_pharmacie_banque.format_type").id,
        "fichier": base64.b64encode(texte.encode()), "nom_fichier": "bakong_demo.csv"})
    releve.action_importer()
    env.cr.commit()
    print(f"Lot 30 : relevé {releve.name} ({pharmacie.name}) : {releve.nb_lignes} ligne(s), {releve.nb_apparies} "
          f"retrouvée(s), {releve.nb_manquants} paiement(s) absent(s), {releve.nb_seules} ligne(s) sans paiement.")
