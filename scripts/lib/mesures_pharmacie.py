# Mesures des écrans et tâches lourds des pharmacies (lot 16, D81), dans « odoo shell » sur la base de charge :
#   CHANTREA_ENV=.env.charge scripts/mesures_pharmacie.sh
# Chaque mesure est faite avec les droits du manager de démo (ses pharmacies cochées), deux fois : à froid
# (caches d'Odoo vidés) puis à chaud. Rien n'est gardé (annulé après chaque mesure). Résultat : un tableau
# Markdown à reporter dans docs/pharmacy/PERFORMANCES.md.
import time
import uuid
from datetime import timedelta

from odoo import fields

manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
pharmacies = env["chantrea.pharmacie"].search([], order="id")
societes = (env.company.root_id | pharmacies.company_id)
env = env(user=manager, context=dict(env.context, allowed_company_ids=societes.ids, lang="en_US"))
pp = pharmacies.with_env(env)[:1]
aujourd_hui = fields.Date.context_today(env.user)
resultats = []


def mesurer(nom, fonction, objectif=2.0, fois=2):
    temps = []
    for _n in range(fois):
        env.invalidate_all()
        env.registry.clear_cache()
        requetes = env.cr.sql_log_count
        debut = time.perf_counter()
        try:
            detail = fonction()
        except Exception as erreur:  # noqa: BLE001 — une mesure en erreur n'arrête pas les autres
            detail = f"ERREUR {type(erreur).__name__}: {erreur}"[:200]
        finally:
            duree = time.perf_counter() - debut
            env.cr.rollback()
        temps.append((duree, env.cr.sql_log_count - requetes))
    froid, chaud = temps[0], temps[-1]
    etat = "❌" if str(detail).startswith("ERREUR") else "✅" if chaud[0] <= objectif else "⚠️"
    resultats.append((nom, froid, chaud, objectif, etat, detail or ""))
    print(f"{etat} {nom} : {froid[0]:.2f} s ({froid[1]} requêtes) à froid, {chaud[0]:.2f} s à chaud {detail or ''}",
          flush=True)


def liste(modele, domaine, champs, ordre=None, limite=80):
    """Ce que fait une liste à l'écran : 80 lignes et le total."""
    Modele = env[modele]
    lignes = Modele.search_read(domaine, champs, limit=limite, order=ordre)
    return f"{len(lignes)} lignes sur {Modele.search_count(domaine)}"


# --- Stock et réapprovisionnement ----------------------------------------------------------------------
champs_couverture = ["pharmacie_id", "product_id", "stock_vendable", "en_commande", "vendu_30", "vendu_90",
                     "moyenne_prevue", "couverture_jours", "a_commander", "dormant"]
mesurer("Couverture du stock, une pharmacie", lambda: liste(
    "chantrea.couverture.stock", [("pharmacie_id", "=", pp.id)], champs_couverture))
mesurer("Couverture du stock, toutes les pharmacies", lambda: liste(
    "chantrea.couverture.stock", [], champs_couverture))
mesurer("À commander, toutes les pharmacies", lambda: liste(
    "chantrea.couverture.stock", [("a_commander", "=", True)], champs_couverture))
mesurer("Risque de péremption", lambda: liste(
    "chantrea.risque.peremption", [], ["pharmacie_id", "product_id", "lot_id", "quantite_a_risque",
                                       "valeur_a_risque", "pharmacie_suggeree_id"]))
def valeur_du_stock():
    """Écran « Stock value by pharmacy » : liste groupée par pharmacie, avec le total de la valeur."""
    groupes = env["chantrea.valeur.stock"]._read_group([], ["pharmacie_id"], ["quantite:sum", "valeur:sum"])
    return f"{len(groupes)} pharmacies"


mesurer("Valeur du stock par pharmacie (écran groupé)", valeur_du_stock)
mesurer("Registre des stupéfiants, un mois", lambda: liste(
    "chantrea.registre.stupefiant", [("pharmacie_id", "=", pp.id),
                                     ("date", ">=", fields.Datetime.to_datetime(aujourd_hui - timedelta(days=30)))],
    ["date", "product_id", "lot_id", "entree"], limite=500))

# --- Achats ------------------------------------------------------------------------------------------------
mesurer("Prix fournisseurs", lambda: liste(
    "chantrea.prix.fournisseur", [], ["product_id", "partner_id", "dernier_prix", "prix_moyen", "tarif",
                                      "meilleur", "ecart"]))
mesurer("Médicaments à marge faible", lambda: liste(
    "chantrea.prix.fournisseur", [("marge_faible", "=", True)], ["product_id", "partner_id", "marge"]))
grosse = env["purchase.order"].search([("company_id", "in", pharmacies.company_id.ids)], order="id desc", limit=50)
grosse = max(grosse, key=lambda c: len(c.order_line), default=env["purchase.order"])


