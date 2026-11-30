#!/usr/bin/env bash
# Lance les tests automatiques des modules maison dans une base SÉPARÉE
# (« <base>_test »), jamais dans la base de travail.
# Usage :
#   scripts/tests.sh                       # recrée la base de test de zéro (installation complète, ~6 min)
#   scripts/tests.sh --rapide              # réutilise la base de test existante (mise à jour seulement)
#   scripts/tests.sh --profil pharmacie    # base d'un client pharmacie (« pharmacie_test »), voir scripts/lib/env.sh
# Les options se combinent : scripts/tests.sh --profil pharmacie --rapide
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh
# Image de test (Chrome for Testing pour les tours de caisse, D28) : jamais celle du serveur.
export COMPOSE_FILE="${COMPOSE_FILE:-docker-compose.yml}:docker-compose.test.yml"

RAPIDE=0
while [ $# -gt 0 ]; do
  case "$1" in
    --rapide) RAPIDE=1 ;;
    --profil) shift; SOCIETE_NOM=""; choisir_profil "${1:-}" ;;
    *) echo "Option inconnue : $1"; exit 1 ;;
  esac
  shift
done

if [ "$PROFIL" = chantrea ]; then
  DB="${ODOO_DB_NAME:-chantrea}_test"
else
  DB="${PROFIL}_test"
fi
MODULES_MAISON=$(modules_maison_du_profil)
TAGS=$(echo "$MODULES_MAISON" | sed 's/[^,]*/\/&/g')
echo "Profil « $PROFIL », base « $DB », modules : $MODULES_MAISON"

run() {
  local options=()
  while [ "${1:-}" = "-e" ]; do options+=("$1" "$2"); shift 2; done
  docker compose run --rm -T "${options[@]}" odoo "$@"
}
existe() {
  docker compose exec -T db psql -U "${POSTGRES_USER:-odoo}" -d postgres -tAc \
    "SELECT 1 FROM pg_database WHERE datname='${DB}'" | grep -q 1
}

docker compose build -q odoo
docker compose up -d db

if [ "$RAPIDE" = 1 ] && existe; then
  # -i installe un module maison encore absent, -u met à jour les autres.
  ACTION=(-i "$MODULES_MAISON" -u "$MODULES_MAISON")
else
  if existe; then
    docker compose exec -T db dropdb -U "${POSTGRES_USER:-odoo}" "$DB"
  fi
  run odoo -d "$DB" -i base --load-language=fr_FR --stop-after-init --no-http
  run -e SOCIETE_NOM odoo shell -d "$DB" --no-http < scripts/lib/config_initiale.py
  ACTION=(-i "$(modules_du_profil)")
fi

# Calculs JavaScript purs (riels, khmer…), avec le Node de l'image Odoo.
DOSSIERS_JS=()
for module in ${MODULES_MAISON//,/ }; do
  if compgen -G "addons/$module/tests/*.test.mjs" > /dev/null; then
    DOSSIERS_JS+=("/opt/chantrea/addons/$module/tests/")
  fi
done
if [ "${#DOSSIERS_JS[@]}" -gt 0 ]; then
  echo "Tests JavaScript (Node) :"
  if ! SORTIE_JS=$(docker compose run --rm -T --entrypoint node odoo --test "${DOSSIERS_JS[@]}" 2>&1); then
    echo "$SORTIE_JS"
    echo "ÉCHEC : tests JavaScript"
    exit 1
  fi
  echo "$SORTIE_JS" | grep -E "^# (tests|pass|fail)"
fi

JOURNAL=$(mktemp)
# Serveur web actif (tests des pages de l'espace client et de la caisse), un seul processus,
# et filtre de base adapté à la base de test.
run odoo -d "$DB" "${ACTION[@]}" --test-enable --test-tags "$TAGS" \
  --workers=0 --db-filter="^${DB}\$" --stop-after-init 2>&1 | tee "$JOURNAL" | grep -E "Running tests|tests in|FAIL|ERROR|WARNING|Traceback|^\s+File|Error:" || true

echo
NB=$(grep -c " Starting Test" "$JOURNAL" || true)
if grep -qE "(FAIL|ERROR): Test| (ERROR|CRITICAL) [^ ]+ odoo\.(addons\.chantrea|tests|modules)" "$JOURNAL"; then
  echo "ÉCHEC : voir le détail ci-dessus (journal complet : $JOURNAL)"
  exit 1
fi
if [ "$NB" -eq 0 ]; then
  echo "ÉCHEC : aucun test n'a été exécuté (journal complet : $JOURNAL)"
  exit 1
fi
NB_AVERTISSEMENTS=$(grep -cE " WARNING [^ ]+ odoo\.addons\.chantrea" "$JOURNAL" || true)
grep -E "odoo.tests.stats" "$JOURNAL" | sed -E 's/^.*odoo.tests.stats: //'
echo "Tests réussis : $NB tests exécutés, aucun échec ; avertissements des modules maison : $NB_AVERTISSEMENTS."
