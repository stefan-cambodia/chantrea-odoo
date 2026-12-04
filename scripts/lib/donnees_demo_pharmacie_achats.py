# Démo pharmacie, lot 15 (achats), à lancer après l'historique des ventes et la démo du lot 8 :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --achats
# - second grossiste « PharmaLink Wholesale (DEMO) » : tarif moins cher sur quatre médicaments, plus cher sur
#   les autres, deux commandes reçues ces deux derniers mois (comparaison des prix fournisseurs) ;
# - achat groupé chez MediSupply reçu par Phnom Penh, réception partielle validée : transfert vers Angkor
#   préparé avec les lots reçus ; un second achat groupé en brouillon (une commande par pharmacie) à essayer ;
# - demande de prix à Phnom Penh avec une ligne au-dessus du prix de vente et une ligne « moins cher ailleurs » ;
# - avoirs : retour d'un lot facturé (avoir attendu, en retard, relance), retour préparé au lot 8 validé.
import math
from datetime import timedelta

from odoo import fields

Pharmacie = env["chantrea.pharmacie"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
pharmacienne = env["res.users"].search([("login", "=", "pharmacist@demo.example")], limit=1)
medisupply = env["res.partner"].search([("name", "=", "MediSupply Cambodia (DEMO)")], limit=1)
modeles = env["product.template"].search([("chantrea_medicament", "=", True), ("name", "ilike", "(DEMO)")])
maintenant = fields.Datetime.now()
aujourd_hui = fields.Date.context_today(modeles)


def produit(dci):
    return modeles.filtered(lambda m: m.chantrea_dci == dci)[:1].product_variant_id


def en_tant_que(utilisateur, enregistrement):
    return enregistrement.with_user(utilisateur).with_context(allowed_company_ids=utilisateur.company_ids.ids)


def recevoir(reception, part=1.0, prefixe="LOT"):
    """Valide la réception avec un lot par ligne (péremption dans deux ans), pour une part de chaque ligne."""
    for mouvement in reception.move_ids:
        quantite = math.floor(mouvement.product_uom_qty * part)
        mouvement.move_line_ids.unlink()
        env["stock.move.line"].create({
            "move_id": mouvement.id, "picking_id": reception.id, "product_id": mouvement.product_id.id,
            "product_uom_id": mouvement.product_uom.id, "location_id": mouvement.location_id.id,
            "location_dest_id": mouvement.location_dest_id.id, "quantity": quantite,
            "lot_name": f"{prefixe}-{mouvement.product_id.default_code or mouvement.product_id.id}-{aujourd_hui:%y%m%d}",
            "expiration_date": maintenant + timedelta(days=720)})
        mouvement.picked = True
    reception.with_context(skip_backorder=True).button_validate()


if env["res.partner"].search_count([("name", "=", "PharmaLink Wholesale (DEMO)")]):
    print("Lot 15 : données de démo déjà chargées.")
else:
    # --- Second grossiste et prix -------------------------------------------------------------------
    pharmalink = env["res.partner"].create({"name": "PharmaLink Wholesale (DEMO)", "is_company": True,
                                            "city": "Phnom Penh", "phone": "+855 23 000 015"})
    moins_chers = {"Paracetamol", "Amoxicillin", "Omeprazole", "Metformin"}
    for modele in modeles.filtered(lambda m: m.chantrea_dci and m.standard_price):
        # Losartan : tarif au-dessus du prix de vente (liste « Low margin medicines »).
        facteur = 0.85 if modele.chantrea_dci in moins_chers else 1.8 if modele.chantrea_dci == "Losartan" else 1.15
        modele.seller_ids = [(0, 0, {"partner_id": pharmalink.id, "price": round(modele.standard_price * facteur, 4),
                                     "delay": 3, "company_id": False})]
    # Deux commandes reçues chez PharmaLink (il y a 50 et 15 jours), au prix de son tarif.
    for jours, pharmacie, dcis in ((50, pp, ("Paracetamol", "Omeprazole")), (15, sr, ("Amoxicillin", "Ibuprofen"))):
        achat = env["purchase.order"].with_company(pharmacie.company_id).create({
            "partner_id": pharmalink.id, "company_id": pharmacie.company_id.id,
            "picking_type_id": pharmacie.warehouse_id.in_type_id.id, "user_id": manager.id,
            "order_line": [(0, 0, {"product_id": produit(d).id, "product_qty": 500}) for d in dcis]})
        achat.button_confirm()
        recevoir(achat.picking_ids, prefixe=f"PL{pharmacie.code}")
        achat.write({"date_approve": maintenant - timedelta(days=jours), "date_order": maintenant - timedelta(days=jours)})

    # --- Demande de prix avec alertes (Phnom Penh, par la pharmacienne) ------------------------------
    artesunate = produit("Artesunate + mefloquine")
    demande = en_tant_que(pharmacienne, env["purchase.order"]).create({
        "partner_id": medisupply.id, "company_id": pp.company_id.id, "picking_type_id": pp.warehouse_id.in_type_id.id,
        "order_line": [(0, 0, {"product_id": artesunate.id, "product_qty": 60}),
                       (0, 0, {"product_id": produit("Paracetamol").id, "product_qty": 2000})]})
    ligne = demande.order_line.filtered(lambda l: l.product_id == artesunate)
    prix = round(artesunate.lst_price * 1.08, 2)  # plus cher que le prix de vente
    ligne.sudo().write({"price_unit": prix, "technical_price_unit": prix})

    # --- Achat groupé chez MediSupply reçu par Phnom Penh ------------------------------------------------
    AchatGroupe = en_tant_que(manager, env["chantrea.achat.groupe"])
    groupe = AchatGroupe.create({"partner_id": medisupply.id, "livraison": "repartie", "pharmacie_reception_id": pp.id,
                                 "pharmacie_ids": [(6, 0, (pp | sr).ids)],
                                 "note": "Monthly grouped order, delivered to Phnom Penh (DEMO)."})
    groupe.action_remplir()
    if not groupe.ligne_ids.filtered(lambda l: l.pharmacie_id == sr):
        groupe.ligne_ids = [(0, 0, {"product_id": produit(d).id, "pharmacie_id": ph.id, "quantite": q})
                            for d, ph, q in (("Loratadine", sr, 300), ("Loratadine", pp, 600),
                                             ("Zinc sulfate", sr, 200), ("Zinc sulfate", pp, 400))
                            if not groupe.ligne_ids.filtered(lambda l, d=d, ph=ph: l.product_id == produit(d)
                                                             and l.pharmacie_id == ph)]
    groupe.action_creer_commandes()
    groupe.prix_acceptes = groupe.alerte_marge
    groupe.action_confirmer_commandes()
    # Livraison incomplète : 80 % de chaque ligne ; le reste arrivera plus tard (réception en attente).
    recevoir(groupe.commande_ids.picking_ids.filtered(lambda p: p.state not in ("done", "cancel")).sudo(), part=0.8,
             prefixe="GP")

    # Second achat groupé, en brouillon : une commande par pharmacie chez PharmaLink.
    brouillon = AchatGroupe.create({"partner_id": pharmalink.id, "livraison": "par_pharmacie",
                                    "pharmacie_ids": [(6, 0, (pp | sr).ids)]})
    brouillon.action_remplir()
    if not brouillon.ligne_ids:  # besoins déjà couverts par l'achat précédent : quelques lignes à essayer
        brouillon.ligne_ids = [(0, 0, {"product_id": produit(d).id, "pharmacie_id": ph.id, "quantite": q})
                               for d, ph, q in (("Paracetamol", pp, 3000), ("Paracetamol", sr, 1000),
                                                ("Amoxicillin", pp, 1000), ("Amoxicillin", sr, 500))]

    # --- Avoirs ----------------------------------------------------------------------------------------
    # Dernière commande MediSupply reçue à Phnom Penh : facturée, puis 40 comprimés abîmés rendus.
    commande = env["purchase.order"].search([("partner_id", "=", medisupply.id), ("company_id", "=", pp.company_id.id),
                                             ("state", "=", "purchase"), ("chantrea_achat_groupe_id", "=", False),
                                             ("picking_ids.state", "=", "done")], order="date_approve desc", limit=1)
    avoir = env["chantrea.avoir.fournisseur"]
    if commande:
        commande.user_id = manager  # acheteur : relancé pour l'avoir
        facture = env["account.move"].browse(commande.with_company(pp.company_id).action_create_invoice()["res_id"])
        facture.write({"invoice_date": aujourd_hui - timedelta(days=40), "ref": "MS-INV-2026-118 (DEMO)"})
        facture.action_post()
        lot = commande.picking_ids.move_line_ids.lot_id[:1]
        quant = env["stock.quant"].search([("lot_id", "=", lot.id), ("location_id", "=", pp.warehouse_id.lot_stock_id.id),
                                           ("quantity", ">=", 40)], limit=1)
        if quant:
            assistant = env["chantrea.retour.fournisseur"].browse(
                en_tant_que(pharmacienne, quant).action_chantrea_retour_fournisseur()["res_id"])
            assistant.write({"motif": "damaged", "note": "Crushed boxes at delivery (DEMO)"})
            assistant.ligne_ids.quantite = 40
            retour = env["stock.picking"].browse(assistant.action_preparer()["res_id"])
            retour.button_validate()
            avoir = env["chantrea.avoir.fournisseur"].search([("picking_id", "=", retour.id)])
            avoir.date = aujourd_hui - timedelta(days=35)  # rendu il y a 35 jours : relance
    # Retour préparé à Angkor au lot 8 : la marchandise est partie.
    retour_angkor = env["stock.picking"].search([("picking_type_id.warehouse_id", "=", sr.warehouse_id.id),
                                                 ("location_dest_id.usage", "=", "supplier"),
                                                 ("state", "=", "assigned")], limit=1)
    if retour_angkor:
        retour_angkor.button_validate()
    env["chantrea.avoir.fournisseur"]._cron_relances()
    env.cr.commit()

    transferts = groupe.transfert_ids.filtered(lambda t: t.picking_type_id.warehouse_id == pp.warehouse_id)
    print(f"Lot 15 : {pharmalink.name} ({len(moins_chers)} médicaments moins chers) ;",
          f"demande {demande.name} à Phnom Penh (marge, moins cher ailleurs) ;",
          f"achat groupé {groupe.name} reçu à 80 %, transfert {', '.join(transferts.mapped('name'))} vers Angkor ;",
          f"brouillon {brouillon.name} ({len(brouillon.ligne_ids)} lignes) ;",
          f"avoirs attendus : {env['chantrea.avoir.fournisseur'].search_count([('state', 'in', ('attendu', 'partiel'))])}.")