def ouvrir_commande():
    commande = env["purchase.order"].browse(grosse.id)
    commande.order_line.read(["product_id", "product_qty", "price_unit", "chantrea_prix_unite", "chantrea_marge",
                              "chantrea_alerte_marge", "chantrea_meilleur_prix", "chantrea_alerte_prix"])
    return f"{len(commande.order_line)} lignes"


mesurer("Commande fournisseur ouverte (alertes de prix et de marge)", ouvrir_commande)


def remplir_achat_groupe():
    achat = env["chantrea.achat.groupe"].create({
        "partner_id": grosse.partner_id.id, "livraison": "par_pharmacie", "pharmacie_ids": [(6, 0, pharmacies.ids)]})
    achat.action_remplir()
    return f"{len(achat.ligne_ids)} lignes"


mesurer("Achat groupé : Fill from needs (10 pharmacies)", remplir_achat_groupe, objectif=10.0)

# --- Tableau de bord et analyses ------------------------------------------------------------------------------
Tableau = env["chantrea.pharmacie"]
mesurer("Tableau de bord, toutes les pharmacies, mois", lambda: bool(Tableau.tableau_de_bord("month")) and "")
mesurer("Tableau de bord, toutes les pharmacies, année", lambda: bool(Tableau.tableau_de_bord("year")) and "")
mesurer("Tableau de bord, une pharmacie, mois", lambda: bool(Tableau.tableau_de_bord("month", 0, pp.id)) and "")


def analyse_ventes():
    groupes = env["report.pos.order"]._read_group(
        [("date", ">=", fields.Datetime.to_datetime(aujourd_hui - timedelta(days=365)))],
        ["date:month", "config_id"], ["price_total:sum", "margin:sum"])
    return f"{len(groupes)} groupes"


mesurer("Analyse des ventes, 12 mois par mois et caisse", analyse_ventes)
mesurer("Écarts de caisse (sessions)", lambda: liste(
    "pos.session", [("chantrea_pharmacie_id", "!=", False), ("state", "=", "closed")],
    ["name", "chantrea_responsable_id", "chantrea_ecart_valeur", "chantrea_ecart_signale"], ordre="stop_at desc"))
mesurer("Ventes d'une pharmacie (liste des commandes)", lambda: liste(
    "pos.order", [("chantrea_pharmacie_id", "=", pp.id)], ["name", "date_order", "amount_total", "partner_id",
                                                          "chantrea_a_verifier"], ordre="date_order desc"))

# --- Caisse ----------------------------------------------------------------------------------------------------
caisse = env["pos.config"].search([("chantrea_pharmacie_id", "=", pp.id)], limit=1)


def charger_caisse():
    caisse.open_ui()
    session = caisse.current_session_id
    donnees = session.load_data([])
    return f"{sum(len(v) for v in donnees.values() if isinstance(v, list))} enregistrements"


mesurer("Chargement de la caisse", charger_caisse, objectif=10.0)


def envoyer_ventes(nombre=20):
    """Une caisse qui renvoie ses ventes faites hors ligne : stock mis à jour à chaque vente (D9)."""
    caisse.open_ui()
    session = caisse.current_session_id
    session.set_opening_control(0, None)
    quant = env["stock.quant"].sudo().search([("location_id", "=", pp.warehouse_id.lot_stock_id.id),
                                               ("quantity", ">", 50), ("lot_id", "!=", False),
                                               ("product_id.chantrea_delivrance", "in", ("libre", "conseil"))], limit=1)
    produit = quant.product_id
    especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
    total = produit.lst_price
    commandes = [{
        "uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": env.uid,
        "pricelist_id": caisse.pricelist_id.id, "date_order": fields.Datetime.to_string(fields.Datetime.now()),
        "state": "paid", "amount_total": total, "amount_tax": 0, "amount_paid": total, "amount_return": 0,
        "lines": [[0, 0, {"uuid": str(uuid.uuid4()), "product_id": produit.id, "qty": 1, "price_unit": total,
                          "price_subtotal": total, "price_subtotal_incl": total, "tax_ids": [],
                          "pack_lot_ids": [[0, 0, {"lot_name": quant.lot_id.name}]]}]],
        "payment_ids": [[0, 0, {"payment_method_id": especes.id, "amount": total,
                                "name": fields.Datetime.to_string(fields.Datetime.now())}]],
    } for _n in range(nombre)]
    debut = time.perf_counter()
    env["pos.order"].sync_from_ui(commandes)
    return f"{(time.perf_counter() - debut) / nombre:.2f} s par vente"


mesurer("Renvoi de 20 ventes par une caisse", envoyer_ventes, objectif=10.0)

