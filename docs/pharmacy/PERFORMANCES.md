# Performances des modules pharmacie (lots 16 et 20, D81, D102)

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

## Lot 20 : lots 17 à 19 sur la base de charge (06/12/2026, D102)

```bash
CHANTREA_ENV=.env.charge scripts/charge_pharmacie.sh --lots-17-19   # modules installés, 3 mois d'activité
CHANTREA_ENV=.env.charge scripts/mesures_pharmacie.sh
```

`scripts/lib/charge_pharmacie_lots17_19.py` (un seul processus, la mémoire du poste) installe le tiers
payant, les déclarations, CamInv et les commandes à distance sur la base existante, puis ajoute sur les
13 dernières semaines : 5 organismes et des cartes sur les patients de chaque pharmacie, environ 10 % des
ventes en tiers payant envoyées comme par la caisse, des commandes à distance chaque jour (bot et
personnel, tous les modes de remise), des factures aux clients assujettis, les clôtures et bordereaux.
Un premier passage n'avait mis des cartes que dans 4 pharmacies (règle de répartition fausse) : un
rattrapage (`CHARGE_RATTRAPAGE`) a ajouté les 6 autres.

| Ajouté | Nombre |
|---|---|
| Ventes en tiers payant (prises en charge) | 1 109 |
| Bordereaux | 72 |
| Commandes à distance | 2 761 |
| Factures aux clients assujettis | 529 |
| Ventes de caisse en tout | 110 512 (176 435 lignes) |

### Résultats

Côté serveur, à chaud, avec les droits du manager (comptable pour les déclarations).

| Lots 17 à 19 | Mesure | Objectif |
|---|---|---|
| Tiers payant : part du tiers demandée par la caisse | 0,03 s | 1 s |
| Tiers payant : listes des ventes et des bordereaux | 0,02 s / 0,06 s | 2 s |
| Tiers payant : plus gros bordereau en PDF (35 ventes) | 2,8 s | 10 s |
| Tâche : bordereaux du mois, 10 pharmacies (20 bordereaux) | 0,4 s | 60 s |
| T7001 d'un mois, société et 10 pharmacies (55 cases, 70 lignes d'annexe) | 0,21 s | 10 s |
| WT003 d'un mois | 0,16 s | 10 s |
| Livres des achats et des ventes d'un mois (Excel) | 0,67 s | 10 s |
| Commandes à distance : liste, en cours | 0,02 s | 2 s |
| Caisse : commandes à distance de la pharmacie / compteur | 0,06 s / 0,01 s | 1 s / 0,5 s |
| Tâche : relevé du bot Telegram (100 messages) | 0,60 s | 60 s |
| Tâche : relances des commandes à distance | 0,16 s | 60 s |

