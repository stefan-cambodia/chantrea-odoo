# Données de DÉMONSTRATION d'une base pharmacie (profil « pharmacie »), poste local uniquement.
# Exécuté par scripts/donnees_demo_pharmacie.sh dans « odoo shell ». Refusé si déjà chargé.
# Deux pharmacies (Phnom Penh : 2 caisses, Siem Reap : 1 caisse), trois utilisateurs, une vingtaine
# de médicaments réalistes avec plusieurs lots, dont un lot PÉRIMÉ et un lot qui périme dans 20 jours.
# Noms marqués « DEMO » ; numéros de licence, de visa et codes-barres visiblement fictifs.
import os
from datetime import datetime, time, timedelta

from odoo import fields

aujourd_hui = fields.Date.context_today(env.user)
mot_de_passe = os.environ.get("DEMO_CLIENT_PASSWORD")
if not mot_de_passe:
    raise SystemExit("DEMO_CLIENT_PASSWORD manquant (.env.pharmacie) : mot de passe des utilisateurs de démo.")
if env["chantrea.pharmacie"].with_context(active_test=False).search_count([("code", "=", "PNH")]):
    raise SystemExit("Données de démonstration déjà chargées (pharmacie PNH).")

mere = env.company.root_id
# Code-barres EAN-13 fictifs : préfixe 200-299 réservé à un usage interne (jamais un vrai produit).
compteur_ean = iter(range(1, 10_000))


def ean13():
    base = f"200{next(compteur_ean):09d}"
    somme = sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(base))
    return base + str((10 - somme % 10) % 10)


# --- Pharmacies et caisses --------------------------------------------------------------------
pp = env["chantrea.pharmacie"].create({
    "name": "Phnom Penh Central Pharmacy (DEMO)", "nom_km": "ឱសថស្ថានកណ្តាលភ្នំពេញ (សាកល្បង)", "code": "PNH",
    "street": "Street 182 (demo)", "city": "Phnom Penh", "state_id": env.ref("chantrea_kh.state_kh_12").id,
    "country_id": env.ref("base.kh").id, "phone": "+855 00 000 001",
})
sr = env["chantrea.pharmacie"].create({
    "name": "Angkor Pharmacy (DEMO)", "nom_km": "ឱសថស្ថានអង្គរ (សាកល្បង)", "code": "REP",
    "street": "Sivatha Boulevard (demo)", "city": "Siem Reap", "state_id": env.ref("chantrea_kh.state_kh_17").id,
    "country_id": env.ref("base.kh").id, "phone": "+855 00 000 002",
})
branches = pp.company_id | sr.company_id
env.user.company_ids |= branches
caisses = env["pos.config"]
for pharmacie, nombre in ((pp, 2), (sr, 1)):
    for _ in range(nombre):
        # Noms des caisses en anglais (non traduisibles), comme les utilisateurs de démo et les guides.
        caisses |= env["pos.config"].browse(pharmacie.with_context(lang="en_US").action_nouvelle_caisse()["res_id"])
        pharmacie.invalidate_recordset(["nb_caisses"])

# --- Licences ---------------------------------------------------------------------------------
Licence = env["chantrea.pharmacie.licence"]
Licence.create({"pharmacie_id": pp.id, "type_id": env.ref("chantrea_pharmacie.type_licence_pharmacie").id,
                "numero": "DEMO-MOH-0001", "date_emission": aujourd_hui - timedelta(days=400),
                "date_expiration": aujourd_hui + timedelta(days=700)})
Licence.create({"pharmacie_id": sr.id, "type_id": env.ref("chantrea_pharmacie.type_licence_depot_a").id,
                "numero": "DEMO-MOH-0002", "date_emission": aujourd_hui - timedelta(days=1060),
                "date_expiration": aujourd_hui + timedelta(days=40)})  # à renouveler

# --- Utilisateurs et employés ----------------------------------------------------------------
def utilisateur(nom, login, groupe, societes, societe):
    return env["res.users"].with_context(no_reset_password=True).create({
        "name": nom, "login": login, "email": login, "password": mot_de_passe,
        "group_ids": [(6, 0, [env.ref(groupe).id])],
        "company_id": societe.id, "company_ids": [(6, 0, societes.ids)],
        "lang": "en_US", "tz": "Asia/Phnom_Penh",
    })


manager = utilisateur("Manager (DEMO)", "manager@demo.example", "chantrea_pharmacie.groupe_manager",
                      mere | branches, mere)
