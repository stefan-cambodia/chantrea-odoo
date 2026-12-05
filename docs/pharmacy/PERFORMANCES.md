# Performances des modules pharmacie (lot 16, D81)

## Base de charge

Taille visée (D81) : un client de **10 pharmacies**, **2 ans de ventes**, environ **1 500 médicaments**.

```bash
cp .env.charge.example .env.charge        # puis remplir les mots de passe (projet Compose « charge », port 8445)
CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh     # quelques heures, relançable
CHANTREA_ENV=.env.charge scripts/mesures_pharmacie.sh    # mesures, rien n'est modifié
```

`scripts/lib/charge_pharmacie.py` part des données de base de la démo (deux pharmacies, utilisateurs),
ajoute 8 pharmacies (une caisse chacune) et des médicaments (quatre marques par nom générique, popularité
très inégale), un stock d'ouverture par lot, puis les ventes de chaque jour, envoyées comme par la caisse
(`sync_from_ui`), avec des ordonnances pour une partie des médicaments sur ordonnance, et tous les 14 jours
une commande au grossiste reçue avec de nouveaux lots. Sur les 90 derniers jours, une session par caisse et
par jour ; avant, une session par semaine (même nombre de ventes, génération plusieurs fois plus rapide :
la clôture coûte par produit vendu). Cinq processus en parallèle, chacun pour ses pharmacies.

## Mesures

`scripts/lib/mesures_pharmacie.py`, avec les droits du manager (toutes les pharmacies cochées), chaque
mesure deux fois : à froid (caches d'Odoo vidés) puis à chaud, côté serveur (le navigateur ajoute
l'affichage). Objectifs (D81) : un écran ou une analyse en moins de 2 s, la caisse chargée en moins de
10 s, une tâche planifiée quotidienne en moins d'une minute.


## Base mesurée (05/12/2026)

La génération a été arrêtée au bout d'environ 8 mois d'historique (la mémoire du poste de développement
était à bout ; ton choix : mesurer sur ce qui existe), puis ses dates décalées pour qu'elle finisse la veille
de la mesure (les écrans regardent les 30 ou 90 derniers jours, d'après l'horloge de PostgreSQL).

| Table | Lignes |
|---|---|
| Ventes de caisse (`pos_order`) | 108 266 |
| Lignes de vente | 173 137 |
| Mouvements de stock / lignes | 140 593 / 221 780 |
| Lots / quants | 48 643 / 139 922 |
| Lignes de commandes fournisseur | 33 601 |
| Délivrances (ordonnances, dérogations) | 16 462 |
| Taille de la base | 1,7 Go |

Les fenêtres des écrans (30 et 90 jours, 13 mois pour la saison et les prix) sont pleines ; sur 2 ans
d'historique, seules les tables grossissent, pas ce que lit un écran.

## Résultats

Côté serveur, à chaud, avec les droits du manager ; « avant » : version du lot 15.

| Mesure | Avant | Après | Objectif |
|---|---|---|---|
| Couverture du stock, une pharmacie (liste) | 1,7 s | 0,9 s | 2 s |
| Couverture du stock, toutes les pharmacies | 1,8 s | 1,1 s | 2 s |
| À commander, toutes les pharmacies | 3,5 s | 1,0 s | 2 s |
| Valeur du stock par pharmacie (écran groupé) | 47 s | 0,05 s | 2 s |
| Risque de péremption | 0,03 s | 0,03 s | 2 s |
| Registre des stupéfiants, un mois | 0,07 s | 0,05 s | 2 s |
| Prix fournisseurs | 0,3 s | 0,2 s | 2 s |
| Médicaments à marge faible | 4,4 s | 1,5 s | 2 s |
| Commande fournisseur ouverte (104 lignes, alertes) | 0,5 s | 0,4 s | 2 s |
| Achat groupé : *Fill from needs*, 10 pharmacies (1 004 lignes) | 4,0 s | 2,2 s | 10 s |
| Tableau de bord, une pharmacie, mois | 11,5 s | 0,8 s | 2 s |
| Tableau de bord, toutes les pharmacies, mois | 43 s | 2,0 s | 2 s |
| Tableau de bord, toutes les pharmacies, année | 49 s | 2,1 s | 2 s |
| Analyse des ventes, 12 mois par mois et caisse | 1,6 s | 1,6 s | 2 s |
| Listes des sessions, des ventes | 0,02 s | 0,02 s | 2 s |
| Chargement de la caisse (1 500 médicaments, 7 187 enregistrements) | 9,0 s | 2,8 s | 10 s |
| Renvoi de 20 ventes par une caisse (hors ligne puis reconnectée) | 0,33 s par vente | 0,28 s par vente | — |
| Tâche : péremptions, quarantaine, risque | 13 s | 9 s | 60 s |
| Tâche : règles de réapprovisionnement (première fois, 15 000 lignes) | 64 s | 20 s | 60 s |
| Tâche : résumé hebdomadaire | 49 s | 4 s | 60 s |
| Autres tâches (dépôts, avoirs, relances, retours) | < 1 s | < 1 s | 60 s |

## Corrections

- **Valeur du stock** (tableau de bord, résumé du lundi, écran *Stock value by pharmacy*) : Odoo calcule la
  valeur d'un quant en Python, quant par quant (champ non stocké de `stock_account`). Au coût standard ou moyen
  (le réglage des pharmacies), elle vaut quantité × coût du produit dans la branche : quantités regroupées
  par produit pour le tableau de bord, vue SQL `chantrea.valeur.stock` pour l'écran. Les tests vérifient que
  la valeur est la même que celle d'Odoo. Un produit au coût FIFO garde le calcul d'Odoo dans le tableau de
  bord ; l'écran, lui, suppose le coût standard ou moyen.
- **Couverture du stock** (vue SQL) : emplacements de chaque pharmacie précalculés puis joints par
  identifiant, date des mouvements comparée à l'horloge directement (index utilisable), mouvements en attente
  lus par leurs états, facteurs de saison calculés une fois même quand la liste est filtrée sur une pharmacie,
  « à commander » calculé dans la vue (filtré par la base en une lecture au lieu de trois). Résultat comparé
  ligne par ligne avec l'ancienne vue : identique.
- **Caisse** (`chantrea_caisse`, commun avec Chantrea Systems) : les noms des produits dans chaque langue du
  ticket étaient lus produit par produit (4 590 requêtes) ; ils le sont langue par langue (87 requêtes).
- **Marge faible** : prix de vente hors taxes calculé une fois par médicament, sans calcul de taxes quand
  elles s'ajoutent au prix.
- **Règles de réapprovisionnement** : une lecture de la couverture pour toutes les pharmacies, créations en
  un lot, écritures groupées par valeurs.

## Limites

- Mesures sur le poste de développement (22 cœurs), un utilisateur à la fois : la charge de plusieurs caisses
  et utilisateurs simultanés n'est pas mesurée.
- Historique de 8 mois au lieu de 2 ans (voir plus haut), entièrement en sessions hebdomadaires : la
  génération s'est arrêtée avant d'arriver aux 90 derniers jours, quotidiens. Même nombre de ventes, sept
  fois moins de sessions : la liste des sessions est plus courte qu'en vrai, sans effet sur les autres écrans.
- Le tableau de bord de toutes les pharmacies sur l'année reste à 2,1 s (graphique des 13 derniers mois lu
  dans les lignes de vente).
- Le renvoi d'une vente par la caisse coûte 0,28 s côté serveur : une caisse restée hors ligne une journée
  (100 ventes) se resynchronise en une demi-minute environ.