# --- Lots 17 à 19 (lot 20, D102), si leurs modules sont installés -------------------------------------------------
if "chantrea.adhesion" in env:
    carte = env["chantrea.adhesion"].search([("numero", "like", "LOAD-")], limit=1)
    trois = env["product.product"].search([("chantrea_medicament", "=", True)], limit=3)
    mesurer("Tiers payant : part du tiers demandée par la caisse", lambda: "{:.2f} $".format(carte.chantrea_part_tiers(
        [{"product_id": p.id, "montant": 10.0, "ordonnance": False} for p in trois], caisse.id)["montant"]), objectif=1.0)
    mesurer("Tiers payant : ventes (liste)", lambda: liste(
        "chantrea.prise.en.charge", [], ["date", "pharmacie_id", "tiers_id", "partner_id", "montant_tiers", "state"],
        ordre="date desc"))
    mesurer("Tiers payant : bordereaux (liste)", lambda: liste(
        "chantrea.tiers.bordereau", [], ["name", "tiers_id", "pharmacie_id", "nb_ventes", "montant_total", "reste",
                                         "state"]))
    gros = max(env["chantrea.tiers.bordereau"].search([]), key=lambda b: b.nb_ventes,
               default=env["chantrea.tiers.bordereau"])
    if gros:
        mesurer("Tiers payant : bordereau le plus gros en PDF", lambda: "{} ventes, {} octets".format(
            gros.nb_ventes, len(env["ir.actions.report"].sudo()._render_qweb_pdf(
                "chantrea_pharmacie_tiers_payant.action_rapport_bordereau", gros.ids)[0])), objectif=10.0)

        def preparer_bordereaux():
            """Tâche du 1er du mois : le dernier mois remis « à facturer » (annulé ensuite), puis bordereaux."""
            # L'état est stocké (calculé d'après le bordereau) : remis lui aussi, sinon rien n'est « à facturer ».
            env.cr.execute("UPDATE chantrea_prise_en_charge SET bordereau_id = NULL, state = 'a_facturer' "
                           "WHERE state = 'facture' AND bordereau_id IN "
                           "(SELECT id FROM chantrea_tiers_bordereau WHERE date_fin >= %s)",
                           [aujourd_hui.replace(day=1) - timedelta(days=31)])
            env.invalidate_all()
            return f"{len(env(su=True)['chantrea.tiers.bordereau']._preparer(aujourd_hui))} bordereaux"

        mesurer("Tâche : bordereaux du mois (10 pharmacies)", preparer_bordereaux, objectif=60.0, fois=1)

if "chantrea.declaration.fiscale" in env:
    # Comme le comptable de la société (administrateur ici : le manager de démo n'a pas la comptabilité).
    compta = env(user=env.ref("base.user_admin"))
    mois_dernier = (aujourd_hui.replace(day=1) - timedelta(days=1)).replace(day=1)

    def declaration(type_, livres=False):
        d = compta["chantrea.declaration.fiscale"].create({"type": type_, "mois": mois_dernier})
        if livres:
            return f"{len(d._fichier_livres())} octets"
        d.action_calculer()
        return f"{len(d.ligne_ids)} cases, {len(d.annexe_ids)} lignes d'annexe"

    mesurer("T7001 d'un mois (société et 10 pharmacies)", lambda: declaration("t7001"), objectif=10.0)
    mesurer("WT003 d'un mois", lambda: declaration("wt003"), objectif=10.0)
    mesurer("Livres des achats et des ventes d'un mois (Excel)", lambda: declaration("t7001", True), objectif=10.0)

if "chantrea.commande.distance" in env:
    Commande = env["chantrea.commande.distance"]
    champs_commande = ["name", "pharmacie_id", "partner_id", "state", "mode_remise", "montant", "paye"]
    mesurer("Commandes à distance (liste)", lambda: liste("chantrea.commande.distance", [], champs_commande,
                                                          ordre="id desc"))
    mesurer("Commandes à distance en cours (liste)", lambda: liste(
        "chantrea.commande.distance", [("state", "in", ("nouvelle", "preparation", "prete", "en_route"))],
        champs_commande))
    mesurer("Caisse : commandes à distance de la pharmacie", lambda: f"{len(Commande.chantrea_caisse_liste(caisse.id))}"
            " commandes", objectif=1.0)
    mesurer("Caisse : nouvelles commandes à distance (compteur)", lambda: f"{Commande.chantrea_caisse_compte(caisse.id)}",
            objectif=0.5)

    def releve_du_bot(nombre=100):
        """Relevé de la minute : 100 messages de 100 nouveaux patients (faux Telegram, rien n'est envoyé)."""
        from unittest.mock import patch

        from odoo.addons.chantrea_pharmacie_distance.models.client_telegram import PARAM_JETON, ClientTelegram
        env["ir.config_parameter"].sudo().set_param(PARAM_JETON, "123:mesure")
        attente = [{"update_id": 10 ** 9 + n, "message": {
            "message_id": n, "chat": {"id": 9 * 10 ** 8 + n, "type": "private"},
            "from": {"id": 9 * 10 ** 8 + n, "first_name": f"Patient {n}"}, "text": "/start"}} for n in range(nombre)]

        def faux(client, methode, donnees=None, fichiers=None):
            if methode == "getUpdates":
                return [u for u in attente if u["update_id"] >= int(donnees["offset"])]
            return {"message_id": 1} if methode.startswith("send") else True

        with patch.object(ClientTelegram, "_appel", new=faux):
            env(su=True)["chantrea.telegram.conversation"]._relever()
        return f"{nombre} messages"

    mesurer("Tâche : relevé du bot Telegram (100 messages)", releve_du_bot, objectif=60.0, fois=1)

