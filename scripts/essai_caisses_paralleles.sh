#!/usr/bin/env bash
# Trois caisses d'une même pharmacie rejouent leur file en même temps (lot 23, D115) : aucune vente perdue ni
# en double, stock exact ; avec le déstockage (lot 33, D148), des ventes d'un lot dont la remise a été arrêtée pendant
# la coupure, reliées à la remise et signalées ; avec le stock mis de côté (lot 36, D155), une commande à distance
# prête pendant la coupure et un médicament contre-indiqué approuvé. Travaille sur une COPIE jetable de la base « pharmacie_test » (créée par
# scripts/tests.sh --profil pharmacie), ou d'une autre base avec --base, supprimée à la fin.
#   scripts/essai_caisses_paralleles.sh [ventes par caisse, 40 par défaut]
#   CHANTREA_ENV=.env.charge scripts/essai_caisses_paralleles.sh --base charge [ventes]   # base de charge (lot 31)
# Avec --base, le serveur Odoo du projet est arrêté pendant la copie (une base ne se copie pas pendant qu'on s'en
# sert), puis relancé.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh
choisir_profil pharmacie >/dev/null
SOURCE="pharmacie_test"
if [ "${1:-}" = "--base" ]; then
  SOURCE="$2"
  shift 2
fi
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
if [ "$SOURCE" != "pharmacie_test" ]; then
  docker compose stop odoo >/dev/null 2>&1 || true
fi
debut=$(date +%s)
$PG "CREATE DATABASE ${COPIE} TEMPLATE ${SOURCE}" >/dev/null
echo "==> Copie de ${SOURCE} : $(( $(date +%s) - debut )) s"
if [ "$SOURCE" != "pharmacie_test" ]; then
  docker compose start odoo >/dev/null 2>&1 || true
fi

coque() {  # coque MODE [CAISSE]
  docker compose run --rm -T -v "$ESSAI:/essai" -e MODE="$1" -e CAISSE="${2:-0}" -e VENTES="$VENTES" odoo \
    odoo shell -d "$COPIE" --no-http --log-level=warn < scripts/lib/essai_caisses_paralleles.py
}
echo "==> Préparation (pharmacie, 3 caisses, un médicament en un seul lot)"
coque preparer | grep -E "PREPARE|Error|Traceback"
echo "==> Coupure : les caisses vendent hors ligne ; entre-temps, la remise de déstockage du second lot est arrêtée et"
echo "    une commande à distance met de côté 90 des 100 unités d'un troisième lot"
coque arreter | grep -E "ARRET|Error|Traceback" || true
echo "==> Trois caisses vendent en même temps ($VENTES ventes chacune, par paquets de 10)"
debut=$(date +%s)
for caisse in 0 1 2; do
  coque vendre "$caisse" 2>&1 | grep -E "CAISSE|Error|Traceback" &
done
wait
echo "==> Ventes des trois caisses : $(( $(date +%s) - debut )) s"
echo "==> Vérification"
# Pas de « tee /dev/stderr » : redirigé vers un fichier, il le rouvrirait et l'effacerait.
resultat=$(coque verifier | grep -E "VERIFICATION|Error|Traceback" || true)
echo "$resultat"
grep -q "VERIFICATION: ok" <<<"$resultat"
