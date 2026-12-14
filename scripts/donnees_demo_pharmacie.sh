#!/usr/bin/env bash
# Charge les données de DÉMONSTRATION d'une base pharmacie dans la base LOCALE : deux pharmacies,
# trois caisses, trois utilisateurs, une vingtaine de médicaments et leurs lots, puis plusieurs
# semaines de ventes, d'achats et de sessions de caisse (pour les analyses).
# Usage : CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh            # tout
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --ventes   # historique seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --receptions   # lot 8 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --comptages    # lot 9 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --rappels      # lot 10 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --caisse       # lot 11 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --conseil      # lot 12 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --clients      # lot 13 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --achats       # lot 15 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --tiers        # lot 17 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --fiscal       # lot 18 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --distance     # lot 19 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --equipes      # lot 21 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --alertes      # lot 23 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --verifications # lot 25 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --equilibrage  # lot 26 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --prix         # lot 27 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --releve       # lot 30 seul
#         CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --destockage   # lot 32 seul
#         DEMO_JOURS=60 … (nombre de jours d'historique, 42 par défaut)
# Ne jamais lancer sur un serveur.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh

if [ "${DOMAINE:-}" != "localhost" ]; then
  echo "Refusé : DOMAINE n'est pas « localhost ». Les données de démo sont réservées au poste local."
  exit 1
fi
if [ "$PROFIL" != pharmacie ]; then
  echo "Refusé : base de profil « $PROFIL ». Ces données sont celles d'une base pharmacie (PROFIL=pharmacie)."
  exit 1
fi

# Données en anglais, comme les utilisateurs de démo (messages de l'historique, noms créés par le code), quelle
# que soit la langue de l'administrateur.
shell() {
  { echo 'env = env(context=dict(env.context, lang="en_US"))'; cat; } |
    docker compose run --rm -T -e DEMO_JOURS odoo odoo shell -d "${ODOO_DB_NAME}" --no-http --log-level=warn
}
export DEMO_JOURS="${DEMO_JOURS:-42}"
if [ "${1:-}" = "--receptions" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_receptions.py
  exit 0
fi
if [ "${1:-}" = "--comptages" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_comptages.py
  exit 0
fi
if [ "${1:-}" = "--rappels" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_rappels.py
  exit 0
fi
if [ "${1:-}" = "--caisse" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_caisse.py
  exit 0
fi
if [ "${1:-}" = "--conseil" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_conseil.py
  exit 0
fi
if [ "${1:-}" = "--clients" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_clients.py
  exit 0
fi
if [ "${1:-}" = "--achats" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_achats.py
  exit 0
fi
if [ "${1:-}" = "--fiscal" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_fiscal.py
  exit 0
fi
if [ "${1:-}" = "--distance" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_distance.py
  exit 0
fi
if [ "${1:-}" = "--equipes" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_equipes.py
  exit 0
fi
if [ "${1:-}" = "--verifications" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_verifications.py
  exit 0
fi
if [ "${1:-}" = "--equilibrage" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_equilibrage.py
  exit 0
fi
if [ "${1:-}" = "--prix" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_prix.py
  exit 0
fi
if [ "${1:-}" = "--destockage" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_destockage.py
  exit 0
fi
if [ "${1:-}" = "--releve" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_releve.py
  exit 0
fi
if [ "${1:-}" = "--alertes" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_alertes.py
  exit 0
fi
if [ "${1:-}" = "--tiers" ]; then
  shell < scripts/lib/donnees_demo_pharmacie_tiers.py
  exit 0
fi
if [ "${1:-}" != "--ventes" ]; then
  shell < scripts/lib/donnees_demo_pharmacie.py
fi
echo "Historique des ventes (${DEMO_JOURS} jours, quelques minutes)…"
shell < scripts/lib/donnees_demo_pharmacie_ventes.py
echo "Réceptions, retours, destructions (lot 8)…"
shell < scripts/lib/donnees_demo_pharmacie_receptions.py
echo "Comptages et démarque (lot 9)…"
shell < scripts/lib/donnees_demo_pharmacie_comptages.py
echo "Rappels de lots et effets indésirables (lot 10)…"
shell < scripts/lib/donnees_demo_pharmacie_rappels.py
echo "Contrôle de caisse (lot 11)…"
shell < scripts/lib/donnees_demo_pharmacie_caisse.py
echo "Conseil au comptoir (lot 12)…"
shell < scripts/lib/donnees_demo_pharmacie_conseil.py
echo "Clients pros et fidélité (lot 13)…"
shell < scripts/lib/donnees_demo_pharmacie_clients.py
echo "Achats groupés, prix fournisseurs et avoirs (lot 15)…"
shell < scripts/lib/donnees_demo_pharmacie_achats.py
echo "Tiers payant (lot 17)…"
shell < scripts/lib/donnees_demo_pharmacie_tiers.py
echo "Déclarations fiscales (lot 18)…"
shell < scripts/lib/donnees_demo_pharmacie_fiscal.py
echo "Commandes à distance (lot 19)…"
shell < scripts/lib/donnees_demo_pharmacie_distance.py
echo "Équipes et pharmacien présent (lot 21)…"
shell < scripts/lib/donnees_demo_pharmacie_equipes.py
echo "Ventes à vérifier : historique ancien vérifié (lot 25)…"
shell < scripts/lib/donnees_demo_pharmacie_verifications.py
echo "Équilibrage du stock entre pharmacies (lot 26)…"
shell < scripts/lib/donnees_demo_pharmacie_equilibrage.py
echo "Prix de vente et étiquettes (lot 27)…"
shell < scripts/lib/donnees_demo_pharmacie_prix.py
echo "Déstockage des lots bientôt périmés (lot 32)…"
shell < scripts/lib/donnees_demo_pharmacie_destockage.py
echo "Relevé bancaire KHQR (lot 30)…"
shell < scripts/lib/donnees_demo_pharmacie_releve.py
echo "Alertes poussées (lot 23)…"
shell < scripts/lib/donnees_demo_pharmacie_alertes.py
