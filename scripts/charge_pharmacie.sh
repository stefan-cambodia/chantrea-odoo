#!/usr/bin/env bash
# Base de CHARGE des pharmacies (lot 16, D81) sur le poste LOCAL, dans un projet Compose à part (la démo
# n'est pas touchée) : 10 pharmacies, 1 500 médicaments, 2 ans de ventes, pour mesurer les écrans
# (docs/pharmacy/PERFORMANCES.md).
#   cp .env.charge.example .env.charge   puis remplir les mots de passe
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh        # plusieurs heures ; relançable (reprise)
#   CHARGE_JOURS=7 CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh   # essai rapide (base neuve)
#   CHARGE_PROCESSUS=5 (par défaut) : processus en parallèle, chacun pour ses pharmacies
#   CHARGE_PROFIL=1 … : profil d'une journée de la première pharmacie (rien n'est gardé)
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-17-19   # lot 20 : tiers payant, commandes à
#                                                                        # distance, factures (environ 3 mois)
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-21-27   # lot 31 : équipes, ventes à vérifier,
#                                                                        # équilibrage, prix (environ 3 mois)
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-30-32   # lot 33 : règlements de dettes, relevés
#                                                                        # KHQR, déstockage (environ 3 mois)
#   CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lot-34       # lot 36 : âge, grossesse, allaitement des
#                                                                        # patients, interactions, stock mis de côté
# Ne jamais lancer sur un serveur.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh

[ "${DOMAINE:-}" = localhost ] || { echo "Refusé : réservé au poste local (DOMAINE=localhost)."; exit 1; }
[ "$PROFIL" = pharmacie ] || { echo "Refusé : base de profil « $PROFIL » (PROFIL=pharmacie attendu)."; exit 1; }
[ "${ODOO_DB_NAME:-}" = charge ] || { echo "Refusé : seulement dans la base « charge » (ODOO_DB_NAME=charge)."; exit 1; }

docker compose up -d --wait db >/dev/null
psql_charge() { docker compose exec -T db psql -U "${POSTGRES_USER:-odoo}" "$@"; }
if ! psql_charge -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname='charge'" | grep -q 1; then
  scripts/init_local.sh
fi
shell() {
  docker compose run --rm -T -e DEMO_CLIENT_PASSWORD -e CHARGE_PHARMACIES -e CHARGE_MEDICAMENTS -e CHARGE_JOURS \
    -e CHARGE_VENTES -e CHARGE_ETAPE -e CHARGE_CODES -e CHARGE_PROFIL -e CHARGE_PROFIL_TRI -e CHARGE_PROFIL_APPELES \
    odoo odoo shell -d charge --no-http --log-level=warn < scripts/lib/charge_pharmacie.py
}
export CHARGE_ETAPE CHARGE_CODES
if ! psql_charge -d charge -tAc "SELECT 1 FROM chantrea_pharmacie WHERE code='PNH'" | grep -q 1; then
  echo "Données de base (deux pharmacies, utilisateurs de démo)…"
  docker compose run --rm -T -e DEMO_CLIENT_PASSWORD odoo odoo shell -d charge --no-http --log-level=warn \
    < scripts/lib/donnees_demo_pharmacie.py
fi
if [ "${1:-}" = "--lots-17-19" ]; then
  # Lot 20 (D102) : trois mois de tiers payant, commandes à distance et factures ajoutés à la base existante,
  # un seul processus. Relançable (reprend après la dernière semaine faite).
  docker compose run --rm -T -e CHARGE_JOURS -e CHARGE_TIERS -e CHARGE_DISTANCE -e CHARGE_RATTRAPAGE odoo \
    odoo shell -d charge --no-http --log-level=warn < scripts/lib/charge_pharmacie_lots17_19.py
  exit 0
fi
if [ "${1:-}" = "--lots-21-27" ]; then
  # Lot 31 (D133) : trois mois d'équipes et pointages, ventes à vérifier, équilibrage, prix, sur la base existante
  # (modules installés avant par scripts/mettre_a_jour.sh), un seul processus. Relançable (étapes notées).
  docker compose run --rm -T -e CHARGE_JOURS -e CHARGE_VENTES_CONSEIL odoo \
    odoo shell -d charge --no-http --log-level=warn < scripts/lib/charge_pharmacie_lots21_27.py
  exit 0
fi
if [ "${1:-}" = "--lots-30-32" ]; then
  # Lot 33 (D148) : trois mois de règlements de dettes, ventes et relevés KHQR, déstockage, sur la base existante
  # (modules installés avant par scripts/mettre_a_jour.sh), un seul processus. Relançable (étapes notées).
  docker compose run --rm -T -e CHARGE_JOURS -e CHARGE_KHQR odoo \
    odoo shell -d charge --no-http --log-level=warn < scripts/lib/charge_pharmacie_lots30_32.py
  exit 0
fi
if [ "${1:-}" = "--lot-34" ]; then
  # Lot 36 (D155) : patients (âge, grossesse, allaitement), interactions et contre-indications des médicaments,
  # commandes à distance prêtes avec leurs lots mis de côté, sur la base existante (modules mis à jour avant par
  # scripts/mettre_a_jour.sh). Relançable (étapes notées).
  docker compose run --rm -T -e CHARGE_COMMANDES_PRETES odoo \
    odoo shell -d charge --no-http --log-level=warn < scripts/lib/charge_pharmacie_lot34.py
  exit 0
fi
if [ -n "${CHARGE_PROFIL:-}" ]; then
  CHARGE_ETAPE=tout shell
  exit 0
fi

echo "Pharmacies, médicaments, stock d'ouverture…"
CHARGE_ETAPE=preparation shell

# Les pharmacies réparties entre les processus (un processus garde les deux caisses de Phnom Penh seul).
mapfile -t CODES < <(psql_charge -d charge -tAc "SELECT code FROM chantrea_pharmacie ORDER BY id")
PROCESSUS="${CHARGE_PROCESSUS:-5}"
JOURNAUX="${TMPDIR:-/tmp}/charge_pharmacie"
mkdir -p "$JOURNAUX"
pids=()
for ((n = 0; n < PROCESSUS; n++)); do
  groupe=()
  for ((i = n; i < ${#CODES[@]}; i += PROCESSUS)); do groupe+=("${CODES[$i]}"); done
  [ ${#groupe[@]} -gt 0 ] || continue
  liste=$(IFS=,; echo "${groupe[*]}")
  echo "Processus $((n + 1)) : $liste (journal $JOURNAUX/$n.log)"
  CHARGE_ETAPE=ventes CHARGE_CODES="$liste" shell > "$JOURNAUX/$n.log" 2>&1 &
  pids+=($!)
done
echec=0
for pid in "${pids[@]}"; do wait "$pid" || echec=1; done
tail -n 3 "$JOURNAUX"/*.log
[ "$echec" = 0 ] || { echo "Un processus a échoué : voir $JOURNAUX/*.log (relancer reprend où il s'est arrêté)."; exit 1; }
CHARGE_ETAPE=fin shell
