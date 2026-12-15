# Base de CHARGE, lot 34 (lot 36, D155), poste local uniquement : ajoute à la base de charge des pharmacies
# (scripts/charge_pharmacie.sh) ce que le lot 34 contrôle, pour le mesurer (scripts/mesures_pharmacie.sh,
# docs/pharmacy/PERFORMANCES.md). Exécuté dans « odoo shell » par
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lot-34
# Un seul processus. Relançable : chaque étape terminée est notée.
#
# - médicaments : âge minimum (10 %), grossesse (15 %, un tiers contre-indiqués), allaitement (10 %) ;
# - interactions : 150 entre noms génériques vendus, 20 entre classes ;
# - patients « (LOAD) » : consentement, date de naissance (85 %), grossesse en cours (5 %), allaitement (3 %) ;
# - commandes à distance : 20 prêtes par pharmacie (1 à 3 lots chacune), stock mis de côté (D150).
import os
import random
from datetime import timedelta

from odoo import fields
from odoo.exceptions import UserError

COMMANDES = int(os.environ.get("CHARGE_COMMANDES_PRETES") or 20)  # commandes prêtes par pharmacie
random.seed(34)

admin = env.ref("base.user_admin")
pharmacies = env["chantrea.pharmacie"].search([], order="id")
if len(pharmacies) < 3:
    raise SystemExit("Base de charge absente : lancer d'abord scripts/charge_pharmacie.sh.")
mere = pharmacies[:1].company_id.root_id
env = env(user=admin, context=dict(env.context, allowed_company_ids=(mere | pharmacies.company_id).ids))
pharmacies = pharmacies.with_env(env)
Parametre = env["ir.config_parameter"]
etapes = set(filter(None, (Parametre.get_param("chantrea.charge_lot34_etapes") or "").split(",")))
aujourd_hui = fields.Date.context_today(admin)


def fait(etape):
    etapes.add(etape)
    Parametre.set_param("chantrea.charge_lot34_etapes", ",".join(sorted(etapes)))
    env.cr.commit()


medicaments = env["product.template"].search([("chantrea_medicament", "=", True)], order="id")
if "medicaments" not in etapes:
    for modele in medicaments:
        valeurs = {}
        if random.random() < 0.10:
            valeurs["chantrea_age_min"] = random.choice([2, 6, 12, 15, 18])
        if random.random() < 0.15:
            valeurs["chantrea_grossesse"] = random.choices(["deconseille", "contre_indique"], weights=[2, 1])[0]
        if random.random() < 0.10:
            valeurs["chantrea_allaitement"] = random.choices(["deconseille", "contre_indique"], weights=[2, 1])[0]
        if valeurs:
            modele.write(valeurs)
    fait("medicaments")
    print(f"Médicaments : {medicaments.filtered('chantrea_age_min').__len__()} avec un âge minimum, "
          f"{len(medicaments.filtered('chantrea_grossesse'))} grossesse, "
          f"{len(medicaments.filtered('chantrea_allaitement'))} allaitement.")

if "interactions" not in etapes:
    # Noms génériques les plus vendus : les interactions servent aux ventes de la base.
    env.cr.execute("""
        SELECT t.chantrea_dci FROM pos_order_line l
          JOIN product_product p ON p.id = l.product_id JOIN product_template t ON t.id = p.product_tmpl_id
         WHERE t.chantrea_medicament AND t.chantrea_dci IS NOT NULL
         GROUP BY t.chantrea_dci ORDER BY count(*) DESC LIMIT 120""")
    dci = [ligne[0] for ligne in env.cr.fetchall()]
    classes = env["chantrea.pharmacie.classe"].search([])
    gravites = ["precaution", "eviter", "contre_indique"]
    paires = set()
    valeurs = []
    while len(valeurs) < 150 and len(dci) > 1:
        a, b = sorted(random.sample(dci, 2))
        if (a, b) in paires:
            continue
        paires.add((a, b))
        valeurs.append({"a_dci": a, "b_dci": b, "gravite": random.choice(gravites),
                        "conseil_en": f"Space the doses of {a} and {b} (LOAD)"})
    for _n in range(20):
        a, b = random.sample(list(classes), 2)
        valeurs.append({"a_classe_id": a.id, "b_classe_id": b.id, "gravite": random.choice(gravites),
                        "conseil_en": "Ask the pharmacist (LOAD)"})
    env["chantrea.interaction"].create(valeurs)
    fait("interactions")
    print(f"{len(valeurs)} interactions.")

