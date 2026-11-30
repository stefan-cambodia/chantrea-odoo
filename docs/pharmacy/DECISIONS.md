# Pharmacies — décisions et hypothèses

« Validé » = choisi par toi ; « Proposé » = choix par défaut (le plus simple et configurable),
adopté avec le plan le 30/11/2026, à corriger quand tu veux. Les règles réglementaires sont des hypothèses à faire valider par le
pharmacien responsable.

| # | Décision | Statut |
|---|---|---|
| D1 | **Une base Odoo par client pharmacie** ; Chantrea Systems est l'intégrateur. Les modules pharmacie ne dépendent d'aucun module propre à Chantrea Systems. | Validé (30/11/2026) |
| D2 | **Une pharmacie = une branche** (`res.company` enfant de la société du client) **= un entrepôt**. La fiche pharmacie crée la branche si elle n'est pas fournie (création en `sudo`, réservée au groupe manager). | Validé (branches) / Proposé (création automatique) |
| D3 | Réutiliser `chantrea_caisse` (riels, ticket khmer, KHQR vérifié) et `chantrea_kh_facture` ; en extraire le socle générique dans un nouveau module `chantrea_kh` (lot 0). `chantrea_kh_facture` garde sa dépendance à `sale_management` (application Community, utile pour les devis et ventes en gros). | Validé (réutilisation) / Proposé (nom `chantrea_kh`) |
| D4 | Préfixe **`chantrea_pharmacie`** ; identifiants, commentaires et docstrings **en français**, libellés en anglais, comme le reste du dépôt (remplace la consigne initiale « code en anglais »). Les documents restent dans `docs/pharmacy/` comme demandé. | Validé |
| D5 | Page de suivi **séparée** de celle de Chantrea Systems. Branche `feature/pharmacy` créée depuis `developpement`. | Validé |
| D6 | Conditionnements : unité de base = plus petite unité délivrable (comprimé…) ; blisters et boîtes = « Packagings » natifs d'Odoo 19 (`uom_ids` + code-barres `product.uom`). Prix unitaire ; prix de la boîte par liste de prix à quantité minimale. Pas de variantes ni de produits séparés par conditionnement (stock incohérent). | Proposé |
| D7 | « Affecté à une pharmacie » = la branche est dans les sociétés autorisées de l'utilisateur. Aucune règle d'accès supplémentaire sur les modèles natifs. | Proposé |
| D8 | « Pharmacien » à la caisse = employé avec la case `chantrea_pharmacien` (PIN `pos_hr`) ; indépendant du groupe de l'utilisateur, car les employés de caisse n'ont pas tous un compte. | Proposé |
| D9 | Stock des branches-pharmacies mis à jour **à chaque vente** (`point_of_sale_update_stock_quantities = 'real'`) : stock exact entre caisses et registre des stupéfiants relié à chaque commande. | Proposé |
| D10 | Hors ligne, les contrôles (lot périmé, ordonnance, PIN) sont faits **par la caisse**. À la synchronisation, le serveur revérifie mais **n'annule pas** une vente payée : il note l'anomalie sur la commande et crée une activité pour le pharmacien responsable. | Proposé |
| D11 | Visa du Ministère absent ou expiré : réglage `aucun` / `avertissement` / `blocage`, **défaut avertissement**. | Proposé |
| D12 | Médicaments partagés par toutes les pharmacies du client (`company_id` vide) ; prix par pharmacie via listes de prix. | Proposé |
| D13 | Posologie : **note client native** de la ligne de caisse (déjà imprimée sur le ticket), pas de champ nouveau. | Proposé |
| D14 | Polices khmères du ticket : **les deux** polices Noto embarquées dans les assets de la caisse, **Noto Sans Khmer** et **Noto Serif Khmer** (licence SIL OFL 1.1, fichiers TTF regular + bold repris de `fonts-noto-core`, déjà dans l'image ; ~525 Ko en tout, licence jointe). **Choix de la police dans les réglages du module (Pharmacies › Configuration › Settings), réservés à l'administrateur** ; Noto Sans Khmer par défaut. | Validé (30/11/2026) |
| D15 | Données de démonstration par script (`scripts/donnees_demo_pharmacie.sh`), comme le reste du dépôt, et non par les données `demo` du module. | Proposé |
| D16 | Délivrances classées `libre` / `conseil` / `ordonnance` / `stupefiant` ; antibiotique → `ordonnance` par défaut ; stupéfiant : ordonnance obligatoire, aucune dérogation ; dérogation pour `ordonnance` seulement, motif obligatoire, PIN pharmacien. `conseil` : simple rappel à la caisse, sans blocage. | Proposé (hypothèse réglementaire) |
| D17 | Si l'employé connecté à la caisse est pharmacien, pas de second PIN pour valider ; réglage commun à la société (« PIN even for the logged-in pharmacist », Paramètres des pharmacies), plus simple qu'un réglage par caisse. | Proposé (lot 2) |
| D18 | Données patients minimales en lots 1-3 : nom, âge, téléphone facultatifs, lisibles par les pharmaciens seulement. Allergies et historique : lot 4. | Proposé |
| D19 | Alertes de péremption adressées au pharmacien responsable de la pharmacie qui détient le lot (et non au responsable du produit, comportement natif de `product_expiry`), aux seuils 90 et 30 jours (réglables). | Proposé |
| D20 | Bases pharmacie : double authentification par courriel pour les utilisateurs internes (`auth_totp_mail`, données patients), réglée par `config_initiale.py` comme chez Chantrea Systems. | Proposé |
| D21 | `report.url` (moteur PDF par le réseau Docker), l'expéditeur `EMAIL_FROM` des courriels et la langue **anglaise par défaut des nouveaux contacts** vont dans `chantrea_kh` : communs à toutes les bases (sans ce dernier réglage, une base installée en français imprimerait les tickets et factures en khmer + français). | Proposé |
| D22 | Profils par `PROFIL` dans `.env` (`chantrea` / `pharmacie`) et, pour une seconde base sur le même poste, `CHANTREA_ENV=.env.pharmacie` (projet Compose séparé). Les scripts de sauvegarde lisent toujours `.env` (une base par installation). | Proposé |
| D23 | La pharmacie d'une caisse **découle de sa société** (une branche = une pharmacie) : champ calculé, aucune saisie possible d'une mauvaise pharmacie. Une caisse de la société mère n'a pas de pharmacie (bandeau d'avertissement). La caisse doit vendre depuis l'entrepôt de sa pharmacie (contrainte). | Proposé (lot 1) |
| D24 | Les fiches pharmacie et licences sont visibles de toute personne **affectée** à la pharmacie, que sa branche soit cochée ou non dans le sélecteur de sociétés ; les caisses, sessions, commandes et le stock suivent les règles multi-sociétés d'Odoo (branches cochées). Les compteurs de la fiche sont toujours exacts. | Proposé (lot 1) |
| D25 | Réglages des pharmacies (contrôle du visa, rappel des licences) dans l'écran Paramètres, réservé à l'administrateur comme les autres réglages d'Odoo. | Proposé (lot 1) |
| D26 | Provinces du Cambodge sous leur nom usuel en caractères latins (Odoo ne traduit pas les noms de provinces), codes ISO 3166-2:KH. | Proposé (lot 1) |
| D27 | Le nom donné aux caisses créées depuis la pharmacie (« PNH – Till 1 ») suit la langue de la personne qui les crée ; il reste modifiable. | Proposé (lot 1) |
| D28 | Tours de caisse dans une **image de test** séparée (`docker-compose.test.yml`, étape « test » du Dockerfile) avec **Chrome for Testing** 157 épinglé et vérifié par SHA-256 (Ubuntu 24.04 n'a Chromium qu'en snap) et `python3-websocket` ; utilisée seulement par `scripts/tests.sh`. | Validé (30/11/2026) |
| D29 | Un médicament ne se vend que sur un **lot connu et non périmé** du stock de la pharmacie (choisi d'office en FEFO) ; sans lot disponible, la vente du médicament est refusée. Un lot qui ne suffit pas à la quantité n'est pas complété par le suivant (limite connue). | Proposé (lot 2) |
| D30 | Écart constaté à la réception d'une vente : note sur la commande + activité sur la **fiche pharmacie** pour le pharmacien responsable (les commandes de caisse n'ont pas d'activités). | Proposé (lot 2) |
| D31 | Les champs patient d'une délivrance (nom, âge, téléphone) sont lisibles par le caissier qui les saisit (nécessaire à la caisse et à la synchronisation) ; le back-office des ordonnances (lot 3) sera réservé aux pharmaciens. Précise D18. | Proposé (lot 2) |
| D32 | « Même ordonnance » : un médicament ajouté à une ordonnance déjà validée dans la même vente n'exige pas de nouveau PIN. | Proposé (lot 2) |
