#!/usr/bin/env bash
# Charge les données de DÉMONSTRATION d'une base pharmacie (deux pharmacies, trois caisses,
# trois utilisateurs, une vingtaine de médicaments et leurs lots) dans la base LOCALE.
# Usage : CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh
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

docker compose run --rm -T odoo odoo shell -d "${ODOO_DB_NAME}" --no-http --log-level=warn \
  < scripts/lib/donnees_demo_pharmacie.py
