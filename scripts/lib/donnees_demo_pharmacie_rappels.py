# Démo pharmacie, lot 10 (rappels de lots, effets indésirables), à lancer après l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --rappels
# - rappel clos d'un lot d'ibuprofène (rendu au fournisseur) ;
# - rappel en cours de deux lots d'amoxicilline (un par pharmacie) : stock en quarantaine, ventes et
#   patients à prévenir (une partie déjà prévenue), retour préparé à Phnom Penh, Angkor encore à faire ;
# - déclarations d'effets indésirables, dont deux sur le même lot d'azithromycine, et un rappel en
#   brouillon préparé depuis l'une d'elles.
from datetime import timedelta

from odoo import fields

Pharmacie = env["chantrea.pharmacie"]
Rappel = env["chantrea.rappel"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
Utilisateur = env["res.users"]
pharmacienne = Utilisateur.search([("login", "=", "pharmacist@demo.example")], limit=1)
manager = Utilisateur.search([("login", "=", "manager@demo.example")], limit=1)
fournisseur = env["res.partner"].search([("name", "=", "MediSupply Cambodia (DEMO)")], limit=1)
aujourd_hui = fields.Date.today()
NOTE = "DEMO recall"


def en_tant_que(utilisateur, enregistrements):
    return enregistrements.with_user(utilisateur).with_context(allowed_company_ids=utilisateur.company_ids.ids)


def medicament(dci):
    return env["product.template"].search([("chantrea_dci", "=", dci), ("name", "ilike", "(DEMO)")],
                                          limit=1).product_variant_id


def lot_vendu(produit, pharmacie):
    """Lot du médicament encore en stock dans la pharmacie, le plus vendu ces 60 derniers jours."""
    en_stock = env["stock.quant"].search([
        ("product_id", "=", produit.id), ("chantrea_pharmacie_id", "=", pharmacie.id),
        ("location_id", "child_of", pharmacie.warehouse_id.lot_stock_id.id), ("quantity", ">", 0)]).lot_id
    ventes = env["pos.pack.operation.lot"].search([
        ("lot_name", "in", en_stock.mapped("name")), ("pos_order_line_id.product_id", "=", produit.id),
        ("pos_order_line_id.order_id.date_order", ">", fields.Datetime.now() - timedelta(days=60))])
    noms = ventes.mapped("lot_name")
    return max(en_stock, key=lambda lot: noms.count(lot.name)) if en_stock else en_stock


if Rappel.search_count([("note", "=", NOTE)]):
    print("Lot 10 : rappels de démo déjà chargés.")
else:
    # 1. Rappel clos : un lot d'ibuprofène rendu au fournisseur le mois dernier.
    ibuprofene = medicament("Ibuprofen")
    lot = lot_vendu(ibuprofene, sr)
    clos = Rappel.create({
        "product_id": ibuprofene.id, "lot_ids": [(6, 0, lot.ids)], "source": "supplier", "note": NOTE,
        "reference": "MSC-QA-2026-017", "date_avis": aujourd_hui - timedelta(days=24), "partner_id": fournisseur.id,
        "motif": "Tablets found broken in sealed blisters (packaging defect)."})
    en_tant_que(manager, clos).action_lancer()
    en_tant_que(manager, clos).action_preparer_retours()
    for retour in clos.retour_ids:
        retour.button_validate()
    for vente in clos.vente_ids.filtered("identifie"):
        vente.write({"prevenu": True, "note": "Phoned; box brought back"})
    en_tant_que(manager, clos).action_clore()

    # 2. Rappel en cours : deux lots d'amoxicilline (fabricant, avis du Ministère).
    amoxicilline = medicament("Amoxicillin")
    lots = lot_vendu(amoxicilline, pp) | lot_vendu(amoxicilline, sr)
    en_cours = en_tant_que(pharmacienne, Rappel).create({
        "product_id": amoxicilline.id, "lot_ids": [(6, 0, lots.ids)], "source": "ministry", "note": NOTE,
        "reference": "MoH/DDF/2026/0451", "date_avis": aujourd_hui - timedelta(days=1),
        "partner_id": fournisseur.id,
        "motif": "Dissolution test out of specification: the capsules may not release the full dose."})
    en_tant_que(manager, en_cours).action_lancer()
    # La pharmacienne de Phnom Penh a appelé une partie de ses patients et préparé le retour.
    a_appeler = en_cours.vente_ids.filtered(lambda v: v.identifie and v.pharmacie_id == pp).sorted("date")
    for vente in a_appeler[: len(a_appeler) // 2]:
        en_tant_que(pharmacienne, vente).write({"prevenu": True, "note": "Phoned; will bring the capsules back"})
    en_tant_que(pharmacienne, en_cours).action_preparer_retours()

    # 3. Effets indésirables : deux sur le même lot d'azithromycine (rappel préparé), un sur l'amoxicilline.
    azithromycine = medicament("Azithromycin")
    lot_azi = lot_vendu(azithromycine, pp)
    Effet = en_tant_que(pharmacienne, env["chantrea.effet.indesirable"])
    effets = Effet.create([{
        "pharmacie_id": pp.id, "patient_nom": "K. S.", "patient_age": 42, "patient_sexe": "female",
        "product_id": azithromycine.id, "lot_id": lot_azi.id, "posologie": "500 mg once a day, 3 days",
        "date_debut_traitement": aujourd_hui - timedelta(days=9), "date_effet": aujourd_hui - timedelta(days=8),
        "description": "Palpitations and dizziness on the second day; seen at Calmette hospital.",
        "gravite": "hospital", "evolution": "recovered", "mesures": "Medicine stopped, sent to the doctor.",
        "date_declaration": aujourd_hui - timedelta(days=7),
    }, {
        "pharmacie_id": pp.id, "patient_nom": "P. V.", "patient_age": 67, "patient_sexe": "male",
        "product_id": azithromycine.id, "lot_id": lot_azi.id, "posologie": "500 mg once a day",
        "date_effet": aujourd_hui - timedelta(days=2),
        "description": "Fainted at home after the first tablet; irregular heartbeat at the clinic.",
        "gravite": "life", "evolution": "recovering", "mesures": "Medicine stopped.",
        "autres_medicaments": "Amlodipine 5 mg", "date_declaration": aujourd_hui - timedelta(days=1),
    }, {
        "pharmacie_id": pp.id, "patient_nom": "C. D.", "patient_age": 8, "patient_sexe": "male",
        "patient_poids": 24, "product_id": amoxicilline.id, "lot_id": lots[:1].id,
        "posologie": "250 mg three times a day", "date_effet": aujourd_hui - timedelta(days=20),
        "description": "Itchy rash on the arms on day 3.", "gravite": "non_serious", "evolution": "recovered",
        "mesures": "Changed to another antibiotic by the doctor.", "date_declaration": aujourd_hui - timedelta(days=19),
        "date_envoi": aujourd_hui - timedelta(days=18), "reference_autorite": "DDF-PV-2026-0388",
    }])
    effets[2].action_envoye()
    brouillon = en_tant_que(pharmacienne, effets[1]).action_preparer_rappel()
    Rappel.browse(brouillon["res_id"]).note = NOTE
    env.cr.commit()

    print(f"Lot 10 : rappel {clos.name} clos (ibuprofène, {clos.lot_ids.name}) — rappel {en_cours.name} en cours "
          f"(amoxicilline {', '.join(lots.mapped('name'))} : {en_cours.quantite_trouvee:g} en quarantaine, "
          f"{en_cours.nb_ventes} ventes, {en_cours.nb_a_prevenir} patients à prévenir, retour "
          f"{', '.join(en_cours.retour_ids.mapped('name'))}) — déclarations {', '.join(effets.mapped('name'))}, "
          f"rappel en brouillon depuis {effets[1].name}")
