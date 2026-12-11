# Démo pharmacie, lot 26 (équilibrage du stock entre pharmacies), à lancer après l'historique des ventes et la démo
# des achats (lot 15) :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --equilibrage
# - les deux pharmacies se réapprovisionnent l'une l'autre (« Resupplied by » dans les deux sens) ;
# - calcul du matin : lots d'Angkor qui périmeraient, proposés à Phnom Penh (à valider par le manager) ;
# - avant un achat : demande de prix d'Angkor remplacée par un transfert depuis Phnom Penh (« Transfer instead »
#   par le manager), envoyé et reçu : achat évité sur le tableau de bord ;
# - la demande de prix de Phnom Penh du lot 15 signale ce qu'Angkor peut envoyer (colonne « Another pharmacy »).
Pharmacie = env["chantrea.pharmacie"]
Equilibrage = env["chantrea.equilibrage"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
medisupply = env["res.partner"].search([("name", "=", "MediSupply Cambodia (DEMO)")], limit=1)


def faire(transferts):
    """Sortie chez la source, puis réception chez la destination."""
    for picking in transferts.sorted(lambda p: p.picking_type_id.code != "outgoing"):
        picking = picking.with_context(allowed_company_ids=picking.company_id.ids)
        picking.action_assign()
        picking.move_ids.picked = True
        picking.with_context(skip_backorder=True).button_validate()


if Equilibrage.search_count([]):
    print("Lot 26 : équilibrage de démo déjà chargé.")
elif not (pp and sr and manager and medisupply):
    print("Lot 26 : pharmacies, manager ou grossiste de démo introuvables, rien à faire.")
else:
    pp.approvisionnee_par_ids |= sr
    sr.approvisionnee_par_ids |= pp
    # Avant un achat : Angkor demande à MediSupply un médicament que Phnom Penh a en trop.
    situation = Equilibrage._chantrea_situation(pp)
    excedents = Equilibrage._chantrea_excedents(situation, {pp: Equilibrage._chantrea_reglages(pp)})
    produit, excedent = max(((p, q) for (_s, p), q in excedents.items() if p.standard_price > 0),
                            key=lambda e: e[1] * e[0].with_company(pp.company_id).standard_price)
    du_manager = env["purchase.order"].with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    demande = du_manager.create({
        "partner_id": medisupply.id, "company_id": sr.company_id.id, "picking_type_id": sr.warehouse_id.in_type_id.id,
        "order_line": [(0, 0, {"product_id": produit.id, "product_qty": min(excedent, 200)})]})
    action = demande.action_chantrea_transferer()
    transfert = Equilibrage.browse(action["domain"][0][2])
    faire(transfert.picking_ids)
    # Calcul du matin (après le transfert : ce qui est parti n'est plus en trop).
    propositions = Equilibrage._chantrea_recalculer()
    env.cr.commit()
    print(f"Lot 26 : {transfert.name} ({produit.name}, {transfert.ligne_ids.quantite_recue:g}) reçu par Angkor au lieu "
          f"d'un achat ({transfert.achat_evite:.2f} $ évités) ; {len(propositions)} proposition(s) à valider : "
          + ", ".join(f"{p.name} {p.source_id.code}→{p.destination_id.code} {p.valeur:.2f} $" for p in propositions))