pharmacien = utilisateur("Sokha Chan (DEMO)", "pharmacist@demo.example", "chantrea_pharmacie.groupe_pharmacien",
                         pp.company_id, pp.company_id)
caissier = utilisateur("Dara Kim (DEMO)", "cashier@demo.example", "chantrea_pharmacie.groupe_assistant",
                       pp.company_id, pp.company_id)
Employe = env["hr.employee"]
sokha = Employe.create({"name": "Sokha Chan (DEMO)", "company_id": pp.company_id.id, "user_id": pharmacien.id,
                        "job_title": "Responsible pharmacist", "chantrea_pharmacien": True,
                        "chantrea_numero_ordre": "DEMO-PH-001", "pin": "1111", "chantrea_code_validation": "111111"})
Employe.create({"name": "Dara Kim (DEMO)", "company_id": pp.company_id.id, "user_id": caissier.id,
                "job_title": "Cashier", "pin": "2222", "chantrea_code_validation": "222222"})
vanna = Employe.create({"name": "Vanna Sok (DEMO)", "company_id": sr.company_id.id, "job_title": "Pharmacist",
                        "chantrea_pharmacien": True, "chantrea_numero_ordre": "DEMO-PH-002", "pin": "3333",
                        "chantrea_code_validation": "333333"})
Employe.create({"name": "Sreymom Ouk (DEMO)", "company_id": sr.company_id.id, "job_title": "Cashier", "pin": "4444",
                "chantrea_code_validation": "444444"})  # code de validation : confirmer une clôture avec écart (R9)
pp.pharmacien_responsable_id = sokha
sr.pharmacien_responsable_id = vanna
# Les pharmaciens clôturent les caisses de leur pharmacie (« Employees with manager access » de la caisse).
for caisse in caisses:
    caisse.advanced_employee_ids |= sokha if caisse.company_id == pp.company_id else vanna

# --- Unités et conditionnements ----------------------------------------------------------------
unite = env.ref("uom.product_uom_unit")


def conditionnement(nom, facteur):
    uom = env["uom.uom"].search([("name", "=", nom), ("relative_uom_id", "=", unite.id)], limit=1)
    return uom or env["uom.uom"].create({"name": nom, "relative_factor": facteur, "relative_uom_id": unite.id})


blister10 = conditionnement("Blister of 10", 10)
boite100 = conditionnement("Box of 100", 100)
boite30 = conditionnement("Box of 30", 30)
boite20 = conditionnement("Box of 20", 20)
paquet10 = conditionnement("Pack of 10 sachets", 10)

# --- Médicaments ---------------------------------------------------------------------------------
fabricant = env["res.partner"].create({"name": "Generic Pharma Manufacturer (DEMO)", "is_company": True})
ref = lambda xmlid: env.ref(f"chantrea_pharmacie.{xmlid}").id  # noqa: E731
pays = {code: env.ref(f"base.{code}").id for code in ("kh", "in", "th", "vn", "fr")}