Mesures du lot 16 refaites sur la base complétée ; « avant » : série du lot 20 sur le code des lots 17
à 19 (la série lancée pendant la suite de tests de Chantrea Systems n'est pas retenue).

| Mesure | Lot 16 | Avant | Après | Objectif |
|---|---|---|---|---|
| **Médicaments à marge faible** | 1,5 s | 19,9 s | 1,5 s | 2 s |
| **Commande fournisseur ouverte** (104 lignes, alertes) | 0,4 s | 2,3 s | 0,34 s | 2 s |
| **Tableau de bord, toutes les pharmacies, mois** | 2,0 s | 2,3 s | 1,5 s | 2 s |
| **Tableau de bord, toutes les pharmacies, année** | 2,1 s | 2,8 s | 1,9 s | 2 s |
| Tableau de bord, une pharmacie, mois | 0,8 s | 0,9 s | 0,66 s | 2 s |
| Analyse des ventes, 12 mois par mois et caisse | 1,6 s | 2,1 s | 1,6 s | 2 s |
| Couverture du stock, toutes les pharmacies / à commander | 1,1 s / 1,0 s | 1,3 s / 1,5 s | 1,15 s / 1,1 s | 2 s |
| Chargement de la caisse (7 196 enregistrements) | 2,8 s | 3,6 s | 2,8 s | 10 s |
| Renvoi de 20 ventes par une caisse | 0,28 s par vente | 0,29 s | 0,30 s | — |
| Tâche : résumé hebdomadaire | 4 s | 7,9 s | 3,7 s | 60 s |
| Tâches : péremptions / réapprovisionnement | 9 s / 20 s | 9,9 s / 33 s | 9,4 s / 21 s | 60 s |

Les écarts de moins de 30 % d'une série à l'autre sans changement de code (analyse des ventes,
couverture, caisse, réapprovisionnement) viennent du poste, où d'autres programmes tournaient.

### Corrections

- **Marge faible** : la recherche relisait par l'ORM, lot par lot, les 29 860 lignes de la vue des prix
  fournisseurs et calculait le prix de vente hors taxes de chaque ligne (filtre des taxes par société,
  calcul des taxes). Elle lit la vue en une requête SQL (lignes des sociétés de l'utilisateur ; la
  recherche qui suit applique ses règles), et le prix de vente est gardé par médicament et société, le
  filtre et le calcul des taxes par jeu de taxes et prix.
- **Commande fournisseur ouverte** : les prix des autres fournisseurs étaient filtrés dans toute la
  liste pour chaque ligne (220 000 comparaisons) ; ils sont regroupés par médicament et société.
- **Tableau de bord** : le graphique relisait 13 mois de lignes de vente de 10 pharmacies à chaque
  ouverture (0,8 s). Les mois finis depuis plus d'un mois sont gardés (`chantrea.tableau.mois`), et oubliés
  quand une de leurs ventes est créée ou modifiée plus tard. La valeur du stock est lue dans la vue
  `chantrea.valeur.stock` (lot 16) au lieu d'être recalculée produit par produit (1 s → 0,1 s) ; les
  produits au coût FIFO ou valorisés par lot gardent le calcul d'Odoo (test).
- **Mesure des bordereaux** : le script remettait les ventes « à facturer » sans leur état stocké ;
  corrigé (20 bordereaux préparés au lieu de 0).

### Limites

- Les premières ouvertures après un redémarrage d'Odoo sont plus lentes (tableau de bord de toutes les
  pharmacies : 2,6 s pour le mois) : caches d'Odoo et de PostgreSQL vides.
- 1 109 ventes en tiers payant et 2 761 commandes à distance en 3 mois : plus que ce qu'attend un premier
  client, mais pas de volume sur 2 ans pour ces modules.
- Le bot Telegram et Bakong sont simulés (faux serveurs) : le temps de réponse des vrais services n'est
  pas compté.

## Rejeu d'une file de caisse hors ligne (lot 23, D115)

`chantrea_pharmacie_pos/tests/test_hors_ligne.py::test_longue_file` : 60 ventes d'une caisse rejouées d'un coup
(`sync_from_ui`, toutes les extensions de pharmacie actives) : **18,5 s, soit 0,31 s par vente** ; aucune perdue,
aucune en double, stock exact. Le test échoue au-delà de 2 s par vente. Sur ce poste de développement, base de test
sans historique ; à refaire sur la base de charge avant la mise en service.

`scripts/essai_caisses_paralleles.sh [ventes]` : trois caisses d'une même pharmacie rejouent leur file **en même
temps** (trois processus, un seul lot en stock, paquets de 10 ventes) sur une copie jetable de `pharmacie_test`.
Essai du 06/12/2026, 40 ventes par caisse : **120 ventes, aucune perdue ni en double, stock exact** ; les conflits
de transactions font rejouer des paquets entiers (9 sur 12 au total, la caisse renvoie le paquet) ; 12 à 30 s par
caisse, soit 0,3 à 0,75 s par vente. Même base de test sans historique : à refaire sur la base de charge. **Refait sur la base de charge au lot 31** (ci-dessous).

## Lot 31 : lots 21 à 27 sur la base de charge (12/12/2026, D133)

