#!/usr/bin/env bash
# Met à jour les modules dans la base après un changement de code
# (module maison modifié, ou sous-module OCA avancé à un nouveau commit).
# Usage :
#   scripts/mettre_a_jour.sh                     # met à jour tous les modules et installe ceux
#                                                # ajoutés depuis à la liste du profil
#   scripts/mettre_a_jour.sh chantrea_parc,...   # seulement ceux-là (-u)
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh
DB="${ODOO_DB_NAME:-chantrea}"
MODULES="${1:-all}"

git submodule update --init
docker compose build odoo

# Modules pas encore installés dans la base (nouveau module livré avec le code) : -u ne les installe pas,
# il faut -i. Sans argument : ceux de la liste du profil ; sinon : ceux qui sont nommés.
A_INSTALLER=""
docker compose up -d --wait db >/dev/null
INSTALLES=$(docker compose exec -T db psql -U "${POSTGRES_USER:-odoo}" -d "$DB" -tA \
  -c "SELECT name FROM ir_module_module WHERE state = 'installed'")
if [ "$MODULES" = all ]; then
  DEMANDES=$(modules_du_profil)
else
  DEMANDES="$MODULES"
fi
for module in $(tr , ' ' <<<"$DEMANDES"); do
  grep -qx "$module" <<<"$INSTALLES" || A_INSTALLER="${A_INSTALLER:+$A_INSTALLER,}$module"
done
[ -z "$A_INSTALLER" ] || echo "Modules à installer (pas encore dans la base) : $A_INSTALLER"

docker compose stop odoo
docker compose run --rm -T odoo odoo -d "$DB" ${A_INSTALLER:+-i "$A_INSTALLER"} -u "$MODULES" \
  --stop-after-init --no-http
docker compose up -d
scripts/verifier_modules.sh