# nom, DCI, dosage, forme, voie, classe ATC, délivrance (None = selon la classe), prix unitaire $,
# conditionnements, pays, conservation
MEDICAMENTS = [
    ("Paracetamol 500 mg (DEMO)", "Paracetamol", "500 mg", "forme_tablet", "voie_oral", "classe_atc_n02", "libre", 0.05, [blister10, boite100], "kh", "ambiante"),
    ("Ibuprofen 400 mg (DEMO)", "Ibuprofen", "400 mg", "forme_film_coated_tablet", "voie_oral", "classe_atc_m01", "conseil", 0.08, [blister10, boite100], "in", "ambiante"),
    ("Oral rehydration salts (DEMO)", "Oral rehydration salts", "20.5 g", "forme_sachet", "voie_oral", "classe_atc_a07", "libre", 0.30, [paquet10], "kh", "ambiante"),
    ("Vitamin C 500 mg effervescent (DEMO)", "Ascorbic acid", "500 mg", "forme_effervescent_tablet", "voie_oral", "classe_atc_a11", "libre", 0.15, [boite20], "fr", "moins_25"),
    ("Loratadine 10 mg (DEMO)", "Loratadine", "10 mg", "forme_tablet", "voie_oral", "classe_atc_r06", "libre", 0.10, [blister10, boite30], "th", "ambiante"),
    ("Omeprazole 20 mg (DEMO)", "Omeprazole", "20 mg", "forme_capsule", "voie_oral", "classe_atc_a02", "conseil", 0.12, [blister10, boite30], "in", "ambiante"),
    ("Dextromethorphan syrup 100 ml (DEMO)", "Dextromethorphan", "15 mg/5 ml", "forme_syrup", "voie_oral", "classe_atc_r05", "conseil", 2.50, [], "th", "ambiante"),
    ("Hydrocortisone cream 1 % 15 g (DEMO)", "Hydrocortisone", "1 %", "forme_cream", "voie_topical", "classe_atc_d", "conseil", 1.80, [], "fr", "moins_25"),
    ("Zinc 20 mg dispersible (DEMO)", "Zinc sulfate", "20 mg", "forme_tablet", "voie_oral", "classe_atc_a07", "libre", 0.06, [blister10, boite100], "in", "ambiante"),
    ("Amoxicillin 500 mg (DEMO)", "Amoxicillin", "500 mg", "forme_capsule", "voie_oral", "classe_atc_j01", None, 0.10, [blister10, boite100], "in", "ambiante"),
    ("Azithromycin 250 mg (DEMO)", "Azithromycin", "250 mg", "forme_film_coated_tablet", "voie_oral", "classe_atc_j01", None, 0.45, [boite30], "in", "ambiante"),
    ("Ciprofloxacin 500 mg (DEMO)", "Ciprofloxacin", "500 mg", "forme_film_coated_tablet", "voie_oral", "classe_atc_j01", None, 0.20, [blister10, boite100], "vn", "ambiante"),
    ("Metronidazole 250 mg (DEMO)", "Metronidazole", "250 mg", "forme_tablet", "voie_oral", "classe_atc_p01", "ordonnance", 0.04, [blister10, boite100], "kh", "ambiante"),
    ("Chloramphenicol eye drops 0.5 % (DEMO)", "Chloramphenicol", "0.5 %", "forme_eye_drops", "voie_ophthalmic", "classe_atc_s", "ordonnance", 1.20, [], "vn", "froid"),
    ("Metformin 500 mg (DEMO)", "Metformin", "500 mg", "forme_film_coated_tablet", "voie_oral", "classe_atc_a10", "ordonnance", 0.05, [blister10, boite100], "in", "ambiante"),
    ("Insulin glargine 100 IU/ml pen (DEMO)", "Insulin glargine", "100 IU/ml", "forme_injection", "voie_subcutaneous", "classe_atc_a10", "ordonnance", 12.00, [], "fr", "froid"),
    ("Losartan 50 mg (DEMO)", "Losartan", "50 mg", "forme_film_coated_tablet", "voie_oral", "classe_atc_c09", "ordonnance", 0.09, [blister10, boite30], "in", "ambiante"),
    ("Salbutamol inhaler 100 mcg (DEMO)", "Salbutamol", "100 mcg/dose", "forme_inhaler", "voie_inhalation", "classe_atc_r", "ordonnance", 3.50, [], "fr", "moins_25"),
    ("Artesunate-mefloquine (DEMO)", "Artesunate + mefloquine", "100 mg/220 mg", "forme_tablet", "voie_oral", "classe_atc_p01", "ordonnance", 0.60, [blister10], "kh", "ambiante"),
    ("Diazepam 5 mg (DEMO)", "Diazepam", "5 mg", "forme_tablet", "voie_oral", "classe_atc_n05", "stupefiant", 0.07, [blister10, boite100], "in", "ambiante"),
]
produits = {}
for n, (nom, dci, dosage, forme, voie, classe, delivrance, prix, conds, pays_code, conservation) in enumerate(MEDICAMENTS):
    valeurs = {
        "name": nom, "chantrea_medicament": True, "chantrea_dci": dci, "chantrea_dosage": dosage,
        "chantrea_forme_id": ref(forme), "chantrea_voie_id": ref(voie), "chantrea_classe_id": ref(classe),
        "chantrea_fabricant_id": fabricant.id, "chantrea_pays_origine_id": pays[pays_code],
        "chantrea_conservation": conservation, "list_price": prix, "standard_price": round(prix * 0.6, 3),
        "uom_id": unite.id, "uom_ids": [(6, 0, [c.id for c in conds])], "barcode": ean13(),
        "available_in_pos": True, "default_code": f"MED{n + 1:03d}",
        "chantrea_visa_numero": f"DEMO-VISA-{n + 1:04d}",
        "chantrea_visa_expiration": aujourd_hui + timedelta(days=365 * 2),
    }
    if delivrance:
        valeurs["chantrea_delivrance"] = delivrance
    produit = env["product.template"].create(valeurs)
    for cond in conds:
        env["product.uom"].create({"product_id": produit.product_variant_id.id, "uom_id": cond.id, "barcode": ean13()})
    produits[dci] = produit
