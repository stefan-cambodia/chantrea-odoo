# Démo pharmacie, lot 17 (tiers payant), à lancer après la démo de base et l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --tiers
# - deux organismes : un assureur (80 %, plafond annuel 200 $) et la caisse d'entreprise d'un employeur
#   (100 %, 15 $ par vente au plus, vitamines exclues) ;
# - cartes : Sok Dara (assureur), Chan Sopheap et son épouse (employeur), Keo Malis (carte expirée) ;
# - six ventes en tiers payant à la caisse 1 de Phnom Penh, dont une où la caisse a compté trop (signalée) ;
#   session clôturée : les créances sont sur les organismes ;
# - bordereaux préparés, celui de l'assureur envoyé (Mailpit), une vente refusée reprise sur le patient.
import uuid
from datetime import timedelta

from odoo import fields

Tiers = env["chantrea.tiers.payant"]
if Tiers.search_count([("name", "=", "Angkor Health Insurance (DEMO)")]):
    print("Lot 17 : données de démo déjà chargées.")
else:
    aujourdhui = fields.Date.context_today(Tiers)
    pp = env["chantrea.pharmacie"].search([("code", "=", "PNH")])
    # L'administrateur (manager des pharmacies, administrateur de la caisse) ouvre et clôture la caisse.
    admin = env.ref("base.user_admin")
    env = env(user=admin, context=dict(env.context, allowed_company_ids=(admin.company_id | pp.company_id).ids))
    Tiers, pp = Tiers.with_env(env), pp.with_env(env)
    assureur, employeur = env["res.partner"].create([
        {"name": "Angkor Health Insurance (DEMO)", "is_company": True, "email": "claims@angkor-insurance.example",
         "city": "Phnom Penh", "phone": "+855 23 000 017"},
        {"name": "Kampot Garment Co. (DEMO)", "is_company": True, "email": "hr@kampot-garment.example",
         "city": "Kampot"},
    ])
    vitamines = env["chantrea.pharmacie.classe"].search([("code", "=", "A11")], limit=1)
    assurance, fonds = Tiers.create([
        {"name": "Angkor Health Insurance (DEMO)", "type": "assureur", "partner_id": assureur.id, "taux": 80.0,
         "plafond_annuel": 200.0, "delai_paiement": 30,
         "note": "Contract DEMO-AHI-2026. Blue card, member number AHI-xxxx."},
        {"name": "Kampot Garment Workers Fund (DEMO)", "type": "employeur", "partner_id": employeur.id, "taux": 100.0,
         "plafond_vente": 15.0, "plafond_annuel": 100.0, "delai_paiement": 15,
         "classe_exclue_ids": [(6, 0, vitamines.ids)],
         "note": "Employees and their families. Vitamins are not covered."},
    ])
    Patient = env["res.partner"]
    sok = Patient.search([("name", "=", "Sok Dara (DEMO)")], limit=1)
    chan = Patient.search([("name", "=", "Chan Sopheap (DEMO)")], limit=1)
    keo = Patient.search([("name", "=", "Keo Malis (DEMO)")], limit=1)
    epouse = Patient.create({"name": "Chan Sreyneang (DEMO)", "lang": "km_KH", "city": "Phnom Penh",
                             "country_id": env.ref("base.kh").id})
    un_an = aujourdhui + timedelta(days=365)
    Carte = env["chantrea.adhesion"]
    cartes = Carte.create([
        {"partner_id": sok.id, "tiers_id": assurance.id, "numero": "AHI-1001", "date_fin": un_an},
        {"partner_id": chan.id, "tiers_id": fonds.id, "numero": "KGF-2002", "date_fin": un_an},
        {"partner_id": epouse.id, "tiers_id": fonds.id, "numero": "KGF-2002-1", "assure_principal": chan.name,
         "date_fin": un_an},
        {"partner_id": keo.id, "tiers_id": assurance.id, "numero": "AHI-0950",
         "date_fin": aujourdhui - timedelta(days=20)},  # expirée : la caisse ne la propose pas
    ])

    # --- Ventes en tiers payant à la caisse 1 de Phnom Penh -----------------------------------------------
    caisse = pp.config_ids.sorted("id")[:1]
    caisse._chantrea_assurer_tiers_payant()
    caisse.with_company(pp.company_id).open_ui()
    session = caisse.current_session_id
    session.set_opening_control(50.0, None)
    methode = caisse.payment_method_ids.filtered("chantrea_tiers_payant")
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    employe = pp.pharmacien_responsable_id
    medicaments = env["product.product"].search([("chantrea_medicament", "=", True), ("name", "ilike", "(DEMO)")])

    def produit(dci):
        return medicaments.filtered(lambda p: p.chantrea_dci == dci)[:1]

    def lot(article, quantite):
        quants = env["stock.quant"].search([
            ("product_id", "=", article.id), ("location_id", "=", pp.warehouse_id.lot_stock_id.id),
            ("quantity", ">=", quantite), ("lot_id.expiration_date", ">", fields.Datetime.now()),
            ("chantrea_en_quarantaine", "=", False)], order="in_date", limit=1)
        return quants.lot_id

    def vente(patient, carte, articles, en_trop=0.0):
        """Vente envoyée comme par la caisse : la part du tiers calculée par le serveur (+ « en_trop »)."""
        lignes, donnees, groupes = [], [], {}
        devise = caisse.currency_id
        for article, quantite in articles:
            prix = article.lst_price
            taxes = article.taxes_id.filtered(lambda t: t.company_id in pp.company_id.parent_ids)
            calcul = taxes.compute_all(prix, devise, quantite, product=article)
            lignes.append([0, 0, {"uuid": str(uuid.uuid4()), "product_id": article.id, "qty": quantite, "price_unit": prix,
                                  "price_subtotal": calcul["total_excluded"], "price_subtotal_incl": calcul["total_included"],
                                  "tax_ids": [[6, 0, taxes.ids]],
                                  "pack_lot_ids": [[0, 0, {"lot_name": lot(article, quantite).name}]]}])
            donnees.append({"product_id": article.id, "montant": calcul["total_included"], "ordonnance": False})
            groupes[tuple(taxes.ids)] = groupes.get(tuple(taxes.ids), 0.0) + prix * quantite
        # Totaux calculés comme Odoo : la taxe s'applique à la somme hors taxe de chaque groupe de taxes.
        total = taxe = 0.0
        for cle, base in groupes.items():
            calcul = env["account.tax"].browse(cle).compute_all(base, devise, 1.0)
            total += calcul["total_included"]
            taxe += calcul["total_included"] - calcul["total_excluded"]
        total, taxe = devise.round(total), devise.round(taxe)
        part = carte.chantrea_part_tiers(donnees, caisse.id)["montant"] + en_trop
        paiements = [[0, 0, {"payment_method_id": methode.id, "amount": part, "name": fields.Datetime.now()}]]
        if total - part > 0.0001:
            paiements.append([0, 0, {"payment_method_id": especes.id, "amount": round(total - part, 2),
                                     "chantrea_especes_usd": round(total - part, 2), "name": fields.Datetime.now()}])
        commande = {"uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": env.uid,
                    "employee_id": employe.id, "pricelist_id": caisse.pricelist_id.id, "partner_id": patient.id,
                    "date_order": fields.Datetime.to_string(fields.Datetime.now()), "state": "paid",
                    "amount_total": total, "amount_tax": taxe, "amount_paid": total, "amount_return": 0.0,
                    "lines": lignes, "payment_ids": paiements, "chantrea_carte": carte.id,
                    "chantrea_taux": caisse.chantrea_taux_caisse or 4000, "chantrea_mode_rendu": "mixte",
                    "chantrea_rendu_usd": 0.0, "chantrea_rendu_khr": 0.0}
        return env["pos.order"].browse(env["pos.order"].sync_from_ui([commande])["pos.order"][0]["id"])

    carte_sok, carte_chan, carte_epouse = cartes[0], cartes[1], cartes[2]
    ventes = env["pos.order"].concat(*[
        vente(sok, carte_sok, [(produit("Paracetamol"), 20), (produit("Omeprazole"), 14)]),
        vente(sok, carte_sok, [(produit("Losartan"), 30)]),
        vente(chan, carte_chan, [(produit("Ibuprofen"), 20), (produit("Ascorbic acid"), 20)]),  # vitamine C exclue
        vente(epouse, carte_epouse, [(produit("Insulin glargine"), 2)]),  # 24 $ : plafond de 15 $ par vente
        vente(chan, carte_chan, [(produit("Loratadine"), 10)]),
        vente(sok, carte_sok, [(produit("Amoxicillin"), 21)], en_trop=0.4),  # la caisse a compté trop : signalée
    ])
    session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
    session.close_session_from_ui()

    # --- Bordereaux, envoi, refus ------------------------------------------------------------------------------
    bordereaux = env["chantrea.tiers.bordereau"]._preparer(aujourdhui, pp)
    bordereaux.filtered(lambda b: b.tiers_id == assurance).action_envoyer()
    prise = ventes[1].chantrea_prise_ids
    env["chantrea.tiers.refus"].create({
        "prise_ids": [(6, 0, prise.ids)], "type": "patient",
        "motif": "Losartan needs a prior approval under contract DEMO-AHI-2026 (DEMO)"}).action_refuser()
    env.cr.commit()
    print(f"Lot 17 : {assurance.name} et {fonds.name} ; {len(cartes)} cartes (dont une expirée) ;",
          f"{len(ventes)} ventes en tiers payant ({sum(ventes.chantrea_prise_ids.mapped('montant_tiers')):.2f} $),",
          f"{sum(ventes.mapped('chantrea_a_verifier'))} signalée ; bordereaux {', '.join(bordereaux.mapped('name'))},",
          "une vente refusée reprise sur le patient.")
