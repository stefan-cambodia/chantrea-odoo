# chantrea-odoo — repères pour Claude

Odoo **19.0 Community** auto-hébergé avec Docker (image `odoo:19.0` épinglée), pour Chantrea Systems
(Kampot, Cambodge) et, sur la branche `feature/pharmacy`, des modules pour des pharmacies clientes
(base séparée par client, voir `docs/pharmacy/`). Réponses à l'utilisateur en français.

## Règles

- Ne jamais modifier Odoo ni les dépôts OCA (`oca/`, sous-modules épinglés) : héritage uniquement
  (`_inherit`, xpath, `patch()` OWL). Défauts corrigés par héritage : `docs/CORRECTIFS_OCA.md`.
- Aucune nouvelle dépendance (module tiers, bibliothèque Python/JS, fichier tiers) sans accord.
- Commits petits et explicites, en français. Ne pas pousser ni fusionner sans demande
  (`developpement` = travail courant, `main` = jamais sans demande explicite).
- Avant d'étendre un modèle ou un composant, lire le source Odoo 19 (les API ont changé depuis 16-18).

## Conventions des modules maison (`addons/chantrea_*`)

- Manifest : `"version": "19.0.1.0.0"`, `"author": "Chantrea Systems"`, licence `LGPL-3`
  (`AGPL-3` si le module dépend d'un module OCA AGPL). Résumé du manifest en français.
- Identifiants Python/XML, commentaires et docstrings **en français** ; champs ajoutés aux modèles
  Odoo préfixés `chantrea_` ; modèles propres `chantrea.xxx`. Libellés (`string`, `help`, vues)
  **en anglais**, traduits dans `i18n/fr.po` et `i18n/km.po` (plus `ru.po`, `zh_CN.po` pour l'espace client).
- Vues Odoo 19 : `<list>`, `invisible`/`readonly`/`required` en expressions (jamais `attrs`).
  Contraintes SQL : `models.Constraint(...)` ; index : `models.Index(...)`.
  Groupes : `res.groups.privilege` + `res.groups` (voir `chantrea_base/security/chantrea_groupes.xml`).
- Caisse : champs chargés par `_load_pos_data_fields` / `_load_pos_data_models` (`pos.load.mixin`),
  patchs `@web/core/utils/patch`, assets dans `point_of_sale._assets_pos`.
- Tests : `TransactionCase` / `HttpCase` taggés `("post_install", "-at_install", "chantrea")`.
  Calculs JS purs testés avec Node (`addons/chantrea_caisse/tests/*.test.mjs`).
- Pas de `print` : `_logger = logging.getLogger(__name__)`. Un README par module.

## Commandes

```bash
scripts/tests.sh --rapide          # tests des modules maison, base « chantrea_test » réutilisée
scripts/tests.sh                   # idem sur une base neuve (~6 min)
scripts/tests.sh --profil pharmacie [--rapide]   # base d'un client pharmacie (« pharmacie_test »)
CHANTREA_ENV=.env.pharmacie scripts/mettre_a_jour.sh chantrea_xxx   # démo pharmacie locale (https://localhost:8444)
scripts/mettre_a_jour.sh chantrea_xxx[,chantrea_yyy]   # -u dans la base de travail « chantrea »
docker compose logs -f odoo
docker compose run --rm -T odoo odoo shell -d chantrea --no-http < script.py
```

- Profils (`scripts/lib/env.sh`) : `chantrea` (`scripts/modules.txt`) ou `pharmacie`
  (`scripts/modules_pharmacie.txt`). Les modules pharmacie ne dépendent que de `chantrea_kh`,
  `chantrea_kh_facture`, `chantrea_caisse`, jamais de `chantrea_base` ni des modules OCA.
- Source Odoo 19 consultable : `docker compose exec odoo ls /usr/lib/python3/dist-packages/odoo/addons`
  (copier ce qu'il faut lire avec `docker compose cp odoo:<chemin> <dossier temporaire>`).
- `scripts/tests.sh` utilise l'image de **test** (`docker-compose.test.yml`, étape « test » du
  Dockerfile : Chrome for Testing épinglé pour les tours de caisse) ; l'image du serveur n'a pas de navigateur.
- Après une modification JS/XML de la caisse : `docker compose restart odoo` (sinon l'ancien
  paquet `point_of_sale.assets_prod` reste servi).
- Odoo local : <https://localhost:8443> (certificat Caddy local) ; courriels et codes 2FA : Mailpit
  <http://localhost:8025>. Le shell est zsh : `$VAR` n'est pas découpé en mots.
- `.env` contient les secrets : ne jamais le lire à voix haute, le commiter ni le copier ailleurs.