# --- Lots 21 à 27 (lot 31, D133), si leurs modules sont installés -------------------------------------------------
if "chantrea.vente.ecart" in env:
    a_verifier = [("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False)]
    mesurer("Ventes à vérifier (liste)", lambda: liste(
        "pos.order", a_verifier, ["name", "date_order", "chantrea_pharmacie_id", "amount_total", "chantrea_en_retard"], ordre="date_order desc"))
    mesurer("Ventes à vérifier groupées par cause et pharmacie", lambda: "{} groupes".format(len(
        env["chantrea.vente.ecart"].read_group([("verifiee", "=", False)],
                                               ["cause", "pharmacie_id"], ["cause", "pharmacie_id"], lazy=False))))
    mesurer("Ventes vérifiées (historique)", lambda: liste(
        "pos.order", [("chantrea_verifiee", "=", True)], ["name", "date_order", "chantrea_verifie_par_id",
                                                          "chantrea_conclusion"], ordre="chantrea_verifie_le desc"))

    def verifier_ventes(nombre=100):
        # Celles que le manager peut vérifier (pas celles où il est impliqué, audit du lot 31).
        ventes = env["pos.order"].search(a_verifier, limit=nombre * 3, order="date_order")
        ventes = ventes.filtered(lambda vente: not vente._chantrea_peut_verifier(env.user))[:nombre]
        assistant = env["chantrea.verification.vente"].create({"order_ids": [(6, 0, ventes.ids)],
                                                               "conclusion": "justifiee", "note": "Mesure"})
        assistant.action_valider()
        return f"{len(ventes)} ventes"

    mesurer("Mark as checked, 100 ventes", verifier_ventes, objectif=10.0)
    mesurer("Caisse : compteur des ventes à vérifier (tableau de bord, une pharmacie)", lambda: "{}".format(
        env["pos.order"].search_count(a_verifier + [("chantrea_pharmacie_id", "=", pp.id)])))

if "chantrea.equipe.creneau" in env:
    lundi_dernier = aujourd_hui - timedelta(days=aujourd_hui.weekday() + 7)
    mesurer("Planning d'une semaine, toutes les pharmacies", lambda: liste(
        "chantrea.equipe.creneau", [("date", ">=", lundi_dernier), ("date", "<", lundi_dernier + timedelta(days=7))],
        ["pharmacie_id", "employee_id", "date", "heure_debut", "heure_fin", "pharmacien"], limite=500))
    mesurer("Couverture du planning d'une semaine (une pharmacie)", lambda: "{} caractères".format(len(
        env["chantrea.equipe.couverture"].create({"pharmacie_id": pp.id, "semaine": lundi_dernier}).resultat or "")))
    mesurer("Pointages (liste)", lambda: liste(
        "hr.attendance", [], ["employee_id", "check_in", "check_out", "worked_hours"], ordre="check_in desc"))
    mesurer("Périodes sans pharmacien (liste)", lambda: liste(
        "chantrea.equipe.periode", [], ["pharmacie_id", "debut", "fin", "duree"]))
    mois_dernier = (aujourd_hui.replace(day=1) - timedelta(days=1)).replace(day=1)

    def releve(sortie):
        assistant = env["chantrea.equipe.releve"].create({"pharmacie_id": pp.id, "mois": mois_dernier})
        assistant.action_calculer()
        if sortie == "excel":
            return f"{len(assistant._fichier_excel())} octets"
        if sortie == "pdf":
            contenu, _type = env["ir.actions.report"]._render_qweb_pdf(
                "chantrea_pharmacie_equipes.action_rapport_releve", assistant.ids)
            return f"{len(contenu)} octets"
        return f"{len(assistant.ligne_ids)} employés"

    mesurer("Relevé des heures d'un mois, une pharmacie", lambda: releve("calcul"))
    mesurer("Relevé des heures d'un mois en Excel", lambda: releve("excel"), objectif=10.0)
    mesurer("Relevé des heures d'un mois en PDF", lambda: releve("pdf"), objectif=10.0)
    mesurer("Caisse : employés pointés (toutes les 5 minutes)", lambda: "{} pointés".format(
        len(env["hr.employee"].chantrea_presents(caisse.id)["employes"])), objectif=0.5)

if "chantrea.equilibrage" in env:
    mesurer("Équilibrage : propositions (liste)", lambda: liste(
        "chantrea.equilibrage", [], ["name", "source_id", "destination_id", "valeur", "state"]))
    mesurer("Équilibrage : analyse des transferts", lambda: liste(
        "chantrea.equilibrage.ligne", [], ["equilibrage_id", "product_id", "quantite", "quantite_recue", "gain"]))

    def demande_de_prix():
        """Demande de prix d'une pharmacie avec 60 médicaments : colonne « Another pharmacy » (lot 26)."""
        quants = env["stock.quant"].sudo().search([("location_id.warehouse_id", "!=", pp.warehouse_id.id),
                                                   ("location_id.usage", "=", "internal"), ("quantity", ">", 200)],
                                                  limit=60)
        fournisseur = env["purchase.order"].search([("state", "=", "purchase")], limit=1).partner_id
        demande = env["purchase.order"].with_company(pp.company_id).create({
            "partner_id": fournisseur.id, "company_id": pp.company_id.id,
            "picking_type_id": pp.warehouse_id.in_type_id.id,
            "order_line": [(0, 0, {"product_id": p.id, "product_qty": 10}) for p in quants.product_id]})
        env.invalidate_all()
        lignes = demande.order_line.read(["product_id", "chantrea_transfert_source_id", "chantrea_transfert_quantite"])
        return f"{len(lignes)} lignes, {sum(1 for l in lignes if l['chantrea_transfert_quantite'])} transférables"

    mesurer("Demande de prix (60 lignes) : ce qu'une autre pharmacie peut fournir", demande_de_prix)

if "chantrea.prix.changement" in env:
    mesurer("Prix changés à valider (liste)", lambda: liste(
        "chantrea.prix.changement", [("state", "=", "proposee")],
        ["product_tmpl_id", "ancien_prix", "nouveau_prix", "ecart", "marge", "origine"]))
    mesurer("Historique des prix (liste)", lambda: liste(
        "chantrea.prix.historique", [], ["product_tmpl_id", "ancien_prix", "nouveau_prix", "origine", "user_id"]))

    def appliquer_prix(nombre=100):
        changements = env["chantrea.prix.changement"].search([("state", "=", "proposee")], limit=nombre)
        changements.action_appliquer()
        return f"{len(changements)} prix"

    mesurer("Appliquer 100 prix changés", appliquer_prix, objectif=10.0)

    def etiquettes(nombre=96):
        modeles = env["product.template"].search([("chantrea_medicament", "=", True)], limit=nombre)
        assistant = env["product.label.layout"].create({"product_tmpl_ids": [(6, 0, modeles.ids)],
                                                        "print_format": "chantrea_3x8", "custom_quantity": 1})
        rapport, donnees = assistant._prepare_report_data()
        contenu, _type = env["ir.actions.report"]._render_qweb_pdf(rapport, modeles.ids, data=donnees)
        return f"{nombre} étiquettes, {len(contenu)} octets"

    mesurer("Étiquettes de rayon : 4 planches (96) en PDF", etiquettes, objectif=10.0)

# --- Lots 30 et 32 (lot 33, D148), si leurs modules sont installés -------------------------------------------------
if "chantrea.releve" in env:
    clients = env["res.partner"].search([("chantrea_client_pro", "!=", False)])
    endette = max(clients, key=lambda c: len(c.sudo()._chantrea_dettes()["lignes"]), default=clients)
    mesurer("Règlement : dettes d'un client pro à la caisse", lambda: "{} factures".format(
        len(endette.chantrea_dettes_a_regler(caisse.id)["lignes"])), objectif=0.5)
    mesurer("Facturer les ventes à crédit d'un client pro", lambda: endette.action_chantrea_facturer_credits()
            and "", objectif=10.0)

    def cloturer_avec_reglements(nombre=20, reglements=5):
        """Session de 20 ventes, dont 5 règlements de dettes, fermée : lettrage des factures à la clôture."""
        caisse.open_ui()
        session = caisse.current_session_id
        session.set_opening_control(0, None)
        especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
        credit = caisse.payment_method_ids.filtered(lambda m: m._chantrea_est_credit())[:1]
        quant = env["stock.quant"].sudo().search([("location_id", "=", pp.warehouse_id.lot_stock_id.id),
                                                   ("quantity", ">", 50), ("lot_id", "!=", False),
                                                   ("product_id.chantrea_delivrance", "in", ("libre", "conseil"))],
                                                  limit=1)
        maintenant = fields.Datetime.to_string(fields.Datetime.now())
        commandes = []
        endettes = [c for c in clients if c.sudo()._chantrea_dettes()["lignes"]][:reglements]
        for client in endettes:
            dette = client.sudo()._chantrea_dettes()["lignes"][0]
            commandes.append({
                "uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": env.uid,
                "pricelist_id": caisse.pricelist_id.id, "date_order": maintenant, "state": "paid",
                "amount_total": 0, "amount_tax": 0, "amount_paid": 0, "amount_return": 0, "lines": [],
                "partner_id": client.id, "chantrea_reglement": True, "chantrea_reglement_factures": str(dette["id"]),
                "payment_ids": [[0, 0, {"payment_method_id": especes.id, "amount": dette["reste"], "name": maintenant}],
                                [0, 0, {"payment_method_id": credit.id, "amount": -dette["reste"], "name": maintenant}]]})
        total = quant.product_id.lst_price
        commandes += [{
            "uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": env.uid,
            "pricelist_id": caisse.pricelist_id.id, "date_order": maintenant, "state": "paid",
            "amount_total": total, "amount_tax": 0, "amount_paid": total, "amount_return": 0,
            "lines": [[0, 0, {"uuid": str(uuid.uuid4()), "product_id": quant.product_id.id, "qty": 1,
                              "price_unit": total, "price_subtotal": total, "price_subtotal_incl": total,
                              "tax_ids": [], "pack_lot_ids": [[0, 0, {"lot_name": quant.lot_id.name}]]}]],
            "payment_ids": [[0, 0, {"payment_method_id": especes.id, "amount": total, "name": maintenant}]],
        } for _n in range(nombre - len(endettes))]
        env["pos.order"].sync_from_ui(commandes)
        session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
        resultat = session.close_session_from_ui()
        return f"{len(endettes)} règlements" + ("" if resultat.get("successful") else " ERREUR de clôture")

    mesurer("Clôture d'une session de 20 ventes dont 5 règlements (lettrage)", cloturer_avec_reglements,
            objectif=30.0)
    mesurer("Relevés bancaires (liste)", lambda: liste(
        "chantrea.releve", [], ["name", "pharmacie_id", "date_debut", "date_fin", "nb_lignes", "nb_manquants"]))
    mesurer("Paiements KHQR absents des relevés (liste)", lambda: liste(
        "chantrea.releve.manquant", [], ["date", "commande_id", "caisse_id", "employe_id", "montant", "retrouve"]))

    def reimporter_releve():
        releve = max(env["chantrea.releve"].search([]), key=lambda r: len(r.ligne_ids))
        releve.action_brouillon()
        releve.action_importer()
        return f"{len(releve.ligne_ids)} lignes, {len(releve.manquant_ids)} absents"

    mesurer("Relevé d'un mois réimporté et rapproché (le plus gros)", reimporter_releve, objectif=10.0)

if "chantrea.destockage" in env:
    Destockage = env["chantrea.destockage"]
    champs_destockage = ["name", "pharmacie_id", "product_id", "lot_id", "expiration_date", "quantite_en_stock",
                         "prix_public", "prix_reduit", "remise", "state"]
    mesurer("Déstockage : à valider (liste)", lambda: liste(
        "chantrea.destockage", [("state", "=", "proposee")], champs_destockage))
    mesurer("Déstockage : en cours (liste)", lambda: liste(
        "chantrea.destockage", [("state", "=", "en_cours")], champs_destockage + ["pastilles_imprimees"]))
    mesurer("Déstockage : statistiques par pharmacie", lambda: "{} groupes".format(len(Destockage.read_group(
        [], ["quantite_vendue:sum", "valeur_evitee:sum", "remise_accordee:sum"], ["pharmacie_id"]))))

    def valider_destockages(nombre=50):
        propositions = Destockage.search([("state", "=", "proposee"), ("sous_le_cout", "=", False)], limit=nombre)
        propositions.action_valider()
        return f"{len(propositions)} déstockages"

    mesurer("Valider 50 déstockages", valider_destockages, objectif=10.0)

    def pastilles(nombre=24):
        en_cours = Destockage.search([("state", "=", "en_cours")], limit=nombre)
        action = env["chantrea.destockage.pastilles"].create({
            "destockage_ids": [(6, 0, en_cours.ids)], "format": "planche", "quantite": 1}).action_imprimer()
        contenu, _type = env["ir.actions.report"]._render_qweb_pdf(action["report_name"], en_cours.ids,
                                                                   data=action["data"])
        return f"{len(en_cours)} pastilles, {len(contenu)} octets"

    mesurer("Pastilles de déstockage : une planche (24) en PDF", pastilles, objectif=10.0)
    mesurer("Tâche : déstockage seul (arrêts et propositions de la nuit)",
            lambda: "{} propositions".format(len(env(su=True)["chantrea.destockage"]._chantrea_nuit())),
            objectif=60.0, fois=1)

# --- Lot 34 (lot 36, D155), si ses modèles sont installés ------------------------------------------------------------
if "chantrea.stock.reserve" in env:
    mise_de_cote = env["chantrea.stock.reserve"].sudo().search([("pharmacie_id", "=", pp.id)], limit=1)

    def lots_proposes():
        lots = env["pos.order.line"].get_existing_lots(pp.company_id.id, caisse.id, mise_de_cote.product_id.id)
        return f"{len(lots)} lots"

    mesurer("Caisse : lots proposés d'un médicament (stock mis de côté déduit)", lots_proposes, objectif=0.5)
    mesurer("Stock mis de côté (liste)", lambda: liste(
        "chantrea.stock.reserve", [], ["pharmacie_id", "product_id", "lot_id", "quantite", "origine"]))

    def preparer_de_nouveau():
        commande = env["chantrea.commande.distance"].search([("pharmacie_id", "=", pp.id), ("state", "=", "prete"),
                                                             ("paye", "=", False)], limit=1)
        commande.chantrea_caisse_prete([{"product_id": l.product_id.id, "qty": l.quantite, "price_unit": l.prix_unitaire,
                                         "lot": l.lot_nom} for l in commande.ligne_ids], caisse.id)
        return f"{len(commande.ligne_ids)} lignes"

    mesurer("Commande à distance : « prête » (lots mis de côté)", preparer_de_nouveau)
    mesurer("Caisse : âge, grossesse, allaitement de 500 patients", lambda: "{} patients".format(len(
        env["res.partner"].search_read([("chantrea_consentement_sante", "=", True)], ["chantrea_sante_pos"],
                                       limit=500))))

    def envoyer_ventes_patients(nombre=20):
        """Ventes de médicaments à des patients qui ont des achats ces 30 derniers jours : le serveur refait les
        contrôles du conseil (interactions avec l'historique, âge, grossesse, allaitement)."""
        env.cr.execute("""
            SELECT o.partner_id FROM pos_order o JOIN res_partner p ON p.id = o.partner_id
             WHERE o.company_id = %s AND p.chantrea_consentement_sante AND o.date_order > now() - interval '30 days'
             GROUP BY o.partner_id ORDER BY count(*) DESC LIMIT %s""", [pp.company_id.id, nombre])
        patients = [ligne[0] for ligne in env.cr.fetchall()]
        caisse.open_ui()
        session = caisse.current_session_id
        session.set_opening_control(0, None)
        quants = env["stock.quant"].sudo().search([
            ("location_id", "=", pp.warehouse_id.lot_stock_id.id), ("quantity", ">", 50), ("lot_id", "!=", False),
            ("product_id.chantrea_medicament", "=", True),
            ("product_id.chantrea_delivrance", "in", ("libre", "conseil"))], limit=3)
        especes = caisse.payment_method_ids.filtered("is_cash_count")[:1]
        total = sum(quants.product_id.mapped("lst_price"))
        commandes = [{
            "uuid": str(uuid.uuid4()), "name": "/", "session_id": session.id, "user_id": env.uid,
            "partner_id": patients[n % len(patients)], "pricelist_id": caisse.pricelist_id.id,
            "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "state": "paid", "amount_total": total, "amount_tax": 0, "amount_paid": total, "amount_return": 0,
            "lines": [[0, 0, {"uuid": str(uuid.uuid4()), "product_id": q.product_id.id, "qty": 1,
                              "price_unit": q.product_id.lst_price, "price_subtotal": q.product_id.lst_price,
                              "price_subtotal_incl": q.product_id.lst_price, "tax_ids": [],
                              "pack_lot_ids": [[0, 0, {"lot_name": q.lot_id.name}]]}] for q in quants],
            "payment_ids": [[0, 0, {"payment_method_id": especes.id, "amount": total,
                                    "name": fields.Datetime.to_string(fields.Datetime.now())}]],
        } for n in range(nombre)]
        debut = time.perf_counter()
        env["pos.order"].sync_from_ui(commandes)
        ecarts = env["chantrea.vente.ecart"].search_count([("order_id.uuid", "in", [c["uuid"] for c in commandes]),
                                                          ("cause", "=", "conseil")])
        return f"{(time.perf_counter() - debut) / nombre:.2f} s par vente, {len(patients)} patients, {ecarts} écarts"

    mesurer("Renvoi de 20 ventes à des patients (conseil refait par le serveur)", envoyer_ventes_patients,
            objectif=10.0)

# --- Lot 37 : caisse hors ligne plus juste (D156 à D158) -------------------------------------------------------
def demande_instantane():
    """Ce que la caisse envoie toutes les 5 minutes : ses médicaments, ses lots, ses patients à carte, ses clients pros."""
    produits = env["product.product"].search([("available_in_pos", "=", True), ("chantrea_medicament", "=", True)]).ids
    Lot = env["stock.lot"].sudo()
    lots = Lot.search(Lot._load_pos_data_domain({"product.product": [{"id": p} for p in produits]}, caisse)).ids
    demande = {"produits": produits, "lots": lots}
    if "chantrea.adhesion" in env:
        demande["patients"] = env["chantrea.adhesion"].sudo().search([]).partner_id.ids
    if "chantrea_client_pro" in env["res.partner"]._fields:
        demande["clients"] = env["res.partner"].search([("chantrea_client_pro", "!=", False),
                                                        ("chantrea_plafond_credit", ">", 0)]).ids
    return demande


if hasattr(caisse, "chantrea_instantane_hors_ligne"):
    demande = demande_instantane()

    def recharger_instantane():
        resultat = caisse.chantrea_instantane_hors_ligne(demande)
        return "{} lots, {} cartes, {} clients pros".format(
            len(resultat["stock.lot"]), len(resultat.get("chantrea_restes_tiers", {})),
            len(resultat.get("chantrea_credits", {})))

    mesurer("Caisse : instantané hors ligne rechargé (toutes les 5 minutes)", recharger_instantane)

# --- Tâches planifiées (avec les droits du système, comme la planification) --------------------------------
racine = env(su=True)
for nom, modele, methode in [
        ("Tâche : prix de vente (calcul de la nuit)", "product.template", "_cron_prix"),
        ("Tâche : équilibrage du stock (calcul de la nuit)", "chantrea.equilibrage", "_chantrea_recalculer"),
        ("Tâche : périodes sans pharmacien (toutes les 15 minutes)", "chantrea.equipe.periode", "_cron_releve"),
        ("Tâche : trous du planning (jeudi)", "chantrea.pharmacie", "_cron_chantrea_couverture"),
        ("Tâche : résumé quotidien des alertes", "chantrea.pharmacie", "_cron_chantrea_resume_quotidien"),
        ("Tâche : alertes immédiates (chaque minute)", "chantrea.alerte", "_cron_chantrea_envoyer"),
        ("Tâche : péremptions, quarantaine, risque", "chantrea.pharmacie", "_cron_peremptions"),
        ("Tâche : règles de réapprovisionnement", "chantrea.pharmacie", "_cron_regles_reappro"),
        ("Tâche : rappel des dépôts en banque", "chantrea.pharmacie", "_cron_rappel_depots"),
        ("Tâche : résumé hebdomadaire", "chantrea.pharmacie", "_cron_resume_hebdomadaire"),
        ("Tâche : relances des avoirs fournisseur", "chantrea.avoir.fournisseur", "_cron_relances"),
        ("Tâche : relances des clients pros", "res.partner", "_cron_chantrea_relances"),
        ("Tâche : facturation mensuelle des ventes à crédit", "pos.order", "_cron_chantrea_facturation_mensuelle"),
        ("Tâche : alerte des retours", "pos.order", "_cron_chantrea_alerte_retours"),
        ("Tâche : relances des commandes à distance", "chantrea.commande.distance", "_cron_chantrea_relances"),
        ("Tâche : CamInv (envoi et statuts, inactif sans identifiants)", "account.move", "_chantrea_caminv_cron")]:
    if modele not in racine or not hasattr(racine[modele], methode):
        continue
    mesurer(nom, lambda modele=modele, methode=methode: getattr(racine[modele], methode)() and "", objectif=60.0, fois=1)

# --- Résultat --------------------------------------------------------------------------------------------------
volumes = {table: env.cr.execute(f"SELECT count(*) FROM {table}") or env.cr.fetchone()[0]
           for table in ("pos_order", "pos_order_line", "pos_payment", "stock_move", "stock_move_line",
                         "account_move_line", "purchase_order_line", "stock_lot", "stock_quant",
                         "chantrea_delivrance", "chantrea_releve_ligne", "chantrea_destockage", "chantrea_stock_reserve",
                         "chantrea_interaction")
           if env.cr.execute("SELECT to_regclass(%s)", [table]) or env.cr.fetchone()[0]}
env.cr.execute("SELECT pg_size_pretty(pg_database_size(current_database()))")
print("\nVolumes :", ", ".join(f"{t} {n:,}".replace(",", " ") for t, n in volumes.items()),
      "; base", env.cr.fetchone()[0])
print("\n| Mesure | À froid | À chaud | Objectif | |\n|---|---|---|---|---|")
for nom, froid, chaud, objectif, etat, detail in resultats:
    print(f"| {nom}{f' ({detail})' if detail else ''} | {froid[0]:.2f} s, {froid[1]} req. | {chaud[0]:.2f} s, "
          f"{chaud[1]} req. | {objectif:g} s | {etat} |")
env.cr.rollback()