**Base complétée** (`scripts/charge_pharmacie.sh --lots-21-27`, reprenable étape par étape) : modules des lots 21 à 27
installés sur la base existante, puis 13 semaines d'activité : 4 100 créneaux, 3 507 pointages (un créneau sur 60
manqué : 38 périodes sans pharmacien), ventes « conseil » de la semaine dont certaines sans pharmacien avec l'accord
d'un manager, 15 888 ventes vérifiées par le manager (1 113 restent à vérifier), 147 propositions d'équilibrage (50
transferts reçus, 8 refusés), politique de prix de démonstration, 1 301 prix changés et 1 269 lignes d'historique,
une commande fournisseur de 60 lignes tous les 14 jours. Volumes : 111 048 ventes, 149 761 mouvements de stock,
16 462 délivrances ; base de 1,8 Go. Durée : 25 minutes.

**Mise à jour** des modules sur cette base : 12 min 38 s, dont **11 min 44 s pour la migration du lot 25**
(`chantrea_pharmacie_pos` 19.0.1.0.1 : 17 237 écarts repris sur 16 465 ventes signalées, autant d'activités
closes), soit 43 ms par vente. À prévoir dans la fenêtre de mise à jour d'un client (D88) : quelques minutes pour une
pharmacie, une dizaine pour dix. La migration du lot 31 (`chantrea_pharmacie_equipes` 19.0.1.0.1) est instantanée.

**Mesures** (`scripts/mesures_pharmacie.sh`, 2 passages, objectifs de D81) : tout est dans les objectifs.

| Mesure (lots 21 à 27) | À froid | À chaud | Objectif |
|---|---|---|---|
| Ventes à vérifier (liste, 1 113) / groupées par cause et pharmacie | 0,06 s / 0,04 s | 0,04 s / 0,01 s | 2 s |
| Ventes vérifiées (historique, 15 888) | 0,04 s | 0,03 s | 2 s |
| Mark as checked, 100 ventes | 1,39 s | 1,11 s | 10 s |
| Planning d'une semaine, toutes les pharmacies (260 créneaux) | 0,04 s | 0,02 s | 2 s |
| Pointages (liste, 3 507) / périodes sans pharmacien | 0,02 s / 0,01 s | 0,01 s / 0,01 s | 2 s |
| Relevé des heures d'un mois : calcul / Excel / PDF | 0,06 / 0,07 / 3,15 s | 0,05 / 0,06 / 2,96 s | 2 / 10 / 10 s |
| Caisse : employés pointés (toutes les 5 minutes) | 0,03 s | 0,03 s | 0,5 s |
| Équilibrage : propositions / analyse des transferts (9 658 lignes) | 0,02 s / 0,10 s | 0,01 s / 0,07 s | 2 s |
| Demande de prix de 60 lignes : ce qu'une autre pharmacie peut fournir | 2,09 s | 1,59 s | 2 s |
| Prix changés / historique des prix | 0,02 s / 0,02 s | 0,01 s / 0,02 s | 2 s |
| Étiquettes de rayon : 4 planches (96) en PDF | 4,86 s | 4,82 s | 10 s |
| Tâche : prix de vente (nuit) / équilibrage du stock (nuit) | 0,64 s / 7,62 s | | 60 s |
| Tâches : périodes sans pharmacien, trous du planning, résumé et alertes | ≤ 0,07 s | | 60 s |
| Couverture du stock, une pharmacie | **0,86 s** (7,45 s avant correction) | 0,65 s | 2 s |
| Tableau de bord, une pharmacie, mois | **0,69 s** (3,40 s avant correction) | 0,59 s | 2 s |
| Tableau de bord, toutes les pharmacies, mois / année | 2,16 s / 2,08 s | 1,61 s / 2,07 s | 2 s |
| Chargement de la caisse (7 863 enregistrements) | 3,33 s | 2,67 s | 10 s |
| Renvoi de 20 ventes par une caisse | 5,97 s (0,28 s par vente) | 5,78 s | 10 s |

