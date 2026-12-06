#!/usr/bin/env bash
# Guides utilisateur des pharmacies (lot 22, D108-D111) : captures de la démo locale puis PDF.
# Usage : CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh              # PDF seulement (captures existantes)
#         CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures   # captures refaites, puis PDF
#         CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures caissier   # un rôle seulement
# Sources : docs/pharmacy/guides/<langue>/<guide>.html ; captures (non commitées) : docs/pharmacy/guides/captures/ ;
# PDF : addons/chantrea_pharmacie_guides/guides/<guide>_<langue>.pdf (commités).
# Les captures modifient la démo (ouverture de caisse, ventes, pointages) : jamais sur un serveur.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/lib/env.sh

if [ "${DOMAINE:-}" != "localhost" ] || [ "$PROFIL" != pharmacie ]; then
  echo "Refusé : les guides se font sur la démo pharmacie locale (CHANTREA_ENV=.env.pharmacie)."
  exit 1
fi

GUIDES=docs/pharmacy/guides
SORTIE=addons/chantrea_pharmacie_guides/guides
mkdir -p "$SORTIE"

if [ "${1:-}" = "--captures" ]; then
  shift
  # Playwright du poste (outil de rédaction, D109) ; mots de passe de la démo lus dans le fichier de réglages.
  python3 scripts/lib/captures_guides.py "$@"
fi

# wkhtmltopdf de l'image Odoo (polices khmères comprises), dans un seul conteneur.
TRAVAIL=$(mktemp -d)
chmod 777 "$TRAVAIL"
trap 'rm -rf "$TRAVAIL"' EXIT
docker compose run --rm -T -v "$PWD/$GUIDES:/guides:ro" -v "$TRAVAIL:/sortie" --entrypoint sh odoo -c '
  set -e
  for source in /guides/en/*.html /guides/km/*.html; do
    [ -e "$source" ] || continue
    langue=$(basename "$(dirname "$source")")
    nom=$(basename "$source" .html)
    options="--quiet --enable-local-file-access --encoding utf-8 --print-media-type --page-size A4
             --margin-top 16mm --margin-bottom 18mm --margin-left 15mm --margin-right 15mm
             --image-quality 80 --dpi 96"  # 110 : espaces perdus avant un mot en gras (QtWebKit)
    case "$nom" in
      fiche_*) ;;
      *) options="$options --footer-font-name Noto\ Sans --footer-font-size 8 --footer-spacing 4
                  --footer-right [page]/[topage]" ;;
    esac
    eval wkhtmltopdf $options "$source" "/sortie/${nom}_${langue}.pdf"
    echo "  ${nom}_${langue}.pdf"
  done
' 2>&1 | grep -v "Container\|QStandardPaths"
cp "$TRAVAIL"/*.pdf "$SORTIE"/
ls -la "$SORTIE"
