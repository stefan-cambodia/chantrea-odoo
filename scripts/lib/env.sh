# À sourcer depuis la racine du dépôt : lit les réglages et le profil de la base.
#
# Réglages : .env, ou le fichier nommé par CHANTREA_ENV (ex. CHANTREA_ENV=.env.pharmacie pour la
# base de démonstration « pharmacie » du poste local, projet Compose séparé). Les variables sont
# exportées : docker compose les utilise en priorité (COMPOSE_PROJECT_NAME, ports, mots de passe).
#
# Profil (PROFIL dans le fichier de réglages, « chantrea » par défaut) :
#   chantrea  : la base de Chantrea Systems (scripts/modules.txt) ;
#   pharmacie : la base d'un client pharmacie (scripts/modules_pharmacie.txt).
ENV_FICHIER="${CHANTREA_ENV:-.env}"
[ -f "$ENV_FICHIER" ] || { echo "Fichier $ENV_FICHIER absent : cp .env.example .env puis le remplir."; exit 1; }
set -a; . "./$ENV_FICHIER"; set +a

choisir_profil() {
  PROFIL="$1"
  case "$PROFIL" in
    chantrea)  MODULES_FICHIER=scripts/modules.txt;           SOCIETE_NOM_DEFAUT="Chantrea Systems" ;;
    pharmacie) MODULES_FICHIER=scripts/modules_pharmacie.txt; SOCIETE_NOM_DEFAUT="Pharmacy" ;;
    *) echo "PROFIL inconnu : « $PROFIL » (chantrea ou pharmacie)."; exit 1 ;;
  esac
  # Nom de la société créée par config_initiale.py (réglable dans le fichier de réglages).
  SOCIETE_NOM="${SOCIETE_NOM:-$SOCIETE_NOM_DEFAUT}"
  export PROFIL MODULES_FICHIER SOCIETE_NOM
}
choisir_profil "${PROFIL:-chantrea}"

# Modules à installer (une ligne par module dans le fichier du profil), séparés par des virgules.
modules_du_profil() { grep -vE '^\s*(#|$)' "$MODULES_FICHIER" | paste -sd, -; }
# Modules maison du profil (chantrea_*).
modules_maison_du_profil() { grep -E '^\s*chantrea_' "$MODULES_FICHIER" | tr -d ' ' | paste -sd, -; }