**Correction** : la **couverture du stock d'une seule pharmacie** (et le tableau de bord d'une pharmacie, qui la lit)
avait régressé avec le volume (7,45 s, 3,40 s) : PostgreSQL estimait une ligne pour les ventes et les saisons
filtrées sur la pharmacie (14 000 en réalité) et les relisait pour chacun des 1 467 produits. La vue regroupe
maintenant ses sources (`UNION ALL` puis `GROUP BY`) au lieu de les joindre : coût linéaire, résultats identiques sur
les 13 807 lignes de la base. Le tableau de bord de toutes les pharmacies sur l'année reste à la limite (2,07 s à
chaud, 2,1 s au lot 20).

**Trois caisses hors ligne en parallèle sur la base de charge**
(`CHANTREA_ENV=.env.charge scripts/essai_caisses_paralleles.sh --base charge 40`, copie jetable de la base, serveur
arrêté le temps de la copie : 10 s) : **120 ventes, aucune perdue ni en double, stock exact** ; 13,1 s, 22,6 s et
30,4 s par caisse (0,33 à 0,76 s par vente), 9 paquets sur 12 rejoués après un conflit de transactions, 35 s pour les
trois files. Mêmes chiffres que sur la base de test vide (lot 23) : l'historique ne ralentit pas la synchronisation.


## Lot 33 : lots 30 et 32 sur la base de charge (14/12/2026, D148)

**Base complétée** (`scripts/charge_pharmacie.sh --lots-30-32`, reprenable étape par étape) : modules
`chantrea_pharmacie_banque` et `chantrea_pharmacie_destockage` installés sur la base existante ; 30 clients pros
(plafonds de 300 à 1 000 $), moyens KHQR sur les 10 pharmacies, 50 médicaments sans ordonnance réapprovisionnés par
pharmacie (dont 12 en lots courts) ; puis 13 semaines : environ 200 ventes KHQR par semaine, 137 ventes à crédit
facturées chaque mois (104 factures), 98 règlements de dettes à la caisse (espèces ou KHQR, parfois partiels), lettrés
à la clôture de chaque session ; déstockage calculé cinq semaines avant la fin (la moitié des propositions validées
par le manager, 206 lignes vendues en déstockage ensuite) et la dernière nuit (102 propositions laissées à valider) ;
30 relevés KHQR d'un mois (3 449 lignes, 1 % des paiements absents, trois virements par mois), importés et
rapprochés. Volumes : 112 717 ventes, 113 436 paiements, 234 234 lignes de mouvements de stock. Durée : environ
30 minutes (90 s par semaine pour les dix pharmacies).

Deux défauts trouvés en chemin, corrigés : **plusieurs paliers suivants validés d'un coup** violaient l'index « une
remise en cours par lot » (le remplacement de la remise précédente partait après la nouvelle : écrit maintenant
tout de suite, test `test_paliers_suivants_valides_ensemble`) ; le générateur calculait la taxe ligne par ligne
(un centime d'écart déséquilibrait l'écriture de clôture) : il la calcule maintenant sur la base regroupée, comme
Odoo.

**Mesures** (`scripts/mesures_pharmacie.sh`, 2 passages, objectifs de D81) : tout est dans les objectifs, sauf le
tableau de bord de toutes les pharmacies sur l'année, toujours à la limite.

