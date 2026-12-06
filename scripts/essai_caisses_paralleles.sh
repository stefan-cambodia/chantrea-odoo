#!/usr/bin/env bash
# Trois caisses d'une même pharmacie rejouent leur file en même temps (lot 23, D115) : aucune vente perdue ni
# en double, stock exact. Travaille sur une COPIE jetable de la base « pharmacie_test » (créée par
# scripts/tests.sh --profil pharmacie), supprimée à la fin.
#   scripts/essai_caisses_paralleles.sh [ventes par caisse, 40 par défaut]
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh
choisir_profil pharmacie >/dev/null
SOURCE="pharmacie_test"
COPIE="pharmacie_parallele"
VENTES="${1:-40}"
PG="docker compose exec -T db psql -U ${POSTGRES_USER:-odoo} -d postgres -tAc"

ESSAI=$(mktemp -d)
chmod 777 "$ESSAI"   # partagé avec les conteneurs (utilisateur odoo)
supprimer_copie() { $PG "DROP DATABASE IF EXISTS ${COPIE}" >/dev/null 2>&1 || true; }
nettoyer() { supprimer_copie; docker compose run --rm -T -v "$ESSAI:/essai" --entrypoint sh odoo -c "rm -rf /essai/*" >/dev/null 2>&1 || true; rm -rf "$ESSAI"; }
trap nettoyer EXIT
docker compose up -d db >/dev/null
supprimer_copie
$PG "CREATE DATABASE ${COPIE} TEMPLATE ${SOURCE}" >/dev/null

coque() {  # coque MODE [CAISSE]
  docker compose run --rm -T -v "$ESSAI:/essai" -e MODE="$1" -e CAISSE="${2:-0}" -e VENTES="$VENTES" odoo \
    odoo shell -d "$COPIE" --no-http --log-level=warn < scripts/lib/essai_caisses_paralleles.py
}
echo "==> Préparation (pharmacie, 3 caisses, un médicament en un seul lot)"
coque preparer | grep -E "PREPARE|Error|Traceback"
echo "==> Trois caisses vendent en même temps ($VENTES ventes chacune, par paquets de 10)"
for caisse in 0 1 2; do
  coque vendre "$caisse" 2>&1 | grep -E "CAISSE|Error|Traceback" &
done
wait
echo "==> Vérification"
coque verifier | grep -E "VERIFICATION|Error|Traceback" | tee /dev/stderr | grep -q "VERIFICATION: ok"
