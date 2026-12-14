# Démo pharmacie, lot 12 (conseil au comptoir), à lancer après la démo de base :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --conseil
# Exemples de DÉMONSTRATION, pas des conseils cliniques (D66) : posologies habituelles, contre-indications
# et deux interactions marquées « DEMO », un paracétamol générique en stock à Phnom Penh (équivalents).
from datetime import timedelta

from odoo import fields

Produit = env["product.template"]


def medicament(dci):
    return Produit.search([("chantrea_dci", "=", dci), ("name", "ilike", "(DEMO)")], limit=1)


if env["chantrea.interaction"].search_count([("conseil_en", "ilike", "DEMO example")]):
    print("Lot 12 : données de démo déjà chargées.")
else:
    note = "DEMO dosage"
    posologies = {
        "Paracetamol": {"chantrea_poso_quantite": 1, "chantrea_poso_unite": "tablet", "chantrea_poso_matin": True,
                        "chantrea_poso_midi": True, "chantrea_poso_soir": True, "chantrea_poso_repas": "apres",
                        "chantrea_poso_duree": 3},
        "Amoxicillin": {"chantrea_poso_quantite": 1, "chantrea_poso_unite": "capsule", "chantrea_poso_matin": True,
                        "chantrea_poso_midi": True, "chantrea_poso_soir": True, "chantrea_poso_duree": 7},
        "Dextromethorphan": {"chantrea_poso_quantite": 5, "chantrea_poso_unite": "ml", "chantrea_poso_matin": True,
                             "chantrea_poso_soir": True, "chantrea_poso_duree": 5},
        "Omeprazole": {"chantrea_poso_quantite": 1, "chantrea_poso_unite": "capsule", "chantrea_poso_matin": True,
                       "chantrea_poso_repas": "avant", "chantrea_poso_duree": 14},
        "Loratadine": {"chantrea_poso_quantite": 1, "chantrea_poso_unite": "tablet", "chantrea_poso_coucher": True},
    }
    for dci, valeurs in posologies.items():
        medicament(dci).write({**valeurs, "chantrea_poso_note": note})
    medicament("Ibuprofen").write({"chantrea_age_min": 12, "chantrea_grossesse": "deconseille"})
    medicament("Diazepam").write({"chantrea_age_min": 18, "chantrea_grossesse": "contre_indique",
                                  "chantrea_allaitement": "contre_indique"})
    env["chantrea.interaction"].create([{
        "a_dci": "Ibuprofen", "b_dci": "Losartan", "gravite": "eviter",
        "conseil_en": "DEMO example, not clinical advice: check with the pharmacist",
        "conseil_km": "ឧទាហរណ៍សាកល្បង មិនមែនជាដំបូន្មានវេជ្ជសាស្ត្រទេ",
    }, {
        "a_dci": "Diazepam", "b_dci": "Loratadine", "gravite": "precaution",
        "conseil_en": "DEMO example, not clinical advice: drowsiness",
        "conseil_km": "ឧទាហរណ៍សាកល្បង មិនមែនជាដំបូន្មានវេជ្ជសាស្ត្រទេ",
    }])
    # Équivalent générique du paracétamol, en stock à Phnom Penh seulement.
    paracetamol = medicament("Paracetamol")
    generique = paracetamol.copy({"name": "Paracetamol 500 mg generic (DEMO)", "list_price": 0.03,
                                  "barcode": False, "default_code": False}).product_variant_id
    pp = env["chantrea.pharmacie"].search([("code", "=", "PNH")])
    lot = env["stock.lot"].create({"name": "PNH-PARA-GEN-1", "product_id": generique.id,
                                   "expiration_date": fields.Datetime.now() + timedelta(days=500)})
    env["stock.quant"].with_company(pp.company_id).with_context(inventory_mode=True).create({
        "product_id": generique.id, "location_id": pp.warehouse_id.lot_stock_id.id, "lot_id": lot.id,
        "inventory_quantity": 300}).with_context(inventory_name="DEMO generic").action_apply_inventory()
    env.cr.commit()
    print(f"Lot 12 : posologies habituelles sur {len(posologies)} médicaments, 2 contre-indications, 2 interactions "
          f"DEMO, équivalent {generique.display_name} (300 en stock à Phnom Penh)")

# Lot 34 (D151) : âge, grossesse et allaitement sur la fiche des patientes de démo (consentement donné).
Partenaires = env["res.partner"]
if "chantrea_date_naissance" in Partenaires and not Partenaires.search_count([("name", "=", "Bopha Sok (DEMO patient)")]):
    aujourd_hui = fields.Date.context_today(Partenaires)
    Partenaires.search([("name", "=", "Sophea Chan (DEMO patient)")]).write(
        {"chantrea_date_naissance": aujourd_hui.replace(year=aujourd_hui.year - 34)})
    bopha = Partenaires.create({
        "name": "Bopha Sok (DEMO patient)", "phone": "+855 00 000 004", "lang": "km_KH",
        "chantrea_consentement_sante": True, "chantrea_consentement_date": aujourd_hui,
        "chantrea_date_naissance": aujourd_hui.replace(year=aujourd_hui.year - 27),
        "chantrea_terme_grossesse": aujourd_hui + timedelta(days=120),
    })
    env.cr.commit()
    print(f"Lot 34 : {bopha.name} enceinte (terme dans 120 jours) ; ibuprofène déconseillé, diazépam contre-indiqué "
          "(code du pharmacien) ; un patient sans âge connu fait demander sa date de naissance à la caisse")