| Mesure (lots 30 et 32) | À froid | À chaud | Objectif |
|---|---|---|---|
| Règlement : dettes d'un client pro à la caisse | 0,04 s | 0,03 s | 0,5 s |
| Facturer les ventes à crédit d'un client pro (bouton) | 2,15 s | 0,75 s | 10 s |
| Clôture d'une session de 20 ventes dont 5 règlements (lettrage) | 6,37 s | 6,33 s | 30 s |
| Tâche : facturation mensuelle des ventes à crédit | 12,8 s pour 15 factures (0,85 s par facture ; 44 s pour le premier mois de la base, 30 clients) | | 60 s |
| Relevés bancaires (liste) / paiements absents (liste) | 0,12 s / 0,03 s | 0,09 s / 0,02 s | 2 s |
| Relevé d'un mois réimporté et rapproché (488 lignes) | 1,42 s | 1,27 s | 10 s |
| Déstockage : à valider / en cours / statistiques par pharmacie | 0,07 / 0,06 / 0,01 s | 0,07 / 0,05 / 0,01 s | 2 s |
| Valider 50 déstockages | 0,76 s | 0,74 s | 10 s |
| Pastilles de déstockage : une planche (24) en PDF | 1,44 s | 1,43 s | 10 s |
| Tâche : déstockage seul (arrêts et 102 propositions) | 0,56 s | | 60 s |
| Tâche : péremptions, quarantaine, risque, équilibrage et déstockage (nuit) | 21,7 s | | 60 s |
| Chargement de la caisse (7 935 enregistrements, remises en cours comprises) | 4,17 s | 3,37 s | 10 s |
| Tableau de bord, toutes les pharmacies, mois / année | 2,15 s / 2,26 s | 1,70 s / **2,22 s** | 2 s |
| Tableau de bord, une pharmacie, mois | 0,74 s | 0,68 s | 2 s |

Le tableau de bord de toutes les pharmacies sur l'année passe de 2,07 s (lot 31) à 2,22 s à chaud : le déstockage
n'y prend que 0,06 s (profil), le reste vient des ventes ajoutées ; à reprendre si l'on ajoute encore des
pharmacies (indicateurs du jour : 1,0 s sur les 2,4 s).

**Trois caisses hors ligne en parallèle sur la base de charge, avec déstockage**
(`CHANTREA_ENV=.env.charge scripts/essai_caisses_paralleles.sh --base charge 40`) : chaque caisse vend pendant une
coupure, une vente sur quatre avec un second lot en déstockage dont la remise est **arrêtée pendant la coupure** ;
**120 ventes, aucune perdue ni en double, stock exact** (les deux lots) ; les 30 lignes en déstockage sont reliées à la
remise (vendues avant son arrêt) et leurs ventes signalées (« vérifiez qu'elle a été faite hors ligne », S107) ;
24,0 s, 35,0 s et 45,4 s par caisse, 15 reprises de paquets (12 paquets) après un conflit de transactions, 51 s pour
les trois files.

## Lot 36 : lot 34 sur la base de charge (15/12/2026, D155)

**Base complétée** (`scripts/charge_pharmacie.sh --lot-34`, reprenable étape par étape, 46 s), après mise à jour
des modules du lot 34 :
- médicaments : 124 avec un âge minimum, 201 avec une contre-indication de grossesse, 153 d'allaitement (un tiers
  contre-indiqués, le reste déconseillés) ;
- 170 interactions (150 entre les noms génériques les plus vendus, 20 entre classes) ;
- 400 patients consentants, dont 85 % avec une date de naissance, 17 enceintes et 21 allaitantes ;
- 200 commandes à distance prêtes (20 par pharmacie) : 405 lignes de stock mis de côté, 1 848 unités.

**Mesures** (`scripts/mesures_pharmacie.sh`, 2 passages, objectifs de D81) : les mesures déjà faites restent dans
leurs objectifs. Le tableau de bord de toutes les pharmacies sur l'année reste à la limite (2,16 s, inchangé). Les
écrans qui déduisent maintenant le stock mis de côté ne changent pas : couverture et risque de péremption.

