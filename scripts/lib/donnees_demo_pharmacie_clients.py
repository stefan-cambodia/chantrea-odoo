# Démo pharmacie, lot 13 (clients pros et fidélité), à lancer après la démo de base :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --clients
# - tarif pro (−10 %) et trois clients pros : une clinique (plafond 500 $, courriel), une ONG (plafond 300 $,
#   facture en retard de plus de 60 jours : la caisse demandera l'accord du pharmacien), un hôtel (tarif seul) ;
# - factures passées des ventes à crédit, une en partie payée, relances lancées (courriels dans Mailpit) ;
# - quatre produits de parapharmacie en stock et un programme de fidélité (hors médicaments).
from datetime import timedelta

from odoo import fields

if env["res.partner"].search_count([("name", "=", "Sen Sok Clinic (DEMO)")]):
    print("Lot 13 : données de démo déjà chargées.")
else:
    aujourdhui = fields.Date.context_today(env["res.partner"])
    usd = env.ref("base.USD")
    tarif = env["product.pricelist"].create({
        "name": "Clinics and NGOs (DEMO)", "chantrea_tarif_pro": True, "company_id": False, "currency_id": usd.id,
        "item_ids": [(0, 0, {"applied_on": "3_global", "compute_price": "percentage", "percent_price": 10})]})
    clinique, ong, hotel = env["res.partner"].create([
        {"name": "Sen Sok Clinic (DEMO)", "is_company": True, "chantrea_client_pro": "clinique",
         "chantrea_tarif_id": tarif.id, "chantrea_plafond_credit": 500, "email": "accounts@sensok-clinic.example",
         "phone": "+855 23 000 001", "city": "Phnom Penh"},
        {"name": "Kampot Health NGO (DEMO)", "is_company": True, "chantrea_client_pro": "ong",
         "chantrea_tarif_id": tarif.id, "chantrea_plafond_credit": 300, "phone": "+855 33 000 002",
         "city": "Kampot"},
        {"name": "Angkor Riverside Hotel (DEMO)", "is_company": True, "chantrea_client_pro": "entreprise",
         "chantrea_tarif_id": tarif.id, "city": "Siem Reap"},
    ])
    # Taux USD/KHR des dates des factures passées (la démo n'en a que depuis le 1er décembre).
    khr = env.ref("base.KHR")
    racine = env["chantrea.pharmacie"].search([], limit=1).company_id.root_id
    for jours in (100, 50):
        env["res.currency.rate"].create({"currency_id": khr.id, "name": aujourdhui - timedelta(days=jours),
                                         "rate": 4100, "company_id": racine.id, "chantrea_source": "gdt"})
    pp = env["chantrea.pharmacie"].search([("code", "=", "PNH")])
    medicaments = env["product.product"].search([("chantrea_medicament", "=", True), ("name", "ilike", "(DEMO)")])
    trente_jours = env.ref("account.account_payment_term_30days", raise_if_not_found=False)

    def facture(client, jours, lignes):
        moves = env["account.move"].with_company(pp.company_id).create({
            "move_type": "out_invoice", "partner_id": client.id, "invoice_date": aujourdhui - timedelta(days=jours),
            "invoice_payment_term_id": trente_jours.id if trente_jours else False,
            "narration": "Credit sales of the month (DEMO)",
            "invoice_line_ids": [(0, 0, {"product_id": produit.id, "quantity": quantite,
                                         "price_unit": produit.lst_price * 0.9, "tax_ids": []})
                                 for produit, quantite in lignes]})
        moves.action_post()
        return moves

    f1 = facture(clinique, 45, [(medicaments[0], 400), (medicaments[1], 200), (medicaments[2], 150)])
    facture(clinique, 15, [(medicaments[0], 300), (medicaments[3], 100)])
    f3 = facture(ong, 95, [(medicaments[1], 600), (medicaments[4], 300)])
    # La clinique a payé la moitié de sa facture la plus ancienne.
    env["account.payment.register"].with_company(pp.company_id).with_context(
        active_model="account.move", active_ids=f1.ids).create({"amount": round(f1.amount_total / 2, 2)})._create_payments()

    # Parapharmacie en stock dans les deux pharmacies, et fidélité hors médicaments.
    para = env["product.template"].create([
        {"name": nom, "list_price": prix, "available_in_pos": True, "is_storable": True, "taxes_id": [(5, 0, 0)]}
        for nom, prix in (("Sunscreen SPF 50 (DEMO)", 6.0), ("Hand sanitizer 250 ml (DEMO)", 2.5),
                          ("Digital thermometer (DEMO)", 4.0), ("Mosquito repellent (DEMO)", 3.5))])
    for pharmacie in env["chantrea.pharmacie"].search([("code", "in", ("PNH", "REP"))]):
        for produit in para.product_variant_ids:
            env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
                "product_id": produit.id, "location_id": pharmacie.warehouse_id.lot_stock_id.id,
                "inventory_quantity": 40}).with_context(inventory_name="DEMO parapharmacy").action_apply_inventory()
    env["loyalty.program"].create({
        "name": "Pharmacy points (DEMO)", "program_type": "loyalty", "trigger": "auto", "applies_on": "both",
        "pos_ok": True, "sale_ok": False, "portal_point_name": "points",
        "rule_ids": [(5, 0, 0), (0, 0, {"reward_point_mode": "money", "reward_point_amount": 1})],
        "reward_ids": [(5, 0, 0), (0, 0, {"reward_type": "discount", "discount": 1, "discount_mode": "per_point",
                                          "discount_applicability": "order", "required_points": 20,
                                          "description": "$1 off per point (parapharmacy)"})]})
    env["res.partner"]._cron_chantrea_relances()
    env.cr.commit()
    for client in (clinique, ong, hotel):
        situation = client.chantrea_situation_credit()
        print(f"Lot 13 : {client.name} — dette {situation['dette']:.2f} $, retard {situation['retard']} jours, "
              f"relance {client.chantrea_relance_niveau}")
    print(f"Lot 13 : {len(para)} produits de parapharmacie, programme « Pharmacy points (DEMO) »")
