# Démo pharmacie, lot 19 (commandes à distance), à lancer après la démo de base :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --distance
# - zones de livraison des deux pharmacies, livraison par coursier proposée ;
# - quatre commandes « DEMO » : une reçue avec la photo d'une ordonnance (à vérifier par un pharmacien), une à livrer,
#   une prête (KHQR envoyé si la pharmacie a son compte Bakong), une en livraison (la remise se fait à la caisse).
# Le bot Telegram reste inactif (pas de jeton) : les commandes sont saisies comme par le personnel.
import base64
import io

from PIL import Image, ImageDraw

from odoo import fields

Commande = env["chantrea.commande.distance"]
if Commande.search_count([("demande", "like", "(DEMO)")]):
    print("Lot 19 : données de démo déjà chargées.")
else:
    admin = env.ref("base.user_admin")
    pharmacies = env["chantrea.pharmacie"].search([], order="id")
    env = env(user=admin, context=dict(env.context, allowed_company_ids=(pharmacies.company_id | pharmacies.company_id.root_id).ids))
    Commande = Commande.with_env(env)
    pnh, rep = pharmacies[0].with_env(env), pharmacies[1].with_env(env)
    pnh.company_id.root_id.chantrea_distance_coursier = True
    Zone = env["chantrea.distance.zone"]
    for pharmacie, zones in ((pnh, [("Daun Penh, Chamkar Mon", 1.0), ("Toul Kork, Sen Sok", 1.5), ("Up to 15 km", 3.0)]),
                             (rep, [("Siem Reap town", 1.0), ("Up to 10 km", 2.0)])):
        for sequence, (nom, frais) in enumerate(zones):
            Zone.create({"name": nom, "pharmacie_id": pharmacie.id, "frais": frais, "sequence": sequence})

    def patient(nom, telephone):
        return env["res.partner"].search([("phone", "=", telephone)], limit=1) or env["res.partner"].create(
            {"name": nom, "phone": telephone, "lang": "km_KH" if env["res.lang"].search_count(
                [("code", "=", "km_KH")]) else False})

    def ordonnance():
        image = Image.new("RGB", (620, 820), "white")
        dessin = ImageDraw.Draw(image)
        for y, texte in enumerate(["Calmette Hospital (DEMO)", "Dr. Chea Sovann", "", "Patient: Sophea Lim",
                                   "Date: " + fields.Date.today().isoformat(), "", "Rx",
                                   "Amoxicillin 500 mg - 1 cap x 3 / day - 7 days",
                                   "Paracetamol 500 mg - if fever", "", "Signature: ____", "",
                                   "PRESCRIPTION FOR DEMONSTRATION ONLY"]):
            dessin.text((40, 40 + 52 * y), texte, fill="black")
        tampon = io.BytesIO()
        image.save(tampon, "JPEG")
        return tampon.getvalue()

    def medicament(debut):
        return env["product.product"].search([("name", "ilike", debut), ("chantrea_medicament", "=", True)], limit=1)

    def lot_fefo(produit, pharmacie):
        quant = env["stock.quant"].search([("product_id", "=", produit.id), ("quantity", ">", 10),
                                           ("location_id", "child_of", pharmacie.warehouse_id.lot_stock_id.id),
                                           ("lot_id.expiration_date", ">", fields.Datetime.now())],
                                          order="lot_id", limit=1)
        return quant.lot_id.name or ""

    def preparer(commande, lignes):
        commande.action_preparer()
        caisse = commande.pharmacie_id.config_ids[:1]
        commande.chantrea_caisse_prete([
            {"product_id": produit.id, "qty": quantite, "price_unit": produit.lst_price,
             "lot": lot_fefo(produit, commande.pharmacie_id)} for produit, quantite in lignes if produit], caisse.id)

    sophea = patient("Sophea Lim (DEMO)", "+855 12 555 101")
    # Reçue par le bot Telegram : le canal n'est écrit que par l'application (sudo), comme le fait le bot.
    Commande.sudo().create({
        "pharmacie_id": pnh.id, "partner_id": sophea.id, "canal": "telegram", "mode_remise": "retrait",
        "demande": "My prescription, please. I will come at 5 pm. (DEMO)",
        "piece_ids": [(0, 0, {"name": "prescription.jpg", "raw": ordonnance(), "mimetype": "image/jpeg"})]})
    Commande.create({
        "pharmacie_id": pnh.id, "partner_id": patient("Dara Kim (DEMO)", "+855 17 555 202").id,
        "mode_remise": "livraison", "zone_id": Zone.search([("pharmacie_id", "=", pnh.id)], limit=1).id,
        "adresse": "House 24, street 310, BKK1", "demande": "ORS sachets x 10, vitamin C (DEMO) — phoned at 9 am"})
    prete = Commande.create({
        "pharmacie_id": pnh.id, "partner_id": patient("Chan Sopheap (DEMO)", "+855 92 555 303").id,
        "mode_remise": "retrait", "demande": "Paracetamol for fever, 20 tablets (DEMO)"})
    preparer(prete, [(medicament("Paracetamol"), 20)])
    route = Commande.create({
        "pharmacie_id": rep.id, "partner_id": patient("Srey Pich (DEMO)", "+855 85 555 404").id,
        "mode_remise": "livraison", "zone_id": Zone.search([("pharmacie_id", "=", rep.id)], limit=1).id,
        "adresse": "Guesthouse Lotus, Wat Bo road", "demande": "Something for a cold and sore throat (DEMO)"})
    preparer(route, [(medicament("Paracetamol"), 10), (medicament("Vitamin C"), 1)])
    route.action_en_route()
    print(f"Lot 19 : {Commande.search_count([])} commandes à distance de démo, zones de livraison.")
    env.cr.commit()
