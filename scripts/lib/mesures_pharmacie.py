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

# --- Tâches planifiées (avec les droits du système, comme la planification) --------------------------------
racine = env(su=True)
for nom, modele, methode in [
        ("Tâche : péremptions, quarantaine, risque", "chantrea.pharmacie", "_cron_peremptions"),
        ("Tâche : règles de réapprovisionnement", "chantrea.pharmacie", "_cron_regles_reappro"),
        ("Tâche : rappel des dépôts en banque", "chantrea.pharmacie", "_cron_rappel_depots"),
        ("Tâche : résumé hebdomadaire", "chantrea.pharmacie", "_cron_resume_hebdomadaire"),
        ("Tâche : relances des avoirs fournisseur", "chantrea.avoir.fournisseur", "_cron_relances"),
        ("Tâche : relances des clients pros", "res.partner", "_cron_chantrea_relances"),
        ("Tâche : alerte des retours", "pos.order", "_cron_chantrea_alerte_retours")]:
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
