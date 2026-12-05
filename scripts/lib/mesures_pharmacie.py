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

# --- Tâches planifiées (avec les droits du système, comme la planification) --------------------------------
racine = env(su=True)
for nom, modele, methode in [
        ("Tâche : péremptions, quarantaine, risque", "chantrea.pharmacie", "_cron_peremptions"),
        ("Tâche : règles de réapprovisionnement", "chantrea.pharmacie", "_cron_regles_reappro"),
        ("Tâche : rappel des dépôts en banque", "chantrea.pharmacie", "_cron_rappel_depots"),
        ("Tâche : résumé hebdomadaire", "chantrea.pharmacie", "_cron_resume_hebdomadaire"),
        ("Tâche : relances des avoirs fournisseur", "chantrea.avoir.fournisseur", "_cron_relances"),
        ("Tâche : relances des clients pros", "res.partner", "_cron_chantrea_relances"),
        ("Tâche : alerte des retours", "pos.order", "_cron_chantrea_alerte_retours"),
        ("Tâche : relances des commandes à distance", "chantrea.commande.distance", "_cron_chantrea_relances"),
        ("Tâche : CamInv (envoi et statuts, inactif sans identifiants)", "account.move", "_chantrea_caminv_cron")]:
    if modele not in racine or not hasattr(racine[modele], methode):
        continue
    mesurer(nom, lambda modele=modele, methode=methode: getattr(racine[modele], methode)() and "", objectif=60.0, fois=1)

# --- Résultat --------------------------------------------------------------------------------------------------
volumes = {table: env.cr.execute(f"SELECT count(*) FROM {table}") or env.cr.fetchone()[0]
           for table in ("pos_order", "pos_order_line", "stock_move", "stock_move_line", "account_move_line",
                         "purchase_order_line", "stock_lot", "stock_quant", "chantrea_delivrance")}
env.cr.execute("SELECT pg_size_pretty(pg_database_size(current_database()))")
print("\nVolumes :", ", ".join(f"{t} {n:,}".replace(",", " ") for t, n in volumes.items()),
      "; base", env.cr.fetchone()[0])
print("\n| Mesure | À froid | À chaud | Objectif | |\n|---|---|---|---|---|")
for nom, froid, chaud, objectif, etat, detail in resultats:
    print(f"| {nom}{f' ({detail})' if detail else ''} | {froid[0]:.2f} s, {froid[1]} req. | {chaud[0]:.2f} s, "
          f"{chaud[1]} req. | {objectif:g} s | {etat} |")
env.cr.rollback()
