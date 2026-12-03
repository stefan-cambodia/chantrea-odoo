# Démo pharmacie, lot 8 (réceptions, retours, destructions), à lancer après l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --receptions
# - fournisseur sur chaque médicament (bouton « Order » de l'écran Replenishment) ;
# - lots périmés mis en quarantaine, détruits à Phnom Penh par un procès-verbal validé ;
# - à Angkor, lot à péremption courte préparé en retour au fournisseur ;
# - à Phnom Penh, réception d'un achat en attente : un lot normal, un lot à péremption courte
#   (bandeau et bouton « Accept short-dated lots »), et « Scan boxes » à essayer.
from datetime import timedelta

from odoo import fields

Pharmacie = env["chantrea.pharmacie"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
fournisseur = env["res.partner"].search([("name", "=", "MediSupply Cambodia (DEMO)")], limit=1) or \
    env["res.partner"].create({"name": "MediSupply Cambodia (DEMO)", "is_company": True})
modeles = env["product.template"].search([("chantrea_medicament", "=", True), ("name", "ilike", "(DEMO)")])
maintenant = fields.Datetime.now()

# Fournisseur, prix d'achat (coût de la société mère) et délai sur chaque médicament.
for modele in modeles.filtered(lambda m: not m.seller_ids):
    modele.seller_ids = [(0, 0, {"partner_id": fournisseur.id, "price": modele.standard_price, "delay": 7})]

# Sur 18 mois, les lots de départ ont été vendus avant de périmer : quelques boîtes retrouvées en réserve.
def en_stock(pharmacie, dci, nom_lot, jours, quantite):
    produit = modeles.filtered(lambda m: m.chantrea_dci == dci)[:1].product_variant_id
    if env["stock.lot"].search_count([("name", "=", nom_lot), ("product_id", "=", produit.id)]):
        return
    lot = env["stock.lot"].create({"name": nom_lot, "product_id": produit.id,
                                   "expiration_date": maintenant + timedelta(days=jours)})
    env["stock.quant"].with_company(pharmacie.company_id).with_context(inventory_mode=True).create({
        "product_id": produit.id, "location_id": pharmacie.warehouse_id.lot_stock_id.id, "lot_id": lot.id,
        "inventory_quantity": quantite}).with_context(inventory_name="Found in the back store").action_apply_inventory()


en_stock(pp, "Amoxicillin", "PNH-AMOX-EXP", -12, 45)
en_stock(pp, "Diazepam", "PNH-DZP-EXP", -30, 12)
en_stock(sr, "Loratadine", "REP-LOR-SHORT", 55, 200)

# Quarantaine des lots périmés des deux pharmacies.
perimes = env["stock.quant"].search([("chantrea_pharmacie_id", "in", (pp | sr).ids), ("location_id.usage", "=", "internal"),
                                     ("quantity", ">", 0), ("expiration_date", "<", maintenant)])
perimes.action_chantrea_quarantaine()

# Phnom Penh : procès-verbal de destruction validé (la semaine dernière, devant une témoin).
destruction = env["chantrea.destruction"].create({
    "pharmacie_id": pp.id, "date": fields.Date.today() - timedelta(days=3), "methode": "incineration",
    "lieu": "Phnom Penh municipal waste incinerator (DEMO)", "temoin": "Sreymom (DEMO cashier)",
    "autorite": "Mr. Sok Chea, Phnom Penh municipal health department (DEMO)",
    "note": "Expired stock found during the monthly check."})
destruction.action_remplir_quarantaine()
if destruction.ligne_ids:
    pharmacienne = env["res.users"].search([("login", "=", "pharmacist@demo.example")], limit=1)
    if pharmacienne:  # validé par la pharmacienne de Phnom Penh, avec ses droits
        destruction = destruction.with_user(pharmacienne).with_context(allowed_company_ids=pharmacienne.company_ids.ids)
    destruction.action_valider()
else:
    destruction.unlink()
    destruction = None

# Angkor : retour au fournisseur d'un lot qui périme dans moins de 90 jours (hors lot de risque de la démo).
court = env["stock.quant"].search([
    ("chantrea_pharmacie_id", "=", sr.id), ("location_id", "=", sr.warehouse_id.lot_stock_id.id), ("quantity", ">", 0),
    ("lot_id.name", "!=", "REP-CHL-SLOW"), ("expiration_date", ">", maintenant),
    ("expiration_date", "<", maintenant + timedelta(days=90))], order="expiration_date", limit=1)
retour = env["stock.picking"].search([("move_line_ids.lot_id", "in", court.lot_id.ids),
                                      ("location_dest_id.usage", "=", "supplier")], limit=1) if court else None
if court and not retour:
    action = court.action_chantrea_retour_fournisseur()
    assistant = env["chantrea.retour.fournisseur"].browse(action["res_id"])
    assistant.write({"partner_id": fournisseur.id, "motif": "short", "note": "Supplier takes back short-dated stock (DEMO)"})
    retour = env["stock.picking"].browse(assistant.action_preparer()["res_id"])

# Phnom Penh : achat reçu, réception en attente de validation (une seule fois).
paracetamol = modeles.filtered(lambda m: m.chantrea_dci == "Paracetamol")[:1].product_variant_id
amoxicilline = modeles.filtered(lambda m: m.chantrea_dci == "Amoxicillin")[:1].product_variant_id
deja = env["stock.move.line"].search([("lot_name", "=", "PNH-AMOX-SHORT")], limit=1).picking_id
achat = deja.purchase_id
if not deja:
    achat = env["purchase.order"].with_company(pp.company_id).create({
        "partner_id": fournisseur.id, "company_id": pp.company_id.id, "picking_type_id": pp.warehouse_id.in_type_id.id,
        "order_line": [(0, 0, {"product_id": p.id, "product_qty": q, "price_unit": p.standard_price})
                       for p, q in ((paracetamol, 2000), (amoxicilline, 600))]})
    achat.button_confirm()
reception = achat.picking_ids[:1]
for mouvement, (nom_lot, jours) in zip(reception.move_ids if not deja else [],
                                      (("PNH-PARA-NEW", 720), ("PNH-AMOX-SHORT", 100))):
    mouvement.move_line_ids.unlink()
    env["stock.move.line"].create({
        "move_id": mouvement.id, "picking_id": reception.id, "product_id": mouvement.product_id.id,
        "product_uom_id": mouvement.product_uom.id, "location_id": mouvement.location_id.id,
        "location_dest_id": mouvement.location_dest_id.id, "quantity": mouvement.product_uom_qty,
        "lot_name": nom_lot, "expiration_date": maintenant + timedelta(days=jours)})
    mouvement.picked = True
env.cr.commit()

print("Lot 8 :", f"destruction {destruction.name} ({destruction.valeur:.2f} $, {len(destruction.ligne_ids)} lot(s))"
      if destruction else "aucun lot périmé à détruire", "—",
      f"retour {retour.name} préparé à Angkor ({court.lot_id.name})" if retour else "aucun retour", "—",
      f"réception {reception.name} en attente à Phnom Penh (lot PNH-AMOX-SHORT à accepter)")
print("Scan à essayer sur cette réception : 01 + GTIN-14 du produit + 17AAMMJJ + 10LOT, par exemple",
      f"01{('0' + paracetamol.barcode) if paracetamol.barcode else '…'}17{(maintenant + timedelta(days=700)):%y%m%d}10PNH-PARA-SCAN")