patients = env["res.partner"].search([("name", "like", "Patient % (LOAD)")], order="id")
if "patients" not in etapes:
    Patients = patients.sudo()
    Patients.write({"chantrea_consentement_sante": True, "chantrea_consentement_date": aujourd_hui})
    enceintes = allaitantes = 0
    for patient in Patients:
        valeurs = {}
        if random.random() < 0.85:
            age = random.choices([random.randint(0, 11), random.randint(12, 17), random.randint(18, 90)],
                                 weights=[15, 10, 75])[0]
            valeurs["chantrea_date_naissance"] = aujourd_hui - timedelta(days=age * 365 + random.randint(0, 364))
        tirage = random.random()
        if tirage < 0.05:
            valeurs["chantrea_terme_grossesse"] = aujourd_hui + timedelta(days=random.randint(10, 270))
            enceintes += 1
        elif tirage < 0.08:
            valeurs["chantrea_allaitement_jusqu"] = aujourd_hui + timedelta(days=random.randint(20, 180))
            allaitantes += 1
        if valeurs:
            patient.write(valeurs)
    fait("patients")
    print(f"{len(patients)} patients avec consentement, {enceintes} enceintes, {allaitantes} allaitantes.")

if "commandes" not in etapes:
    Commande = env["chantrea.commande.distance"]
    Quant = env["stock.quant"].sudo()
    limite = fields.Datetime.now() + timedelta(days=60)
    preparees = 0
    for pharmacie in pharmacies:
        caisse = pharmacie.config_ids.sorted("id")[:1]
        quants = Quant.search([
            ("location_id", "child_of", pharmacie.warehouse_id.lot_stock_id.id), ("quantity", ">", 20),
            ("lot_id", "!=", False), ("lot_id.expiration_date", ">", limite),
            ("product_id.chantrea_delivrance", "in", ("libre", "conseil"))])
        if not quants or not caisse:
            continue
        candidats = list(patients)
        random.shuffle(candidats)
        for numero in range(COMMANDES):
            patient = candidats[numero % len(candidats)]
            try:
                with env.cr.savepoint():
                    commande = Commande.create({
                        "pharmacie_id": pharmacie.id, "partner_id": patient.id, "mode_remise": "retrait",
                        "demande": f"Ready order {numero} for {patient.name} (LOAD lot 34)"})
                    commande.action_preparer()
                    choisis = random.sample(list(quants), min(len(quants), random.choice([1, 2, 2, 3])))
                    commande.chantrea_caisse_prete([
                        {"product_id": q.product_id.id, "qty": random.choice([1, 2, 5, 10]),
                         "price_unit": q.product_id.lst_price, "lot": q.lot_id.name} for q in choisis], caisse.id)
                    preparees += 1
            except UserError as erreur:
                print(f"  {pharmacie.name}, commande {numero} : {erreur}")
        env.cr.commit()
    fait("commandes")
    print(f"{preparees} commandes prêtes.")

reserves = env["chantrea.stock.reserve"].sudo()
print(f"Lot 34 : {len(patients)} patients, {env['chantrea.interaction'].search_count([])} interactions, "
      f"{reserves.search_count([])} lignes de stock mis de côté "
      f"({sum(reserves.search([]).mapped('quantite')):.0f} unités), "
      f"{env['chantrea.commande.distance'].search_count([('state', '=', 'prete')])} commandes prêtes.")