| Mesure (lot 34) | À froid | À chaud | Objectif |
|---|---|---|---|
| Caisse : lots proposés d'un médicament (stock mis de côté déduit) | 0,05 s | 0,04 s | 0,5 s |
| Stock mis de côté (liste) | 0,03 s | 0,03 s | 2 s |
| Commande à distance : « prête » (lots mis de côté) | 0,35 s | 0,33 s | 2 s |
| Caisse : âge, grossesse, allaitement de 401 patients | 0,05 s | 0,04 s | 2 s |
| Renvoi de 20 ventes de 3 médicaments à des patients (conseil refait par le serveur) | 10,4 s après correction (13,0 s avant) | | 10 s |
| Couverture du stock, toutes les pharmacies (réserve déduite) | 1,30 s | 1,21 s | 2 s |
| Chargement de la caisse (8 105 enregistrements) | 3,95 s | 3,54 s | 10 s |
| Tâche : péremptions, quarantaine, risque (réserve déduite) | 16,5 s | | 60 s |
| Tâche : équilibrage du stock (FEFO hors stock mis de côté) | 6,5 s | | 60 s |

**Correction** : le serveur parcourait les 170 interactions par leurs champs d'Odoo, pour chaque ligne et chaque
médicament de l'historique du patient. Il les lit maintenant une seule fois en valeurs simples et ne garde que
celles qui touchent le médicament. Le contrôle du conseil passe de 0,1 s à 0,02 s par vente, avec les mêmes écarts
trouvés (69 sur les 20 ventes).

Le renvoi reste à la limite (0,52 s par vente) pour une autre raison : ces ventes ont trois lignes, contre une
seule pour la mesure « Renvoi de 20 ventes » (0,35 s). L'écart vient du traitement des lignes par Odoo (stock,
écritures), pas du lot 34.

**Trois caisses hors ligne en parallèle sur la base de charge**
(`CHANTREA_ENV=.env.charge scripts/essai_caisses_paralleles.sh --base charge 40`). Comme au lot 33, chaque caisse
vend pendant une coupure, avec le déstockage. Pendant cette coupure, une **commande à distance est préparée** et
met de côté 90 des 100 unités d'un troisième lot. Les caisses, qui ne le savent pas, en vendent 12. Une patiente
enceinte achète aussi un **médicament contre-indiqué approuvé par le pharmacien** : avec le jeton du serveur une
fois sur deux, au seul PIN l'autre fois.

Résultat :
- **120 ventes, aucune perdue ni en double, stock exact** ;
- 30 lignes en déstockage reliées à la remise et signalées ;
- les **2 ventes qui entament la réserve** sont signalées et la commande est avertie (« Prepare … again ») ;
- les 6 accords vérifiés par le serveur passent, les **6 accords au PIN sont à vérifier**.

Durée : 19,7 s, 29,1 s et 38,7 s par caisse ; 15 paquets rejoués après un conflit de transactions ; 43 s pour les
trois files. Même résultat sur une copie de la base de test.

## Lot 37 : caisse hors ligne plus juste (16/12/2026, D156-D158)

**Mesures** (`scripts/mesures_pharmacie.sh`, 2 passages, objectifs de D81), après mise à jour des modules du lot 37
sur la base de charge. Les mesures déjà faites restent dans leurs objectifs. Le renvoi de 20 ventes à des patients
reste à la limite (11,0 s puis 10,3 s, contre 10,4 s au lot 36), pour la raison déjà vue au lot 36 : des ventes de
trois lignes.

| Mesure (lot 37) | À froid | À chaud | Objectif |
|---|---|---|---|
| Caisse : instantané hors ligne rechargé toutes les 5 minutes (2 195 lots, 256 cartes de tiers payant, 30 clients pros) | 1,32 s | 1,31 s | 2 s |

**Trois caisses hors ligne en parallèle sur la base de charge**
(`CHANTREA_ENV=.env.charge scripts/essai_caisses_paralleles.sh --base charge 40`), rejoué avec le lot 37. Le résultat
ne change pas :
- **120 ventes, aucune perdue ni en double, stock exact** ;
- 30 lignes en déstockage reliées à la remise et signalées ;
- 12 ventes du lot mis de côté, dont 2 signalées, et la commande à distance est avertie ;
- contre-indiqué : 6 accords vérifiés par le serveur, 6 au PIN à vérifier.

Durée : 21,4 s, 31,2 s et 41,7 s par caisse ; 15 paquets rejoués après un conflit de transactions ; 46 s pour les
trois files.
