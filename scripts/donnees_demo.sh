#!/usr/bin/env bash
# Charge les données de DÉMONSTRATION dans la base LOCALE et produit des PDF
# de test dans demo-pdf/. Ne jamais lancer sur le serveur.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh

if [ "$PROFIL" != chantrea ]; then
  echo "Refusé : ces données de démo sont celles de Chantrea Systems (profil « $PROFIL »)."
  exit 1
fi

if [ "${DOMAINE:-}" != "localhost" ]; then
  echo "Refusé : DOMAINE n'est pas « localhost ». Les données de démo sont réservées au poste local."
  exit 1
fi

mkdir -p demo-pdf && chmod 777 demo-pdf
# Les deux scripts s'exécutent dans le même « odoo shell » : le second reprend les produits,
# taxes et réglages du premier (clients par combinaison de langues, PDF dans demo-pdf/langues/).
# Photos des produits : scripts/lib/images_demo/ (sources et licences dans CREDITS.md).
cat scripts/lib/donnees_demo.py scripts/lib/donnees_demo_langues.py | \
  docker compose run --rm -T -v "$PWD/demo-pdf:/sortie" -v "$PWD/scripts/lib/images_demo:/images_demo:ro" odoo \
  odoo shell -d "${ODOO_DB_NAME:-chantrea}" --no-http --log-level=warn
