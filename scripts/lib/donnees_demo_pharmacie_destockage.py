# Démo pharmacie, lot 32 (déstockage des lots bientôt périmés), à lancer après la démo des prix (lot 27) :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --destockage
# - trois lots de trop reçus à Phnom Penh, qui périmeront avant d'être vendus : sirop (100 jours, premier palier),
#   crème (75 jours, deuxième palier), vitamine C (50 jours, troisième palier) ;
# - calcul de la nuit (risque, équilibrage, déstockage) : propositions ; le manager valide le sirop et la crème (prix
#   de la crème ajusté à la main), la vitamine C reste à valider ; pastilles à imprimer.
from datetime import timedelta

from odoo import fields

Destockage = env["chantrea.destockage"]
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
pharmacie = env["chantrea.pharmacie"].search([("name", "ilike", "Phnom Penh")], limit=1)
# (produit, lot, jours avant la péremption) ; quantité reçue : ce qui se vendra d'ici là, plus 40 boîtes de trop.
LOTS = (("Dextromethorphan syrup 100 ml (DEMO)", "DEMO-SIROP-100", 100),
        ("Hydrocortisone cream 1 % 15 g (DEMO)", "DEMO-CREME-75", 75),
        ("Vitamin C 500 mg effervescent (DEMO)", "DEMO-VITC-50", 50))

if Destockage.search_count([]):
    print("Lot 32 : déstockage de démo déjà chargé.")
elif not (manager and pharmacie):
    print("Lot 32 : pas de manager ou de pharmacie de démo, rien à faire.")
else:
    maintenant = fields.Datetime.now()
    stock = pharmacie.warehouse_id.lot_stock_id
    Couverture = env["chantrea.couverture.stock"]
    for nom, numero, jours in LOTS:
        produit = env["product.product"].search([("name", "=", nom)], limit=1)
        if not produit:
            continue
        ligne = Couverture.search([("pharmacie_id", "=", pharmacie.id), ("product_id", "=", produit.id)], limit=1)
        quantite = round(ligne.moyenne_jour * jours) + 40
        lot = env["stock.lot"].search([("name", "=", numero), ("product_id", "=", produit.id)], limit=1) or \
            env["stock.lot"].create({"name": numero, "product_id": produit.id,
                                     "company_id": pharmacie.company_id.id,
                                     "expiration_date": maintenant + timedelta(days=jours, hours=12)})
        env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
            "product_id": produit.id, "location_id": stock.id, "lot_id": lot.id, "inventory_quantity": quantite,
        }).action_apply_inventory()
    env.flush_all()
    env["chantrea.risque.peremption"]._chantrea_recalculer()
    env["chantrea.equilibrage"]._chantrea_recalculer()
    propositions = Destockage._chantrea_nuit()
    du_manager = propositions.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    a_valider = du_manager.filtered(lambda d: d.lot_nom in ("DEMO-SIROP-100", "DEMO-CREME-75"))
    creme = a_valider.filtered(lambda d: d.lot_nom == "DEMO-CREME-75")
    if creme and not creme.sous_le_cout:
        creme.prix_reduit = max(creme.prix_reduit - 0.05, creme.prix_plancher)  # ajusté par le manager
    if a_valider:
        a_valider.action_valider()
    env.cr.commit()
    print(f"Lot 32 : {len(propositions)} déstockage(s) proposé(s), {len(a_valider)} validé(s) "
          f"({', '.join(a_valider.mapped('lot_nom'))}), "
          f"{Destockage.search_count([('state', '=', 'proposee')])} à valider.")
