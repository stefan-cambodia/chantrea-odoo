# Démo pharmacie, lot 9 (comptages et démarque), à lancer après l'historique des ventes :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --comptages
# - six mois de comptages validés dans les deux pharmacies : comptage tournant (classes ABC, produits dus)
#   et comptage mensuel des stupéfiants, avec quelques écarts et leurs motifs (analyse « Stock variances ») ;
# - à Phnom Penh, un comptage tournant en cours, confié à l'assistant Dara (à moitié compté) ;
# - à Angkor, un comptage terminé, en attente de validation, avec des écarts sans motif.
# Les feuilles des mois passés portent leur date ; les ajustements de stock, eux, sont faits aujourd'hui.
import random
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.exceptions import UserError

Pharmacie = env["chantrea.pharmacie"]
Inventaire = env["chantrea.inventaire"]
pp = Pharmacie.search([("code", "=", "PNH")])
sr = Pharmacie.search([("code", "=", "REP")])
Utilisateur = env["res.users"]
pharmacienne = Utilisateur.search([("login", "=", "pharmacist@demo.example")], limit=1)
dara = Utilisateur.search([("login", "=", "cashier@demo.example")], limit=1)
manager = Utilisateur.search([("login", "=", "manager@demo.example")], limit=1)
NOTE = "DEMO count"
hasard = random.Random(9)
aujourd_hui = fields.Date.today()

# Motifs plausibles d'un manque, d'un excédent.
MANQUES = ["dispensing", "dispensing", "breakage", "theft", "expired", False]
EXCEDENTS = ["reception", "count", False]


def compter(feuille, compteur, part=1.0, ecarts=0.08):
    """Le compteur saisit les quantités (une part des lignes) ; quelques lignes s'écartent du stock."""
    lignes = feuille.ligne_ids.sorted("id")
    for ligne in lignes[:max(1, round(len(lignes) * part))]:
        stock = sum(env["stock.quant"].search([
            ("product_id", "=", ligne.product_id.id), ("lot_id", "=", ligne.lot_id.id),
            ("location_id", "=", ligne.location_id.id)]).mapped("quantity"))
        ecart = 0
        if stock > 0 and hasard.random() < ecarts:
            ecart = -hasard.randint(1, max(1, min(int(stock), 6))) if hasard.random() < 0.8 else hasard.randint(1, 4)
        ligne.write({"quantite_comptee": max(stock + ecart, 0), "comptee": True,
                     "date_comptage": fields.Datetime.now(), "compte_par_id": compteur.id})


def expliquer(feuille):
    for ligne in feuille.ligne_ids.filtered(lambda l: l._a_un_ecart()):
        motif = hasard.choice(MANQUES if ligne.ecart < 0 else EXCEDENTS)
        if ligne.stupefiant and not motif:
            motif = "dispensing"
        ligne.motif = motif


def en_tant_que(utilisateur, inventaire):
    return inventaire.with_user(utilisateur).with_context(allowed_company_ids=utilisateur.company_ids.ids)


def valider(inventaire, pharmacien):
    """Validation par le pharmacien ; au-dessus du seuil ou pour un stupéfiant, approbation du manager."""
    en_tant_que(pharmacien, inventaire).action_valider()
    if inventaire.state == "approval":
        en_tant_que(manager, inventaire).action_approuver()


def feuille(pharmacie, perimetre, date, compteur):
    return Inventaire.create({"pharmacie_id": pharmacie.id, "perimetre": perimetre, "date": date,
                              "compteur_id": compteur.id, "note": NOTE})


def demarrer_du_jour(pharmacie, date, compteur):
    """Produits dus s'il y en a ; sinon (tout a été compté récemment), tout le stock de la pharmacie."""
    inventaire = feuille(pharmacie, "due", date, compteur)
    if not inventaire._produits_a_compter():
        inventaire.perimetre = "all"
    inventaire.action_demarrer()
    return inventaire


if Inventaire.search_count([("note", "=", NOTE)]):
    print("Lot 9 : comptages de démo déjà chargés.")
else:
    valides = 0
    for mois in range(6, 0, -1):
        debut = aujourd_hui.replace(day=1) - relativedelta(months=mois)
        for pharmacie, compteur in ((pp, dara or manager), (sr, manager)):
            # Le 1er du mois, les stupéfiants ; dans le mois, deux comptages tournants.
            for perimetre, jour in (("narcotics", 0), ("due", 8), ("due", 20)):
                inventaire = feuille(pharmacie, perimetre, debut + timedelta(days=jour), compteur)
                try:
                    inventaire.action_demarrer()
                except UserError:  # rien en stock dans le périmètre, rien de dû
                    inventaire.unlink()
                    continue
                compter(inventaire, compteur, ecarts=0.05 if perimetre == "narcotics" else 0.1)
                inventaire.action_terminer()
                expliquer(inventaire)
                valider(inventaire, pharmacienne if pharmacie == pp else manager)
                valides += 1

    # Phnom Penh : comptage tournant en cours, à moitié compté par Dara.
    en_cours = demarrer_du_jour(pp, aujourd_hui, dara or manager)
    compter(en_cours, dara or manager, part=0.5, ecarts=0.15)

    # Angkor : comptage terminé, écarts à expliquer et à valider (approbation du manager au-dessus du seuil).
    a_valider = demarrer_du_jour(sr, aujourd_hui - timedelta(days=1), manager)
    compter(a_valider, manager, ecarts=0.3)
    a_valider.action_terminer()
    env.cr.commit()

    lignes = env["chantrea.inventaire.ligne"].search([("inventaire_id.note", "=", NOTE), ("state", "=", "done")])
    ecarts = lignes.filtered(lambda l: l._a_un_ecart())
    print(f"Lot 9 : {valides} comptages validés sur six mois ({len(lignes)} lignes, {len(ecarts)} écarts, "
          f"{sum(ecarts.mapped('valeur_ecart')):.2f} $) — {en_cours.name} en cours à Phnom Penh "
          f"({en_cours.nb_a_compter} lignes à compter) — {a_valider.name} à valider à Angkor "
          f"({a_valider.nb_ecarts} écarts)")