# Un médicament sans visa, un au visa expiré (bandeau sur la fiche, contrôle à la caisse au lot 2).
produits["Hydrocortisone"].chantrea_visa_numero = False
produits["Zinc sulfate"].chantrea_visa_expiration = aujourd_hui - timedelta(days=15)

# --- Lots et stock -------------------------------------------------------------------------------
def peremption(jours):
    return datetime.combine(aujourd_hui + timedelta(days=jours), time(12, 0))


def mettre_en_stock(pharmacie, produit, nom_lot, jours, quantite):
    lot = env["stock.lot"].create({"name": nom_lot, "product_id": produit.product_variant_id.id,
                                   "expiration_date": peremption(jours)})
    env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
        "product_id": produit.product_variant_id.id, "location_id": pharmacie.warehouse_id.lot_stock_id.id,
        "lot_id": lot.id, "inventory_quantity": quantite,
    }).action_apply_inventory()


for n, produit in enumerate(produits.values()):
    unitaire = not produit.uom_ids  # flacons, tubes, stylos : moins d'unités
    for pharmacie, decalage in ((pp, 0), (sr, 60)):
        mettre_en_stock(pharmacie, produit, f"{pharmacie.code}-{n + 1:02d}-A", 240 + decalage + 7 * n,
                        20 if unitaire else 300)
        mettre_en_stock(pharmacie, produit, f"{pharmacie.code}-{n + 1:02d}-B", 500 + decalage + 7 * n,
                        30 if unitaire else 500)
# Lot PÉRIMÉ (à mettre en quarantaine) et lot qui périme dans 20 jours, à Phnom Penh.
mettre_en_stock(pp, produits["Paracetamol"], "PNH-EXPIRED-01", -10, 200)
mettre_en_stock(pp, produits["Amoxicillin"], "PNH-SOON-01", 20, 150)

# --- Registres (chantrea_pharmacie_registres) --------------------------------------------------
if "chantrea.registre.stupefiant" in env:
    sr.approvisionnee_par_ids = pp  # Siem Reap peut demander du stock à Phnom Penh
    env["chantrea.pharmacie"]._cron_peremptions()  # rappels de péremption du jour

# --- KHQR par pharmacie (identifiants Bakong FICTIFS : aucun paiement réel) et patiente ----------
for pharmacie, bakong in ((pp, "pnh_demo@demo"), (sr, "rep_demo@demo")):
    pharmacie.chantrea_bakong_id = bakong
    pharmacie.action_configurer_khqr()
patiente = env["res.partner"].create({
    "name": "Sophea Chan (DEMO patient)", "phone": "+855 00 000 003", "lang": "km_KH",
    "chantrea_consentement_sante": True, "chantrea_consentement_date": aujourd_hui,
    "chantrea_allergie_classe_ids": [(6, 0, [env.ref("chantrea_pharmacie.classe_atc_j01").id])],
    "chantrea_notes_sante": "Allergic reaction to amoxicillin in 2024 (DEMO).",
})

env.cr.commit()
print(f"Pharmacies : {pp.name} ({len(pp.config_ids)} caisses), {sr.name} ({len(sr.config_ids)} caisse)")
print(f"Utilisateurs : {manager.login}, {pharmacien.login}, {caissier.login} (mot de passe : DEMO_CLIENT_PASSWORD)")
print("PIN à la caisse : Sokha 1111 (pharmacien PNH), Dara 2222, Vanna 3333 (pharmacien REP), Sreymom 4444")
print("Codes de validation (serveur) : Sokha 111111, Vanna 333333 ; caissiers Dara 222222, Sreymom 444444 (clôture)")
print(f"Patiente allergique aux antibactériens (J01) : {patiente.name} ; KHQR fictif sur les 3 caisses")
print(f"Médicaments : {len(produits)} ; lots : {env['stock.lot'].search_count([])}, dont PNH-EXPIRED-01 (périmé) "
      "et PNH-SOON-01 (20 jours)")
