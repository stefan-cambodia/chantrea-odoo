# Démo pharmacie, lot 18 (déclarations fiscales), à lancer après la démo de base et l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --fiscal
# - le manager administrateur de la facturation ; numéros de TVA fictifs (« DEMO ») de la société et de la clinique Sen Sok ;
# - le mois dernier : deux factures fournisseur avec TVA (MediSupply) et une facture de TVA à la clinique ;
# - T7001 et WT003 du mois dernier calculées, laissées en brouillon (la validation verrouillerait le mois).
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import Command, fields

Declaration = env["chantrea.declaration.fiscale"]
aujourdhui = fields.Date.context_today(Declaration)
mois_dernier = aujourdhui.replace(day=1) - relativedelta(months=1)
mere = env["chantrea.pharmacie"].search([], limit=1).company_id.root_id
if Declaration.search_count([("company_id", "=", mere.id), ("date_debut", "=", mois_dernier)]):
    print("Lot 18 : données de démo déjà chargées.")
else:
    admin = env.ref("base.user_admin")
    env = env(user=admin, context=dict(env.context, allowed_company_ids=mere.ids))
    Declaration = Declaration.with_env(env)
    # Le manager de la démo tient aussi la comptabilité : il prépare les déclarations.
    manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
    manager.group_ids |= env.ref("account.group_account_manager")
    if not mere.vat:
        mere.partner_id.vat = "K001-900000017"  # fictif
    clinique = env["res.partner"].search([("name", "=", "Sen Sok Clinic (DEMO)")], limit=1)
    clinique.vat = clinique.vat or "K001-900000042"  # fictif
    fournisseur = env["res.partner"].search([("name", "=", "MediSupply Cambodia (DEMO)")], limit=1)
    modele = env["account.chart.template"].with_company(mere)
    tva_achat, tva_vente = modele.ref("l10n_kh_tax_purchase_10_m"), modele.ref("l10n_kh_tax_sale_10_m_t")

    def facture(partenaire, type_, jour, lignes, taxe, reference=""):
        move = env["account.move"].with_company(mere).create({
            "move_type": type_, "partner_id": partenaire.id, "invoice_date": jour, "ref": reference,
            "invoice_line_ids": [Command.create({"name": nom, "quantity": quantite, "price_unit": prix,
                                                 "tax_ids": [Command.set(taxe.ids)]})
                                 for nom, quantite, prix in lignes]})
        move.action_post()
        return move

    factures = [
        facture(fournisseur, "in_invoice", mois_dernier + timedelta(days=4),
                [("Medicines order (DEMO)", 1, 820.0)], tva_achat, "MS-INV-1104"),
        facture(fournisseur, "in_invoice", mois_dernier + timedelta(days=18),
                [("Medicines order (DEMO)", 1, 465.5)], tva_achat, "MS-INV-1118"),
        facture(clinique, "out_invoice", mois_dernier + timedelta(days=20),
                [("Wound dressings, 10 boxes (DEMO)", 10, 12.0), ("Saline 0.9 %, 20 bags (DEMO)", 20, 1.8)],
                tva_vente),
    ]
    declarations = Declaration.create([{"type": "t7001", "mois": mois_dernier},
                                       {"type": "wt003", "mois": mois_dernier}])
    declarations.action_calculer()
    env.cr.commit()
    t7001 = declarations[0]
    a_payer = t7001.ligne_ids.filtered(lambda l: l.code == "KH_T7001_3_2_TA").taxe_khr
    print(f"Lot 18 : {len(factures)} factures ({', '.join(f.name for f in factures)}) ;",
          f"{t7001.name} : TVA à payer {a_payer:,.0f} riels, acompte {t7001.acompte_khr:,.0f} riels ;",
          "T7001 et WT003 en brouillon.")
