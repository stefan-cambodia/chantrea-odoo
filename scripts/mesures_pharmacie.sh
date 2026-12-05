#!/usr/bin/env bash
# Mesures des écrans et tâches lourds sur la base de CHARGE (lot 16, D81) ; résultat à reporter dans
# docs/pharmacy/PERFORMANCES.md. Rien n'est modifié dans la base.
#   CHANTREA_ENV=.env.charge scripts/mesures_pharmacie.sh
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh
[ "${DOMAINE:-}" = localhost ] || { echo "Refusé : réservé au poste local (DOMAINE=localhost)."; exit 1; }
[ "${ODOO_DB_NAME:-}" = charge ] || { echo "Refusé : seulement dans la base « charge » (ODOO_DB_NAME=charge)."; exit 1; }
docker compose run --rm -T odoo odoo shell -d charge --no-http --log-level=warn < scripts/lib/mesures_pharmacie.py
