# Pharmacies au Cambodge — plan

État : **validé le 30/11/2026** (« vas-y ») ; **lots 0 à 4 terminés le 30/11/2026**. Décisions et hypothèses :
[DECISIONS.md](DECISIONS.md). Les règles réglementaires sont des hypothèses à valider avec le
pharmacien responsable : elles sont configurables, jamais codées en dur.

## 1. Cadre

- **Une base Odoo par client** (une entreprise qui exploite une ou plusieurs pharmacies),
  Chantrea Systems étant l'intégrateur. Aucune donnée de Chantrea Systems dans ces bases.
- **Une pharmacie = une branche** (`res.company` avec `parent_id` = la société du client)
  **= un entrepôt** (`stock.warehouse`, créé automatiquement par `stock` pour chaque société).
  La branche porte l'adresse, le téléphone et, si elle est assujettie, son n° de TVA ; la société
  mère porte la devise (USD), le plan comptable `l10n_kh` et les taxes (partagés par les branches).
- Le cloisonnement entre pharmacies repose sur le **multi-sociétés natif** : un utilisateur est
  « affecté » à une pharmacie quand la branche fait partie de ses sociétés autorisées. Les règles
  multi-sociétés d'Odoo isolent déjà caisses, sessions, commandes, stock, entrepôts ; nos modèles
  ajoutent les mêmes règles.
- Réutilisation de l'existant : la caisse en dollars et en riels, le ticket khmer et le KHQR
  vérifié auprès de Bakong (`chantrea_caisse`), les factures khmères et le taux officiel
  (`chantrea_kh_facture`).

## 2. Modules

```
chantrea_kh  (nouveau, lot 0)            socle cambodgien générique : USD + KHR, langues, chiffres et
  │                                      dates khmers, libellés bilingues, correctif KHQR
  ├── chantrea_base                      Chantrea Systems seulement (nom, logo, groupes, 2FA…)
  ├── chantrea_kh_facture                factures khmères, taux officiel GDT/BNC
  │     └── chantrea_caisse              caisse $/៛, ticket khmer, KHQR
  │           └── chantrea_pharmacie_pos (lot 2) caisse de pharmacie
  └── chantrea_pharmacie (lot 1)         socle back-office des pharmacies
        ├── chantrea_pharmacie_pos       (dépend aussi de chantrea_caisse, pos_hr)
        ├── chantrea_pharmacie_clients   (lot 13) clients pros, crédit (dépend de chantrea_pharmacie_pos)
        │     └── chantrea_pharmacie_fidelite (lot 13) fidélité hors médicaments (pos_loyalty)
        └── chantrea_pharmacie_registres (lot 3) ordonnances, registre des stupéfiants, péremptions, rapports
              ├── chantrea_pharmacie_tableau (lot 14) tableau de bord du gérant, résumé hebdomadaire
              └── chantrea_pharmacie_achats (lot 15) achats groupés, prix fournisseurs, avoirs
```

| Module | Dépendances Odoo | Licence |
|---|---|---|
| `chantrea_kh` | `account`, `l10n_kh` | LGPL-3 |
| `chantrea_pharmacie` | `chantrea_kh`, `stock`, `product_expiry`, `point_of_sale`, `hr`, `barcodes_gs1_nomenclature` | LGPL-3 |
| `chantrea_pharmacie_pos` | `chantrea_pharmacie`, `chantrea_caisse`, `pos_hr` | LGPL-3 |
| `chantrea_pharmacie_registres` | `chantrea_pharmacie_pos`, `stock_account` | LGPL-3 |
| `chantrea_pharmacie_clients` | `chantrea_pharmacie_pos`, `mail` | LGPL-3 |
| `chantrea_pharmacie_fidelite` | `chantrea_pharmacie_clients`, `pos_loyalty` | LGPL-3 |
| `chantrea_pharmacie_tableau` | `chantrea_pharmacie_registres` | LGPL-3 |
| `chantrea_pharmacie_achats` | `chantrea_pharmacie_registres`, `purchase_stock` | LGPL-3 |

Aucun module OCA ni Enterprise, aucune bibliothèque nouvelle. Seuls fichiers tiers : les polices
Noto Sans Khmer et Noto Serif Khmer (licence OFL, accord du 30/11/2026, D14) dans les assets de la caisse.

### Lot 0 — séparation du socle cambodgien (préalable) — terminé

Bilan : profil Chantrea 148 tests verts (base neuve et mise à jour), profil pharmacie 71 tests verts
(`chantrea_kh`, `chantrea_kh_facture`, `chantrea_caisse` sans aucun module de Chantrea Systems),
mise à jour d'une copie de la base `chantrea` sans erreur ni avertissement, démo `pharmacie`
installée à côté (https://localhost:8444). Écarts au plan : `report.url`, l'expéditeur des courriels
et la langue anglaise par défaut des nouveaux contacts sont aussi passés dans `chantrea_kh` (D21) ;
plus de `config_initiale_pharmacie.py` : `config_initiale.py` lit `SOCIETE_NOM`.


Aujourd'hui `chantrea_caisse` → `chantrea_kh_facture` → `chantrea_base`, et l'installation de
`chantrea_base` renomme la société en « Chantrea Systems », pose son logo et dépend de `project`,
`hr_timesheet`, `sale_management`… Inutilisable chez une pharmacie.

- Nouveau module `chantrea_kh`, qui reçoit **sans changement de comportement** la partie générique
  de `chantrea_base` : `outils_km.py`, `libelles_documents.py`, `models/ir_actions_report.py`
  (contexte `km` des rapports), `models/res_partner_bank.py` (correctif KHQR),
  `models/account_chart_template.py` et la partie « devise USD, riel actif » du hook, activation
  des langues, format de date anglais `jj/mm/aaaa`, adresse interne du moteur PDF (`report.url`),
  expéditeur des courriels (`mail.alias.domain`), et leurs tests (`test_outils_km`,
  `test_libelles_documents`, `test_khqr`, partie générique de `test_configuration`).
- `chantrea_base` dépend de `chantrea_kh` et garde : nom, logo et couleurs, groupes Technicien /
  Direction, paramètres (2FA, portail sur invitation, réinitialisation du mot de passe).
- `chantrea_kh_facture` et `chantrea_caisse` dépendent de `chantrea_kh` au lieu de `chantrea_base`.
  Imports à corriger : `odoo.addons.chantrea_base.libelles_documents` / `.outils_km`
  (caisse, factures, portail, parc).
- Aucun champ ni enregistrement XML ne change de module (vérifié : `chantrea_base` ne définit
  que des méthodes) ; `-u chantrea_base` installe `chantrea_kh` automatiquement (dépendance nouvelle).
- **Profils de base** dans les scripts (`scripts/lib/env.sh`, `PROFIL` dans `.env`) :
  `scripts/modules.txt` (Chantrea Systems) et `scripts/modules_pharmacie.txt` ;
  `scripts/tests.sh --profil pharmacie` (base `pharmacie_test`) ; `config_initiale.py` nomme la
  société d'après `SOCIETE_NOM` (« Pharmacy » par défaut dans le profil pharmacie).
  `tests.sh --rapide` n'installe plus tous les `chantrea_*` dans chaque base, seulement ceux du profil.
- Démo pharmacie en local : un second projet Compose (`COMPOSE_PROJECT_NAME=pharmacie` dans
  `.env.pharmacie`, choisi par `CHANTREA_ENV=.env.pharmacie`), base `pharmacie`, ports 8081/8444,
  Mailpit 8026, sans toucher à la base de travail `chantrea`.
- Contrôle : `scripts/tests.sh` (profil Chantrea) identique avant/après, et mise à jour d'une
  **copie** de la base `chantrea` sans erreur ni avertissement.

## 3. Modèle de données

Noms techniques en français (D4), libellés en anglais.

### 3.1 Pharmacies (`chantrea_pharmacie`, lot 1 — terminé)

Bilan du lot 1 : 49 tests du module (109 avec les modules dont il dépend ; profil Chantrea : 149), démo chargée dans la
base `pharmacie`, contrôle dans le navigateur. Écarts au plan :
- la pharmacie d'une caisse **découle de sa branche** (champ calculé) au lieu d'être saisie (D23) ;
- les pharmacies et licences sont visibles de toute personne affectée, branche cochée ou non (D24) ;
- `taux_mode`/`taux_fixe` par pharmacie : reportés au lot 2, avec la caisse ;
- les 25 provinces du Cambodge, absentes d'Odoo 19, ajoutées à `chantrea_kh` ;
- les champs de la fiche ci-dessous portent leurs noms définitifs (`nom_km`, `horaires_id`,
  `quarantaine_location_id`, `nb_caisses`, `ventes_du_jour`…).


**`chantrea.pharmacie`** (`mail.thread`, `mail.activity.mixin`)

| Champ | Type | Remarque |
|---|---|---|
| `name` | Char, requis | nom en anglais |
| `nom_km` | Char | nom en khmer (ticket, documents) |
| `code` | Char, requis | unique par société mère (`models.Constraint`) ; préfixe des caisses |
| `company_id` | M2O `res.company`, requis, unique | la branche ; créée automatiquement si vide (D2) |
| `warehouse_id` | M2O `stock.warehouse`, requis | même société (`check_company`) ; défaut : l'entrepôt de la branche |
| `street`, `city`, `state_id` (province), `phone`, `email` | related `company_id.*`, modifiables | aucune donnée en double |
| `resource_calendar_id` | M2O `resource.calendar` | horaires d'ouverture (natif) |
| `pharmacien_responsable_id` | M2O `hr.employee` | domaine : pharmaciens de la branche |
| `employee_ids` | O2M calculé | employés de la branche |
| `pricelist_id` | M2O `product.pricelist` | liste de prix par défaut des caisses de la pharmacie |
| `licence_ids` | O2M `chantrea.pharmacie.licence` | |
| `licence_id`, `licence_expiration`, `etat_licence` | calculés, stockés | licence en vigueur ; `valide` / `a_renouveler` / `expiree` / `absente` |
| `config_ids` | O2M `pos.config` | caisses |
| `taux_mode`, `taux_fixe` | Selection, Float | taux des riels de toutes les caisses de la pharmacie (lot 2) |
| `active` | Boolean | |

Boutons de la fiche : Caisses, Sessions (ouvertes), Stock (quants de l'entrepôt), Ventes du jour,
Licences. Vue kanban « Pharmacies » = tableau de bord manager (lot 3 y ajoute les indicateurs).

**`chantrea.pharmacie.licence`** : `pharmacie_id`, `type_id` (M2O
**`chantrea.pharmacie.type.licence`**, liste configurable, données initiales « Pharmacy »,
« Depot A », « Depot B »), `numero`, `date_emission`, `date_expiration`, `piece_jointe`
(Binary `attachment=True` + nom), `etat` calculé. Contrainte : dates cohérentes.
Alerte : tâche planifiée quotidienne, activité pour le pharmacien responsable (ou le manager)
**N jours** avant l'expiration (réglage, défaut 60).

**`hr.employee`** : `chantrea_pharmacien` (Boolean : peut valider ordonnances et dérogations),
`chantrea_numero_ordre` (n° d'inscription du pharmacien, facultatif).

**`pos.config`** : `chantrea_pharmacie_id` (M2O, requis dans la vue, contrainte Python), avec
contraintes : `company_id` = société de la pharmacie, `picking_type_id.warehouse_id` = entrepôt
de la pharmacie. Plusieurs caisses par pharmacie. Liste de prix proposée depuis la pharmacie.

**`res.company`** (réglages de la société mère, écran Paramètres) : mode de contrôle du visa
(`aucun` / `avertissement` / `blocage`, défaut avertissement), seuils de péremption (90 et 30 j),
délai d'alerte des licences (60 j), délai de quarantaine. À la création d'une branche-pharmacie :
`point_of_sale_update_stock_quantities = 'real'` (D9).

### 3.2 Médicaments (`product.template`, lot 1)

| Champ | Type | Remarque |
|---|---|---|
| `chantrea_medicament` | Boolean | active le reste ; impose `is_storable`, `tracking = 'lot'`, `use_expiration_date` |
| `chantrea_dci` | Char | DCI / nom générique |
| `chantrea_forme_id` | M2O `chantrea.pharmacie.forme` | forme galénique (liste configurable) |
| `chantrea_dosage` | Char | « 500 mg », « 250 mg/5 ml » |
| `chantrea_voie_id` | M2O `chantrea.pharmacie.voie` | voie d'administration (liste configurable) |
| `chantrea_fabricant_id` | M2O `res.partner` | |
| `chantrea_pays_origine_id` | M2O `res.country` | |
| `chantrea_classe_id` | M2O `chantrea.pharmacie.classe` | classe thérapeutique, code ATC facultatif, hiérarchique |
| `chantrea_conservation` | Selection | ambiante / < 25 °C / 2-8 °C (chaîne du froid) / congelé |
| `chantrea_visa_numero`, `chantrea_visa_expiration` | Char, Date | enregistrement du Ministère de la Santé |
| `chantrea_etat_visa` | calculé | `valide` / `expire` / `absent` ; bandeau sur la fiche, filtre |
| `chantrea_delivrance` | Selection | `libre` (OTC) / `conseil` / `ordonnance` / `stupefiant` |
| `chantrea_antibiotique` | Boolean | coché → délivrance « ordonnance » par défaut (modifiable) |

Les listes (formes, voies, classes, types de licence) sont des modèles simples, traduisibles,
avec données initiales modifiables (`noupdate`).

**Conditionnements (solution native Odoo 19, D6).** Odoo 19 a supprimé les catégories d'unités et
les « conditionnements » : chaque unité a une unité de référence (`relative_uom_id`) et un facteur,
et un produit a une unité de base (`uom_id`) plus des « Packagings » (`uom_ids`), avec code-barres
par conditionnement (`product.uom`). Donc :
- unité de base du médicament = **plus petite unité délivrable** (comprimé, gélule, ampoule,
  flacon) : le stock et les lots sont toujours dans cette unité, sans incohérence possible ;
- blisters et boîtes = unités « Blister of 10 », « Box of 30 »… rattachées à « Units », mises dans
  `uom_ids`, avec leur code-barres : à la caisse, scanner la boîte ajoute 30 comprimés (natif) ;
- prix de vente unitaire ; prix dégressif de la boîte par une règle de liste de prix
  (quantité minimale 30) ; achats possibles à la boîte (unité de la ligne d'achat).
- lot 2 : deux boutons « + blister / + boîte » sur la ligne de caisse (patch OWL), qui ne font
  qu'ajouter la quantité correspondante.

**Lots et FEFO.** Catégorie « Medicines » et emplacement de stock de chaque pharmacie avec la
stratégie de sortie « FEFO » de `product_expiry` (la caisse lit la stratégie de la catégorie).
Emplacement « Quarantine » par entrepôt, interne mais **hors** de `WH/Stock` : la caisse ne le voit
pas (elle ne lit que les sous-emplacements de son emplacement source).

**GS1 DataMatrix.** `barcodes_gs1_nomenclature` est natif : avec la nomenclature GS1 sur la
société, la caisse lit déjà GTIN + lot ; la réception aussi. Lot 2 : la caisse lit aussi la date
de péremption (AI 17) et refuse un lot périmé.

### 3.3 Caisse (`chantrea_pharmacie_pos`, lot 2)

**`chantrea.delivrance`** (une par ordonnance ou dérogation et par commande ; modèle « dynamique »
de la caisse, créé hors ligne avec un `uuid`, comme `pos.pack.operation.lot`) :
`uuid`, `order_id` (O2M sur `pos.order`), `type` (`ordonnance` / `derogation`), `patient_nom`,
`patient_age`, `patient_telephone` (facultatifs, collecte minimale), `prescripteur_nom`,
`prescripteur_etablissement`, `date_ordonnance`, `numero_ordonnance`, `photo` (image réduite côté
caisse), `motif_derogation` (requis si dérogation), `employe_validateur_id` (pharmacien),
`date_validation`, `ordonnance_id` (lot 3).
**`pos.order.line`** : `chantrea_delivrance_id` (M2O, résolu par `uuid` à la synchronisation).
**`pos.order`** : `chantrea_anomalie` (Text) : contrôle serveur non respecté (voir D10).

### 3.4 Registres (`chantrea_pharmacie_registres`, lot 3 — terminé)

Bilan du lot 3 : 30 tests du module ; registre PDF et tableau de bord vérifiés sur la démo. Écarts au plan :
- ordonnance sans quantités prescrites ni état « partielle » (la caisse ne les saisit pas ; au Cambodge
  l'ordonnance est une information enregistrée quand elle existe, D33/D35) ;
- alertes de péremption sur le **lot** (activité), une fois par lot, pharmacie et seuil
  (`chantrea.alerte.peremption`) ; champs `chantrea_pharmacie_id` et `chantrea_en_quarantaine` stockés
  sur `stock.quant` pour grouper et filtrer ;
- transferts : **réapprovisionnement natif** d'Odoo entre entrepôts de branches (transit inter-sociétés),
  vérifié avant d'écrire du code (D36) ;
- tableau de bord = cartes des pharmacies enrichies (pas de tableur « spreadsheet ») ;
- valeur du stock : champ natif `value` des quants (`stock_account`), réservé aux managers du stock.


- **`chantrea.ordonnance`** : `numero`, `patient_nom` (+ `partner_id` facultatif), `prescripteur_nom`,
  `prescripteur_etablissement`, `date`, `ligne_ids` (produit, quantité prescrite, posologie,
  quantité délivrée calculée), pièces jointes, `delivrance_ids` → commandes de caisse,
  `pharmacien_id`, `etat` (`brouillon` / `partielle` / `delivree` / `annulee`), `company_id`.
  Créée ou retrouvée (n° + prescripteur + date) à la synchronisation d'une délivrance.
- **`chantrea.registre.stupefiant`** : vue SQL (`_auto = False`) sur `stock.move.line` validés des
  produits « stupéfiant », par pharmacie, produit et lot : entrées, sorties, solde cumulé (fonction
  de fenêtre), référence de l'ordonnance pour les sorties en caisse. Rapport PDF bilingue par
  pharmacie et période (assistant). Aucune donnée en double : la source est le stock.
- **Journal des dérogations** : vue liste/pivot des `chantrea.delivrance` de type dérogation.
- **Péremptions** : tâche quotidienne, activités pour le pharmacien responsable de la pharmacie
  qui détient le lot (pas le « responsable » du produit comme le fait `product_expiry`), aux
  seuils 90 et 30 jours, une seule fois par seuil, lot et pharmacie (`chantrea.alerte.peremption`).
  Vues « Bientôt périmés » / « Périmés » sur `stock.quant` par pharmacie ; action
  « Mettre en quarantaine » (transfert interne vers l'emplacement de quarantaine), automatique en option.

## 4. Flux de caisse (lot 2 — terminé)

Bilan du lot 2 : module `chantrea_pharmacie_pos`, 25 tests dont 3 tours dans Chrome (vente libre,
vente sur ordonnance validée par PIN, paiement mixte USD/KHR) et 5 tests Node des règles ; parcours
vérifié dans le navigateur sur la démo. Écarts au plan :
- les rappels « vérifier la vente » sont des activités sur la **fiche pharmacie** (les commandes de
  caisse n'ont pas d'activités dans Odoo 19), plus une note dans l'historique de la vente ;
- le réglage « PIN même pour le pharmacien connecté » est commun à toute la société (D17) ;
- tours : image de test avec Chrome for Testing (D28), l'image du serveur est inchangée ;
- les champs patients sont lisibles par les caissiers qui les saisissent (D31) ;
- défaut du lot 1 corrigé : fiche publique des employés (`chantrea_pharmacien`), sans laquelle un
  caissier ne pouvait lire aucun employé ;
- après ta précision (« au Cambodge les ordonnances ne sont pas obligatoires, on vend à la pièce ») :
  ordonnance **facultative par défaut**, réglable (D33), stupéfiants toujours sur ordonnance (réglable) ;
  bouton « Box / blister » (D34) ; le lot 3 traitera donc l'ordonnance comme une information enregistrée
  quand elle existe, pas comme une condition de vente.


1. **Ouverture** : la caisse charge (mécanisme `pos.load.mixin`) les champs pharmacie des produits
   (`chantrea_delivrance`, `chantrea_medicament`, état du visa), la pharmacie (noms, licence, TVA,
   taux), le drapeau pharmacien des employés (dans `hr.employee._load_pos_data_read`, à côté de
   l'empreinte du PIN déjà chargée par `pos_hr`), et un **instantané des lots disponibles** de
   l'entrepôt (nom, péremption, quantité) pour travailler hors ligne.
2. **Ajout d'un médicament suivi par lot** : `get_existing_lots` (surchargé côté serveur) renvoie
   la date de péremption, écarte les lots périmés et trie par péremption ; `editLots` (patché)
   présélectionne le premier lot quand la stratégie est `fefo` (Odoo ne gère que `fifo`/`lifo`).
   Hors ligne : même logique avec l'instantané. Saisie ou scan d'un lot périmé : refusé.
3. **Produit « sur ordonnance »** : fenêtre OWL (patient, prescripteur, établissement, date, n°,
   photo facultative ; « même ordonnance » pour les lignes suivantes), puis **PIN d'un pharmacien**
   (même vérification que `pos_hr` : empreinte SHA1 locale, donc hors ligne). Si l'employé connecté
   à la caisse est pharmacien, pas de second PIN (réglable). Sans ordonnance : **dérogation**,
   motif obligatoire, PIN pharmacien.
4. **Stupéfiant / psychotrope** : ordonnance obligatoire, aucune dérogation, photo de l'ordonnance
   obligatoire si le réglage est coché (défaut : non).
5. **Visa** : selon le réglage, avertissement ou blocage à l'ajout d'un produit au visa absent/expiré.
6. **Paiement** : écran de `chantrea_caisse` inchangé (total en riels, espèces $ + ៛, rendu en riels
   arrondi à 100 ៛, KHQR) ; le taux vient de la pharmacie. Validation impossible tant qu'une ligne
   « ordonnance » n'a pas de délivrance validée.
7. **Synchronisation** : commande, lignes, lots et délivrances partent ensemble (sérialisation
   native par `uuid`). Le serveur revérifie (lot périmé, délivrance manquante, PIN d'un
   non-pharmacien) ; il **n'annule pas** une vente déjà payée : il note l'anomalie et crée une
   activité pour le pharmacien responsable (D10). Stock mis à jour à chaque vente (D9).
8. **Ticket** : en-tête bilingue (nom khmer + anglais de la pharmacie, n° de licence, n° de TVA si
   renseigné), totaux USD et KHR (déjà là), mention « Délivré sur ordonnance n° … » / « Dérogation »,
   posologie = note client native de la ligne (D13). Polices Noto Sans Khmer et Noto Serif Khmer
   embarquées ; l'administrateur choisit celle du ticket dans les réglages du module (D14).
9. **Clôture** : comptage $ et ៛ de `chantrea_caisse`, inchangé.

## 5. Groupes et règles d'accès

Privilège « Pharmacy » (`res.groups.privilege`), trois groupes cumulatifs :

| Groupe | Implique | Peut |
|---|---|---|
| `groupe_assistant` (Assistant / cashier) | `base.group_user`, `point_of_sale.group_pos_user` | vendre ; délivrer sur ordonnance seulement avec le PIN d'un pharmacien |
| `groupe_pharmacien` | assistant, `stock.group_stock_user` | ordonnances, dérogations, lots, réceptions, transferts, registres de ses pharmacies, données patients |
| `groupe_manager` | pharmacien, `point_of_sale.group_pos_manager`, `stock.group_stock_manager`, `hr.group_hr_user` | pharmacies, licences, réglages, toutes les pharmacies auxquelles il a accès |

- Règles multi-sociétés (`company_id in company_ids`) sur tous nos modèles ; les modèles natifs ont
  déjà les leurs. Manager « toutes pharmacies » = toutes les branches dans ses sociétés autorisées.
- Champs patients (`patient_*`, `photo`, ordonnances) : `groups="groupe_pharmacien"`, sauf ce que
  la caisse doit écrire (création par la caisse en `sudo` contrôlé, lecture réservée).
- Produits partagés entre pharmacies (`company_id` vide, D12) ; lots partagés de ce fait.

## 6. Langues, fiscalité, rapports

- Libellés en anglais, `i18n/chantrea_pharmacie*.pot`, `fr.po`, `km.po` ; ticket et registres
  bilingues via `chantrea_kh.libelles_documents`.
- TVA : taxes de `l10n_kh` uniquement, aucun taux dans le code ; n° de TVA de la branche sur le
  ticket s'il est renseigné. Le modèle reste compatible avec une future e-facture CamInvoice
  (hors périmètre).
- Rapports (lot 3), natifs d'abord : analyse des ventes de caisse (`report.pos.order`) par
  pharmacie (= société), caisse, session, vendeur (employé de `pos_hr`), marge ; valeur du stock
  par entrepôt (`stock_account`) ; péremptions ; ordonnances délivrées ; dérogations. Tableau de
  bord manager = kanban des pharmacies avec indicateurs (ventes du jour, sessions ouvertes, lots à
  moins de 90 jours, licence).

## 7. Tests

| Lot | Tests |
|---|---|
| 0 | suite actuelle inchangée (profil Chantrea) ; `chantrea_kh` installé seul dans une base neuve sans renommer la société |
| 1 | `TransactionCase` : création pharmacie → branche + entrepôt + FEFO + quarantaine ; contrainte caisse/entrepôt et caisse/société ; médicament → lot et péremption imposés ; antibiotique → ordonnance par défaut ; état du visa ; alerte licence (activité, une seule fois) ; **cloisonnement** : un pharmacien de Phnom Penh ne lit ni la pharmacie, ni les caisses, ni les sessions, ni le stock de Siem Reap |
| 2 | `TransactionCase` : `get_existing_lots` (périmé exclu, ordre FEFO) ; synchronisation d'une commande avec délivrance (liens, anomalies : lot périmé, ordonnance manquante, validateur non pharmacien) ; stupéfiant sans dérogation. Tests Node des fonctions pures (choix FEFO, contrôle GS1). **Tours caisse** (`HttpCase.start_tour`) : vente OTC ; vente sur ordonnance validée par PIN ; paiement mixte USD/KHR |
| 3 | création/rapprochement d'ordonnance ; solde du registre des stupéfiants (entrées, ventes, retours) ; rendu PDF ; alertes de péremption (seuils, unicité) ; mise en quarantaine ; réappro et transfert entre deux branches ; règles d'accès des rapports |

Chaque étape : installation **et** mise à jour sans erreur ni avertissement, `scripts/tests.sh --profil pharmacie` vert.

## 8. Données de démonstration

Script `scripts/donnees_demo_pharmacie.sh` (même principe que `donnees_demo.sh` : poste local
uniquement, base `pharmacie`) : société « Pharmacie (DÉMO) » ; branches **Phnom Penh** (2 caisses)
et **Siem Reap** (1 caisse) ; utilisateurs manager, pharmacien (Phnom Penh), caissier (Phnom Penh)
avec employés et PIN ; ~20 médicaments (paracétamol, ibuprofène, SRO, vitamine C… en OTC ;
amoxicilline, azithromycine, ciprofloxacine… sur ordonnance ; 1 psychotrope, diazépam), unités
comprimé + blister + boîte ; plusieurs lots par produit dont **un périmé** et **un à moins de
30 jours** ; licences dont une à renouveler ; KHQR avec identifiant Bakong fictif.

## 9. Lots de livraison

| Lot | Contenu | Étapes (≈ un commit chacune) |
|---|---|---|
| **0** ✅ | séparation `chantrea_kh`, profils de base, projet Compose « pharmacie » | 1. `chantrea_kh` + déplacement du générique ; 2. dépendances et imports des modules existants ; 3. profils dans les scripts ; 4. Compose pharmacie |
| **1** ✅ | socle back-office | 1. squelette, groupes, réglages ; 2. pharmacies, branches, entrepôt, FEFO, quarantaine ; 3. licences + alerte ; 4. médicaments, listes, visa, conditionnements ; 5. liaison caisse ; 6. règles d'accès + tests de cloisonnement ; 7. traductions, README ; 8. démo |
| **2** ✅ | caisse de pharmacie | 1. chargement des données ; 2. lots FEFO, blocage, GS1 ; 3. délivrance : ordonnance + PIN, dérogation, stupéfiants ; 4. contrôles serveur ; 5. taux par pharmacie ; 6. ticket bilingue + deux polices khmères au choix (réglage admin) ; 7. tours ; 8. README, traductions |
| **3** ✅ | registres et pilotage | 1. ordonnances ; 2. registre des stupéfiants + PDF ; 3. dérogations ; 4. péremptions, quarantaine ; 5. réappro et transferts entre pharmacies ; 6. rapports et tableau de bord |
| **4** ✅ (option) | données patients ; KHQR par pharmacie | 1. KHQR par pharmacie (compte Bakong de la branche, moyens $ et ៛ sur ses caisses, D39) ; 2. patients : consentement, allergies (alerte à la caisse), notes de santé réservées aux pharmaciens, historique des délivrances (D38). Le KHQR dynamique vérifié auprès de Bakong existait déjà (`chantrea_caisse`). |
| **5** ✅ (consolidation) | limites connues levées, démo pour les analyses | 1. historique de démonstration de six semaines (D40) et correctifs trouvés en le générant (espèces de chaque caisse, rappels de péremption lancés à la main) ; 2. fin de lot : la ligne passe sur les lots suivants (D41) ; 3. moyens de paiement nommés dans chaque langue ; 4. analyse des ventes : classe thérapeutique, antibiotiques, ventes sur ordonnance / dérogation / sans ordonnance, heures d'affluence |
| **6** ✅ (démarrage d'un client) | mettre une vraie pharmacie en service | 1. modèle d'import du catalogue de médicaments (import natif d'Odoo) ; 2. stock d'ouverture importé par inventaire (lots, péremptions, coût ; lots périmés en quarantaine), pour que le registre parte juste (D42) ; 3. liste de mise en service sur la fiche de la pharmacie ; 4. guide de démarrage `docs/pharmacy/DEMARRAGE.md` (serveur du client, réglages, imports, première vente, sauvegardes) |
| **7** ✅ (achats et réapprovisionnement) | commander juste, perdre moins | 1. couverture du stock par pharmacie et médicament : stock vendable (non périmé, hors quarantaine), périmé, en commande, ventes sur 30 et 90 jours, moyenne par jour, jours de couverture ; « à commander », stock dormant ; 2. règles de réapprovisionnement min/max natives calculées d'après les ventes (délai et couverture réglables), commandes par l'écran natif *Replenishment* ; 3. risque de péremption : quantité et valeur des lots qui périmeront avant d'être vendus au rythme actuel (FEFO), recalculé chaque jour (D44) ; 4. traductions, README, démo ; 5. saisons d'après l'an dernier (pondérées par la quantité d'historique, apprises sur toutes les pharmacies) dans la couverture et les règles, démo de 18 mois avec les saisons du Cambodge (D45) |
| **8** ✅ (réceptions, retours, destructions) | recevoir juste, sortir proprement | 1. réception fournisseur contrôlée : lot et péremption de la boîte obligatoires, périmé refusé, péremption courte acceptée par un pharmacien (D46) ; 2. scan GS1 des boîtes à la réception (D47) ; 3. retour au fournisseur depuis la quarantaine ou le stock (D48) ; 4. procès-verbal de destruction, rebuts natifs, PDF bilingue, pertes par mois (D49) ; 5. fournisseur dans le modèle d'import du catalogue ; traductions, README, démo (`scripts/donnees_demo_pharmacie.sh --receptions` : procès-verbal validé à Phnom Penh, retour préparé à Angkor (Siem Reap), réception en attente avec un lot à péremption courte) |
| **9** ✅ (inventaires et écarts) | compter juste, expliquer les écarts | 1. feuille de comptage à l'aveugle par pharmacie (tout le stock, stupéfiants, un emplacement, des produits) : le compteur, assistant compris, saisit les quantités par lot sans voir le stock théorique, ajoute un lot trouvé ; le théorique est celui de l'instant du comptage, la pharmacie reste ouverte (D50) ; 2. validation par un pharmacien : écarts appliqués par des ajustements d'inventaire natifs, motif par ligne, valeur au coût, approbation d'un manager au-dessus d'un seuil ou pour un stupéfiant, feuille de comptage et procès-verbal en PDF (D51) ; 3. stupéfiants : comptage mensuel planifié, rappel au pharmacien responsable, dernier comptage sur la fiche et dans le registre (D52) ; 4. comptage tournant : classes ABC d'après les ventes, fréquence par classe, feuille « à compter » (D53) ; 5. analyse de la démarque (écarts par pharmacie, mois, motif, produit, compteur) ; traductions, README, démo |
| **10** ✅ (rappels de lots et pharmacovigilance) | retirer vite un lot dangereux, prévenir les patients | 1. fiche de rappel lancée par un manager : lots marqués, stock de toutes les pharmacies en quarantaine, stock trouvé figé, activités aux pharmaciens responsables (D54) ; 2. caisse : lot rappelé ni proposé ni vendu, vente hors ligne signalée à la synchronisation (D54) ; 3. ventes du lot, patients à prévenir et suivi, journal PDF khmer / anglais (D55) ; 4. retour au fournisseur par pharmacie ou procès-verbal de destruction, stock restant, clôture (D56) ; 5. déclarations d'effets indésirables, PDF pour le Ministère (D57) ; traductions, README, démo |
| **11** ✅ (contrôle de caisse) | savoir où va l'argent | 1. clôture en deux devises : fond et comptage en dollars et en riels enregistrés sur la session, écart par devise, motif et activité au-delà d'un seuil (D58) ; 2. rapport de clôture bilingue (ticket Z) : ventes par moyen de paiement, rendus, remises, retours, écarts (D58) ; 3. écarts de caisse par responsable de session, employés qui ont encaissé, analyse « Cash differences » (D59) ; 4. KHQR : état de vérification de chaque paiement, revérification de nuit des paiements confirmés à la main, signalement (D60) ; 5. remises au-delà d'un plafond et retours validés par le code d'un pharmacien, lignes effacées journalisées, analyse par employé (D61) ; 6. dépôts en banque : registre par pharmacie, espèces à déposer d'après les clôtures, rappel (D62) ; traductions, README, démo |
| **12** ✅ (conseil au comptoir) | délivrer juste, expliquer au patient | 1. posologie structurée à la caisse (quantité par prise, prises par jour, moments, repas, durée), posologie habituelle sur la fiche du médicament, phrases fixes en khmer et en anglais (D63) ; 2. étiquette de délivrance imprimée après le ticket, une par médicament, avec pictogrammes (D64) ; 3. équivalents génériques en stock (même nom générique, dosage et forme) proposés quand un médicament manque (D65) ; 4. contre-indications du médicament (âge minimum, grossesse, allaitement) et interactions d'une liste tenue par les pharmaciens, alertes à la caisse (D66) ; traductions, README, démo |
| **13** ✅ (clients pros et fidélité) | vendre aux cliniques et fidéliser | modules `chantrea_pharmacie_clients` et `chantrea_pharmacie_fidelite` (seul à dépendre de `pos_loyalty`). 1. clients pros (clinique, ONG, entreprise, autre pharmacie) : vente à crédit par le moyen natif « Customer Account », réservée aux clients autorisés, tarif du client (liste de prix native) proposé par la caisse (D67) ; 2. plafond : dette du client (comptabilisée + ventes à crédit pas encore clôturées) + vente en cours au-delà du plafond, ou facture en retard au-delà d'un délai : code d'un pharmacien (D68) ; 3. facturation au choix dans les réglages, par vente ou mensuelle (une facture par client et par caisse le 1ᵉʳ du mois, regroupement natif des ventes de caisse) ; relevé de compte PDF khmer / anglais ; relances à 15, 30 et 60 jours (D69) ; 4. fidélité native, points et récompenses hors médicaments, clients pros exclus (D70) ; traductions, README, démo |
| **14** ✅ (tableau de bord du gérant) | piloter d'un coup d'œil | module `chantrea_pharmacie_tableau`. 1. indicateurs calculés par le serveur pour une pharmacie ou toutes : chiffre d'affaires hors taxes, marge et taux, ventes et panier moyen, écarts d'inventaire et pertes détruites, écarts de caisse ; au jour : valeur du stock, ruptures, à commander, lots périmés et bientôt périmés, risque de péremption, rappels en cours, espèces à déposer (D71, D73) ; 2. périodes jour, semaine, mois (défaut), année, navigation, comparaison **à date égale** à la période précédente et à l'an dernier (D73) ; accès : managers (toutes les pharmacies et le consolidé), pharmacien responsable (sa pharmacie) (D72) ; 3. page dédiée (composant OWL, menu Pharmacies › Dashboard) : tuiles avec flèches, chaque tuile ouvre l'analyse ou la liste existante, ventes des 13 derniers mois en graphique, points d'attention (D71) ; 4. résumé hebdomadaire par courriel le lundi à 7 h : consolidé aux managers, sa pharmacie au pharmacien responsable, dans la langue de chacun (D74) ; 5. traductions, README, démo, tests |
| **15** ✅ (achats groupés) | acheter mieux | module `chantrea_pharmacie_achats` (dépend de `chantrea_pharmacie_registres` et de `purchase_stock`, application native déjà installée). 1. droits : le pharmacien prépare les demandes de prix de ses pharmacies, seul un manager des pharmacies confirme une commande (D75) ; 2. **achat groupé** : fiche par fournisseur, quantités par pharmacie préremplies par les besoins (couverture du lot 7), arrondies aux boîtes du fournisseur, prix du total ; livraison au choix par achat : une commande reçue par une pharmacie qui répartit (transferts préparés avec les lots reçus, FEFO, valorisés au prix d'achat, prorata si la réception est incomplète), ou une commande par pharmacie (D76) ; 3. **prix fournisseurs** : comparaison par médicament ramenée à l'unité (dernier prix, moyenne sur 12 mois, tarif), tarif mis à jour à chaque commande confirmée et commun aux pharmacies, tarifs de la société mère visibles des branches, ligne signalée quand un autre fournisseur est moins cher (D77) ; 4. **prix d'achat au-dessus du prix de vente** ou marge sous un seuil : ligne signalée, prix acceptés par le manager à la confirmation, liste des médicaments à marge trop faible (D78) ; 5. **avoirs fournisseur** : avoir attendu à chaque retour au fournisseur validé (lots 8 et 10) au prix d'achat d'origine, retour lié à la commande d'origine (part pas encore facturée déduite de la facture), avoir natif créé depuis la fiche ou rattaché, relance après N jours, abandon motivé (D79) ; 6. traductions, README, démo (`--achats`), tests (16) |
| **16** ✅ (prêt pour la production) | mettre un vrai client en service sans risque | 1. **second audit de sécurité** des lots 7 à 15 (D80) : 24 failles corrigées (S6 à S29), une attaque par test (`tests/test_audit_lot16.py`), notamment confirmation d'une commande par un pharmacien, comptage sur le stock d'une autre pharmacie, jeton d'accord non lié à ce qui est approuvé (désormais une portée par objet et le plafond signé), état KHQR venu de la caisse (désormais vérification notée par le serveur) ; risques résiduels : R5, R7 acceptés ; R6 (données des autres pharmacies), R8 (dettes des clients pros), R9 (responsable d'un écart confirmé par code), R10 (prix baissé signalé) traités — `AUDIT_SECURITE.md` ; 2. **base de charge** (`scripts/charge_pharmacie.sh`, projet Compose « charge ») : 10 pharmacies, 1 500 médicaments, 108 000 ventes (8 mois : génération arrêtée faute de mémoire, ton choix) (D81) ; 3. **mesures et corrections** (`scripts/mesures_pharmacie.sh`, `PERFORMANCES.md`) : tableau de bord 44 s → 2 s, valeur du stock 47 s → 0,05 s, caisse 9 s → 2,8 s, réappro 64 s → 20 s, couverture et marge faible sous 2 s ; 4. **un serveur par client** (D82) : `mettre_a_jour.sh` installe les nouveaux modules du profil, scripts de sauvegarde et d'essai sur le fichier de réglages choisi, guide `EXPLOITATION.md` (tailles de serveur estimées) ; 5. **essais** : installation neuve d'un client sans démo comme sur un serveur, courriels, sauvegarde, restauration et alerte réussis ; démo mise à jour ; suite complète verte (307 tests) |
| **17** ✅ (tiers payant et assurances) | faire payer une part par l'assureur, l'employeur ou l'ONG | module `chantrea_pharmacie_tiers_payant` (dépend de `chantrea_pharmacie_clients`). 1. **organismes** paramétrables (assureur, employeur, ONG, organisme public) : partenaire facturé, taux de prise en charge, plafond par vente et par an et par adhérent, ordonnance exigée ou non, médicaments seulement, classes exclues, délai de paiement (D83) ; **adhésions** sur la fiche du patient : organisme, numéro de carte, ayant droit, validité, plafond annuel propre, photo de la carte (D84) ; 2. **caisse** : moyen de paiement « Tiers payant » sur les caisses des pharmacies ; le patient choisi, la caisse demande au serveur la part du tiers (lignes couvertes × taux, plafonds, ce qui reste sur l'année) et la met en paiement ; hors ligne, taux appliqué et vente signalée ; au serveur, la prise en charge est enregistrée et recalculée, tout écart signalé (D85) ; 3. **comptabilité** : à la clôture de la session, la part du tiers devient une créance sur l'organisme, vente par vente (pas sur le patient) (D86) ; 4. **bordereau mensuel** par organisme et pharmacie : PDF khmer / anglais (patient, carte, ordonnance, médicaments, part du tiers), envoi par courriel, échéance, état d'après les paiements rapprochés ; **refus** d'une vente par l'organisme, au choix du manager : repris sur le patient (il doit la somme) ou passé en perte avec un motif (D87) ; 5. traductions, README, démo (`--tiers`), tour de caisse. Fait : 7 tests Python dont le tour, test Node de la règle hors ligne. Limites : pas de remboursement par le moyen « Tiers payant » (retour régularisé à la main), pas d'échange électronique avec les assureurs |
| **18** ✅ (déclarations fiscales) | déclarer juste, sans ressaisie | modules `chantrea_kh_declarations` et `chantrea_kh_caminv` (cambodgiens, génériques, D88). 1. **T7001** mensuelle pour la société (pharmacies en annexe) d'après les écritures validées : cases lues dans `l10n_kh`, ventes classées selon le numéro de TVA de l'acheteur, riels au taux GDT du jour, détail de chaque case, validation qui fige les chiffres et verrouille le mois, PDF khmer / anglais (D89) ; 2. **acompte sur l'impôt sur le bénéfice** : taux réglable (1 % à confirmer) × chiffre d'affaires, crédit reporté (D90) ; 3. **livres des achats et des ventes** en Excel (D91) ; 4. **WT003** retenues à la source (D92) ; 5. contrôle des taxes des médicaments (D93) ; 6. **CamInv** : factures et avoirs aux clients assujettis en UBL 2.1, connexion, envoi, statuts, QR de vérification ; inactif sans identifiants de la GDDE, testé contre un faux serveur (D94) ; 7. traductions, README, démo (`--fiscal`), tests. Fait : 13 tests (6 déclarations, 7 CamInv contre un faux serveur) ; T7001 de novembre de la démo en 0,2 s. Limites : crédit de TVA du mois précédent non reporté (absent du formulaire de `l10n_kh`), taux de l'acompte et modèle Excel à confirmer par le comptable, CamInv jamais essayé contre le vrai serveur (identifiants de la GDDE) |
| **19** (commandes à distance) | servir le patient sans qu'il se déplace | module `chantrea_pharmacie_distance` (D95). 1. **Commandes à distance** : pharmacie, patient, canal (Telegram ou saisie par le personnel), texte et photos d'ordonnance, mode de remise, adresse et zone, états, échanges avec le patient ; réglages, zones de livraison et frais, droits par pharmacie (D95) ; 2. **bot Telegram** : relevé chaque minute (pas d'adresse publique), langue, téléphone partagé → fiche patient, choix de la pharmacie et de la remise, texte et photos, messages du pharmacien relayés, limites contre les abus ; inactif sans jeton (D96) ; 3. **préparation à la caisse** : la demande s'ouvre en ticket avec tous les contrôles (lots, interactions, ordonnance, code du pharmacien) ; « Prête » enregistre la préparation sur la commande (pas de ticket en brouillon : il bloquerait la clôture de la session) et le serveur revérifie la règle d'ordonnance (D97, D98) ; 4. **paiement** : montant et QR KHQR envoyés au patient, paiement relevé auprès de Bakong et repris à la remise comme paiement vérifié ; sinon paiement à la remise (D99) ; 5. **remise** : retrait (patient prévenu), livraison par la pharmacie (frais par zone), coursier externe (frais saisis), modes proposés au choix dans les réglages ; le ticket est encaissé quand l'argent est là ; annulation, relances (D100) ; 6. traductions (dont les messages du bot en khmer), README, démo `--distance`, tests (faux Telegram, faux Bakong, tour de caisse) |
| **20** ✅ (troisième audit et charge) | mettre les lots 17 à 19 en production sans risque | 1. **troisième audit de sécurité** (D101) : `chantrea_pharmacie_tiers_payant`, `chantrea_kh_declarations`, `chantrea_kh_caminv`, `chantrea_pharmacie_distance` et ce que ces lots ont changé dans `chantrea_pharmacie_pos`, `chantrea_pharmacie_clients`, `chantrea_pharmacie` ; même modèle d'attaque qu'aux deux premiers audits (appel direct de toute méthode publique, vente fabriquée envoyée à `sync_from_ui`), plus un **attaquant extérieur** : n'importe qui peut écrire au bot Telegram (contact d'une autre personne, flot de messages, gros fichiers, fichiers piégés, texte HTML) ; 2. **un test par attaque** (`tests/test_audit_lot20.py` de chaque module), failles corrigées, constats S30 et suivants et risques résiduels dans `AUDIT_SECURITE.md` ; 3. **base de charge complétée** (choix de l'utilisateur, D102) : modules des lots 17 à 19 installés sur la base de charge, 3 mois d'activité ajoutés (organismes et cartes, environ 10 % des ventes en tiers payant, commandes à distance chaque jour, factures aux clients assujettis) ; 4. **mesures et corrections** : T7001, WT003 et livres d'un mois pour 10 pharmacies, bordereaux, part du tiers à la caisse, chargement de la caisse, liste des commandes, relevé du bot, tâches planifiées, avec les objectifs de D81 (`PERFORMANCES.md`) ; 5. traductions des nouveaux messages, suites complètes. Fait : 41 failles corrigées (S30 à S70), 40 tests d'attaque, R11 (cartes de tiers payant modifiables par tout pharmacien) traité par un signalement ; base de charge : 1 109 ventes en tiers payant, 2 761 commandes à distance, 72 bordereaux, 529 factures ; toutes les mesures sous l'objectif (T7001 0,21 s, part du tiers 0,03 s), après trois corrections (marge faible 20 s → 1,5 s, commande fournisseur 2,3 s → 0,34 s, tableau de bord de toutes les pharmacies 2,8 s → 1,9 s) ; suite pharmacie verte (383 tests), suite Chantrea Systems verte (152 tests) |
| **21** ✅ (équipes et pharmacien présent ; feu vert le 06/12/2026, réglages de D103-D107 encore « Proposé ») | ne jamais délivrer sans pharmacien | module `chantrea_pharmacie_equipes` (dépend de `chantrea_pharmacie_tableau` et de `hr_attendance`, natif). 1. **pointage** : borne par pharmacie avec PIN obligatoire et blocage après 5 PIN faux, pointage d'arrivée et de départ à la caisse avec le code de validation (D103) ; 2. **pharmacien présent** : médicaments « conseil », sur ordonnance et stupéfiants bloqués à la caisse sans pharmacien pointé, accord d'un manager avec son code et un motif, contrôle du serveur à la réception, hors ligne signalé (D104) ; 3. **planning** des équipes par pharmacie, semaine recopiée, couverture comparée aux horaires d'ouverture, trous envoyés aux managers le jeudi (D105) ; 4. **périodes sans pharmacien** relevées toutes les 15 minutes, activité aux managers, tableau de bord (D106) ; 5. **relevé des heures** mensuel pour la paie, PDF khmer / anglais et Excel (D107) ; 6. traductions, README, démo `--equipes`, tests (dont un tour de caisse) |
| **22** ✅ (guides utilisateur ; feu vert le 06/12/2026) | former le personnel du premier client | module `chantrea_pharmacie_guides`, sources dans `docs/pharmacy/guides/` (D108-D113). 1. **outillage** : feuille de style d'impression khmer / anglais, `scripts/guides_pharmacie.sh` (captures Playwright sur la démo dans la langue du guide, PDF par wkhtmltopdf de l'image Odoo) ; 2. **module** : menu *Pharmacies › Guides* selon le rôle et la langue, lien *Guide* dans la caisse, contrôleur qui vérifie le rôle, tests ; 3. **guides** caissier, pharmacien, manager, administrateur, en anglais puis en khmer ; 4. **fiches** d'une page par rôle ; 5. traductions, README, liste de relecture du khmer, PDF vérifiés page par page  ; 6. **écrans d'Odoo en khmer** (D112) : mécanisme de traduction des textes d'Odoo/OCA déplacé de `chantrea_portail` vers `chantrea_kh`, quelque 4 600 textes vus par le personnel traduits dans `chantrea_pharmacie/i18n_clients` (`scripts/lib/textes_odoo_pharmacie.py` refait la liste), `chantrea_kh` et `chantrea_kh_facture` traduits ; 7. **dates khmères** dans Chrome (D113) ; 8. défauts vus en préparant les guides corrigés (règle des ordonnances à distance lue sur la société mère, démo du lot 19, fautes de khmer) |
| **23** ✅ (hors ligne et alertes ; feu vert le 11/12/2026, D114-D118 validées) | une caisse qui tient sans réseau, un gérant prévenu sans ouvrir Odoo | **A. Caisse hors ligne** (D114, D115) : 1. ✅ tour de caisse avec coupure réseau (utilitaire d'Odoo) : vente sur ordonnance, code du pharmacien injoignable, repli sur le PIN de la caisse, vente rejouée au retour du réseau et signalée ; dérogation et stupéfiant hors ligne (PIN de la caisse), pointage hors ligne refusé avec renvoi à la borne, accord d'un manager sans pharmacien au PIN de la caisse (tours) ; **limite** : hors ligne, seul un manager employé de la pharmacie (chargé par la caisse avec son PIN) peut approuver, pas celui de la société mère ; 2. ✅ rejeu de la file (doublons, ordre, lot périmé ou rappelé entre-temps, pharmacien plus présent) : le serveur note l'anomalie sans annuler la vente payée (D10) ; 3. ✅ essai de charge de la synchronisation (file de 60 ventes : 0,31 s par vente ; trois caisses en parallèle sur le même lot : `scripts/essai_caisses_paralleles.sh`, 120 ventes sans perte ni doublon) ; 4. défauts trouvés corrigés. **B. Alertes poussées** (D116 à D118), module `chantrea_pharmacie_alertes` (dépend de `chantrea_pharmacie_tableau` et `chantrea_pharmacie_equipes`) : 5. ✅ destinataires et canaux par pharmacie (courriel, Telegram), réglages, droits ; 6. ✅ **résumé quotidien** (péremptions, ruptures, écarts de caisse, pointages manquants, commandes à distance en attente) ; 7. ✅ **alertes immédiates** (dérogation, stupéfiant, rappel de lot, anomalie de synchronisation) avec regroupement contre l'inondation ; ventes sans pharmacien pointé : une alerte par période sans pharmacien, pas une par vente (choix du 11/12/2026) ; 8. ✅ traductions fr/km, README, tests (11) ; 9. ✅ démo `--alertes` (destinataires, alertes de l'historique, résumé envoyé) ; suite pharmacie verte le 11/12/2026 (439 tests) |
| **25** ✅ (choisi le 12/12/2026 avec 26 et 27, dans cet ordre ; feu vert le 12/12/2026, D119-D123 validées) | une vente à vérifier se vérifie une fois, en lot, sans noyer le pharmacien | dans `chantrea_pharmacie_pos` et `chantrea_pharmacie_registres` (pas de nouveau module). 1. **causes structurées** (D119) : chaque écart porte une cause (délivrance, lot, remise ou retour, tarif, pharmacien absent, tiers payant, commande à distance, fidélité, autre), gardée sur la vente en lignes d'écart (`chantrea.vente.ecart`) ; anciennes ventes reprises, cause retrouvée en refaisant le contrôle dans chaque langue puis par le début du texte, sinon « autre » (démo : 1 430 écarts, aucun « autre ») ; 2. **vérification** (D120) : « Mark as checked » sur une ou plusieurs ventes, conclusion (justifiée, corrigée, signalée) et commentaire, date et auteur gardés ; réservée au pharmacien responsable de la pharmacie et aux managers, jamais par celui qui a fait la vente ou donné l'accord (elle revient alors à un manager) ; 3. **liste de contrôle** : « Sales to check » regroupée par cause et par pharmacie, filtre en retard, ventes vérifiées dans l'historique ; 4. **plus d'activité par vente** (D121) : activités « Check the sale » supprimées (les ouvertes sont closes à la mise à jour) ; compteur dans le tableau de bord et le résumé quotidien ; 5. **relance** (D122) : non vérifiée après 3 jours (réglable) = en retard, signalée aux managers dans le résumé quotidien ; 6. **tickets abandonnés** (D123) : tout ticket supprimé à la caisse avec des articles est envoyé au serveur par la file de la caisse (même hors ligne) avec produits, quantités, montant, heure et employé ; analyse « Discounts and refunds » par employé : le ticket devient une vente annulée marquée « Abandoned ticket », sans stock ni contrôle ; 7. traductions fr/km, README, tests (`test_verification.py`, tour `ChantreaPharmacieTicketAbandonne` hors ligne), démo (`--verifications` : historique de plus de 5 jours vérifié par le manager). Correctif trouvé par le tour : le champ calculé « en retard » lisait la société mère sans `sudo`, la synchronisation d'une vente par un utilisateur qui ne la voit pas échouait (refus d'accès) |
| **26** ✅ (détaillé le 12/12/2026 avec l'utilisateur ; feu vert le 12/12/2026, D124-D127 validées) | équilibrage du stock entre pharmacies | dans `chantrea_pharmacie_registres` (couverture, risque de péremption et routes existent) et `chantrea_pharmacie_achats` (demandes de prix), tableau dans `chantrea_pharmacie_tableau`. 1. ✅ **propositions** (D124) : surstock contre « à commander », lot à risque de péremption vers la pharmacie qui vend plus vite, stock dormant vendu ailleurs ; 2. ✅ **calcul** chaque nuit et bouton « Recompute », une proposition par paire de pharmacies, lignes par médicament et lot (D125) ; 3. ✅ **garde-fous** (D126) : 30 jours de couverture gardés à la source, 20 $ minimum par proposition, pharmacies reliées seulement, stupéfiants exclus, chaîne du froid signalée, réglages ; 4. ✅ **validation** par un manager (quantités modifiables, refus motivé), sortie préparée en FEFO à la source, réception à la destination (D125) ; 5. ✅ **avant l'achat** : sur une demande de prix, lignes qu'une autre pharmacie peut fournir, bouton « Transfer instead » (D124) ; 6. ✅ **gains** (D127) : péremption évitée (lot transféré puis vendu là-bas) et achats évités, tuile du tableau de bord et résumé hebdomadaire, analyse des transferts ; 7. ✅ traductions fr/km, README, tests (`test_equilibrage.py` dans registres et achats, tableau), démo `--equilibrage` (pharmacies reliées dans les deux sens, demande de prix d'Angkor remplacée par un transfert reçu : 24 $ d'achat évité ; lots d'Angkor à risque proposés à Phnom Penh, 42 $ à valider). Le calcul suit la règle « à commander » du lot 7 : un surstock ne part que vers une pharmacie dont le stock ne tient plus le délai fournisseur ; le lot à risque est réservé tel quel sur la sortie, le reste en FEFO ; l'état, les pharmacies et le coût ne s'écrivent pas à la main (audit du lot 16) |
| **27** ✅ (détaillé le 12/12/2026 avec l'utilisateur ; feu vert le 12/12/2026, D128-D131 validées) | prix de vente et étiquettes de rayon | nouveau module `chantrea_pharmacie_prix` (dépend de `chantrea_pharmacie_achats` pour le coût d'achat et de `chantrea_pharmacie_tableau`). 1. ✅ **politique** (D128) : coefficient du médicament, de sa classe thérapeutique (ou d'une parente), de sa catégorie (ou d'une parente), sinon des paramètres (0 à l'installation : rien n'est proposé) ; prix manuel par médicament ; coût de référence = dernier prix d'achat confirmé à l'unité, toutes pharmacies, sinon coût d'Odoo le plus haut ; réglages réservés aux managers ; la liste des prix changés sert d'aperçu avant application ; 2. ✅ **arrondi** au pas supérieur, 0,05 $ par défaut, réglable par classe ou catégorie (D129) ; 3. ✅ **prix changés** (D130) : à la confirmation d'un achat et chaque nuit (la réception ne change pas le coût de référence, tiré des commandes confirmées), proposition au-delà de 3 % (réglable), une seule ouverte par produit, nouveau prix modifiable, validation ou refus en lot par un manager, refus non reproposé au même prix ; 4. ✅ **historique** des prix publics (toute modification, à la main comprise, avec l'auteur) ; 5. ✅ **étiquettes de rayon** : format « Pharmacy shelf labels 3 x 8 » de l'assistant d'Odoo (A4, 70 × 37 mm), nom anglais et khmer, dosage, forme, code-barres, prix TTC en $ et en ៛ au taux de la pharmacie, depuis les médicaments, les prix changés ou la liste « Shelf labels to print » (marque effacée à l'impression) (D131) ; 6. ✅ marge hors taxes de chaque proposition, point d'attention du tableau de bord pour les managers ; 7. ✅ traductions fr/km, README, tests (`test_prix.py`), démo `--prix` (coefficient 1,6, antibiotiques 1,5, diabète 1,4, asthme 1,5, arrondi 0,01 $ pour la catégorie des médicaments vendus au comprimé ; trois prix appliqués dont un ajusté, un refusé, six à valider, trois étiquettes à réimprimer) |
| **31** ✅ (choisi le 12/12/2026 avec 30 et 32, dans cet ordre ; détaillé le 12/12/2026 avec l'utilisateur, D132-D133 ; **feu vert le 12/12/2026, poussé**) | mettre les lots 21 à 27 en production sans risque | 1. **quatrième audit de sécurité** (D132) : `chantrea_pharmacie_equipes`, `chantrea_pharmacie_alertes`, `chantrea_pharmacie_prix` et ce que les lots 21 à 27 ont changé dans `chantrea_pharmacie_pos` (pharmacien présent, caisse hors ligne, ventes à vérifier, tickets abandonnés), `chantrea_pharmacie_registres` (équilibrage), `chantrea_pharmacie_achats` (« Transfer instead »), `chantrea_pharmacie_tableau` ; même modèle d'attaque qu'aux lots 16 et 20 (utilisateur connecté qui appelle toute méthode publique, vente fabriquée ou rejouée envoyée à `sync_from_ui`), plus les données de santé dans les alertes ; audit fait par Claude seul ; 2. **un test par attaque** (`tests/test_audit_lot31.py` de chaque module), constats S71 et suivants et risques résiduels dans `AUDIT_SECURITE.md` ; 3. **base de charge complétée** (D133) : modules des lots 21 à 27 installés, 3 mois d'activité ajoutés (équipes et pointages, ventes à vérifier, équilibrage, prix et historique) ; 4. **mesures et corrections** avec les objectifs de D81 : calculs de nuit (prix, équilibrage, périodes sans pharmacien), listes des ventes à vérifier et des prix changés, tableau de bord, chargement de la caisse ; **synchronisation hors ligne** de trois caisses en parallèle sur la base de charge (`scripts/essai_caisses_paralleles.sh`, demandé par `PERFORMANCES.md` avant une mise en service) ; 5. traductions des nouveaux messages, suites complètes. **Résultat** : 1. ✅ quatre relectures (équilibrage et achats, prix et alertes, équipes et guides, caisse) ; 2. ✅ **29 failles corrigées (S71 à S99)**, chacune couverte par un test (`test_audit_lot31.py` de six modules), dont trois hautes : sociétés d'une proposition d'équilibrage réécrites pour sortir le stock d'une pharmacie qu'on n'a pas (S71), ordonnance vérifiée d'une autre vente réutilisée pour un stupéfiant (S78), borne de pointage au PIN de la caisse dont chaque caisse reçoit l'empreinte (S84, la borne demande maintenant le code de validation ; guides refaits) ; **trois risques résiduels tranchés le 12/12/2026** : R12 gardé, une alerte « code bloqué » prévient la pharmacie ; R13 gardé ; R14 historisé (*Pricelist rule history*, et création avec une politique de prix réservée aux managers) ; 3. ✅ base de charge complétée (25 min ; migration du lot 25 : 11 min 44 s pour 16 465 ventes) ; 4. ✅ mesures toutes dans les objectifs après une correction (couverture du stock d'une pharmacie 7,45 s → 0,86 s, tableau de bord d'une pharmacie 3,40 s → 0,69 s) ; trois caisses en parallèle sur la base de charge : 120 ventes sans perte ni doublon ; 5. ✅ traductions fr/km, README, suite pharmacie verte (506 tests après R12 et R14) |
| **30** ✅ (choisi le 12/12/2026 ; détaillé le 12/12/2026 avec l'utilisateur, D134-D138 ; **feu vert le 14/12/2026, poussé**) | clients pros : encaisser les dettes à la caisse | dans `chantrea_pharmacie_clients` : 1. **règlement à la caisse** (D134, D135) : bouton *Settle debt* au client pro choisi, factures impayées de toutes les pharmacies et ventes à crédit pas encore facturées lues au serveur, plus anciennes cochées, dernière partielle, jamais plus que le dû ; espèces $ / ៛ ou KHQR vérifié par Bakong, tout caissier, en ligne seulement ; vente à 0 $ « règlement de dette » (moyen +X, *Customer Account* −X), hors chiffre d'affaires et analyses des ventes ; contrôlé par le serveur (client pro, factures à lui, montants) ; 2. **lettrage** à la clôture de la session (D136), factures d'autres pharmacies comprises, crédit lettré sur la facture mensuelle pour les ventes pas encore facturées ; dette, relevé, relances et caisse tiennent compte des règlements des sessions ouvertes ; 3. **reçu** bilingue, ligne au rapport de clôture, paiements au relevé de compte (D137) ; nouveau module `chantrea_pharmacie_banque` (dépend de `chantrea_pharmacie_tableau`) : 4. **relevé bancaire KHQR** (D138) : formats de relevé par banque, import CSV par un manager, appariement par référence Bakong puis montant / devise / heure, écarts signalés (liste, tableau de bord, résumé quotidien) ; 5. tours de caisse (règlement partiel, autre pharmacie, KHQR), tests Python (lettrage, sessions ouvertes, attaques : facture d'un autre client, montant négatif ou au-delà du dû, vente fabriquée), traductions fr/km, README, guides du caissier et du manager (en / km, PDF), démo `--releve` (relevé d'exemple avec deux paiements manquants et un virement). Fait : règlement sur un ticket sans article (moyen +X, *Customer Account* −X), lettré à la clôture par la session (factures d'une autre pharmacie comprises), crédit d'un règlement de ventes non facturées lettré sur leur facture ; dette, retard, relances et relevé tiennent compte des sessions ouvertes ; contrôles à la synchronisation ; R8 assoupli (le caissier voit les factures impayées du client qu'il encaisse, pas son plafond ni son retard) ; relevé : référence Bakong (entière ou 8 caractères), sinon montant / devise / heure ou jour, absents retrouvés sur un relevé suivant, explications, points d'attention ; tour de caisse du règlement partiel, tests Python et Node ; guides du caissier et du manager complétés (sans nouvelles captures) |
| **32** ✅ (choisi le 12/12/2026 ; détaillé le 14/12/2026 avec l'utilisateur, D139-D145 ; **codé le 14/12/2026, feu vert le 14/12/2026, poussé**) | déstockage des lots bientôt périmés | nouveau module `chantrea_pharmacie_destockage` (dépend de `chantrea_pharmacie_prix`, qui apporte caisse, registres, équilibrage et tableau de bord ; aucune dépendance nouvelle) : 1. **réglages et exclusions** (D139, D141, D143) : paliers 120 / 90 / 60 jours → 20 / 35 / 50 %, arrêt à 30 jours, classe thérapeutique exclue ; libre, conseil et parapharmacie seulement ; 2. **propositions** (D140) : chaque nuit après l'équilibrage, lots à risque sans transfert ni retour, prix réduit arrondi, plancher au coût, liste *Short-expiry discounts* validée ou refusée en lot par un manager, palier suivant reproposé, forçage sous le coût motivé et historisé ; 3. **caisse** (D142) : lots en déstockage chargés, remise d'office sur la ligne du lot, hors plafond des remises, pas de cumul avec le tarif pro, pas de points, date de péremption sur le ticket ; contrôles du serveur à la synchronisation ; 4. **arrêt** (D143) : à 30 jours, quarantaine et activité retour / destruction ; 5. **pastilles** (D144) : une par boîte, planche A4 ou imprimante d'étiquettes ; 6. **suivi** (D145) : péremption évitée, remises, points d'attention, résumé quotidien, analyse ; 7. tests Python (exclusions, paliers, plancher, équilibrage prioritaire, arrêt, droits ; attaques : remise de déstockage sur un autre lot ou plus forte, manager d'une autre pharmacie, vente fabriquée), tour de caisse (remise d'office, ticket), Node, traductions fr / km, README, guides du manager et du caissier (en / km), démo `--destockage` ; Fait : propositions de la nuit à la fin de la tâche des péremptions (après risque et équilibrage), une par lot et par pharmacie, au palier atteint ; lot exclu s'il part dans un transfert d'équilibrage proposé ou validé ou dans un retour au fournisseur pas fait ; antibiotiques exclus comme les médicaments sur ordonnance ; prix réduit sur la liste de prix de la pharmacie, plancher au plus bas prix arrondi qui couvre le coût hors taxes (*Limited by the cost*), forçage sous le coût motivé et gardé dans l'historique de la fiche ; validation par un manager **de la pharmacie** ; caisse : remise posée d'office au lot (FEFO, lot changé, répartition sur les lots suivants, tarif changé), remise qui mène au prix réduit sans le passer, remise manuelle en plus soumise à D61 (point d'extension `_chantrea_remise_soumise_accord` / `chantreaRemiseSoumiseAccord` ajouté à `chantrea_pharmacie_pos`), fidélité sans points ni récompense sur ces lignes (`chantrea_pharmacie_fidelite` lit le champ, sans dépendance) ; serveur : ligne reliée à la remise validée à la date de la vente, sinon cause *Short-expiry discount* ; pastilles **par boîte** (plus grand conditionnement du produit) ; tuile *Saved by short-expiry sales*, points d'attention, analyse *Short-expiry sales* ; 12 tests Python, 1 tour de caisse, 5 tests Node ; guides du caissier, du pharmacien et du manager complétés (sans nouvelles captures) |
| **33** (choisi le 14/12/2026 avec 34, dans cet ordre ; détaillé le 14/12/2026 avec l'utilisateur, D146-D148 ; **fait le 14/12/2026 ; R15 et R16 gardés, R17 traité (cartes de fidélité modifiées par les managers seulement) le 15/12/2026 ; feu vert le 15/12/2026**) | mettre les lots 30 et 32 en production sans risque | 1. **cinquième audit de sécurité** (D146) : `chantrea_pharmacie_banque` (formats, import CSV, appariement, explications), `chantrea_pharmacie_destockage` (propositions, validation, forçage sous le coût, pastilles, arrêt), règlement des dettes de `chantrea_pharmacie_clients` (lecture des factures, contrôles à la synchronisation, lettrage à la clôture) et ce que ces lots ont changé dans `chantrea_pharmacie_pos` (remise soumise à l'accord), `chantrea_pharmacie_fidelite`, `chantrea_pharmacie_tableau` et `chantrea_pharmacie_alertes` ; même modèle d'attaque qu'aux lots 16, 20 et 31, plus les fichiers importés (formules, taille, encodage) ; audit fait par Claude seul ; 2. **contrôle des audits précédents** (D147) : S1 à S99 relus contre le code des lots 21 à 32, contournements traités comme des failles ; 3. **un test par attaque** (`tests/test_audit_lot33.py` de chaque module), constats S100 et suivants et risques résiduels dans `AUDIT_SECURITE.md` ; 4. **base de charge complétée** (D148, `charge_pharmacie.sh --lots-30-32`) : 3 mois de règlements, relevés et déstockages ; 5. **mesures et corrections** avec les objectifs de D81 : calcul de nuit avec le déstockage, chargement de la caisse (remises en cours), lettrage à la clôture, appariement d'un relevé d'un mois, listes et tableau de bord ; **synchronisation hors ligne** de trois caisses en parallèle sur la base de charge avec des lignes en déstockage, dont une remise arrêtée pendant la coupure ; 6. traductions des nouveaux messages, suites complètes, `PERFORMANCES.md`. **Résultat** : 1-3. ✅ **16 failles corrigées (S100 à S115)**, chacune couverte par un test vu en échec avant son correctif (`test_audit_lot33.py` de six modules), dont trois hautes : paiements (S100) et lignes (S101) d'une vente payée modifiables par le caissier après la synchronisation, points de fidélité annoncés par la caisse crédités sans plafond (S110) ; aussi : client, session et montants d'une vente payée (S114), relevé d'une autre pharmacie (S102), format partagé (S103), fichier remplacé ou relevé supprimé sans trace (S105, S112), explications sans auteur (S113), formules dans le fichier de la banque (S115), ligne de plusieurs lots en déstockage (S106), vente antidatée (S107), prix réduit nul (S109) ; contrôle des anciens constats : S98 contourné par des quantités négatives (S108), résumé quotidien sans le rôle du destinataire (S111) ; trois risques résiduels tranchés le 15/12/2026 : R15 (15 minutes de tolérance) et R16 (client choisi à la caisse) gardés, R17 (R7 revu : carte de fidélité modifiable par un caissier) traité, cartes et historique modifiés par les managers seulement ; 4. ✅ base de charge complétée (30 clients pros, 98 règlements, 30 relevés, 206 ventes en déstockage, 102 propositions) ; 5. ✅ mesures dans les objectifs (tableau de bord annuel de toutes les pharmacies toujours à la limite : 2,22 s) ; un défaut corrigé (paliers suivants validés ensemble) ; trois caisses hors ligne sur la base de charge avec déstockage arrêté pendant la coupure : 120 ventes sans perte ni doublon, lignes reliées et signalées ; 6. ✅ traductions fr/km, README. |
| **34** (choisi le 14/12/2026, après 33 ; détaillé le 15/12/2026 avec l'utilisateur, D149-D152 ; **fait le 15/12/2026 ; feu vert le 15/12/2026**) | limites du comptoir levées | 1. **interactions** revérifiées par la caisse au choix ou au changement du patient, une seule fenêtre ; serveur : interaction avec l'historique non confirmée → vente à vérifier (D149) ; 2. **stock réservé** dès « Order ready » d'une commande à distance, déduit à la caisse et dans le stock disponible, libéré à la remise ou à l'annulation ; lot réservé pris hors ligne → vente à vérifier, commande avertie (D150) ; 3. **âge, grossesse, allaitement** sur la fiche (pharmaciens, consentement, grossesse jusqu'au terme, allaitement revu après 6 mois), vérifiés par la caisse ; information manquante demandée et enregistrée (D151) ; 4. **Telegram** : lien à usage unique de 15 minutes depuis les préférences, /stop, plus de numéro saisi à la main (D152) ; fr / km, README, tests Python, Node et tours de caisse (dont hors ligne), démo, guides du caissier, du pharmacien et du manager complétés ; suite pharmacie verte. |
| **36** (choisi le 15/12/2026 avec 37, dans cet ordre ; détaillé le 15/12/2026 avec l'utilisateur, D153-D155 ; **fait le 15/12/2026** : 9 failles corrigées, S116 à S124 ; R18 et R19 gardés ; **feu vert le 15/12/2026**) | mettre le lot 34 en production sans risque | 1. **sixième audit de sécurité** (D153) : données de santé de la fiche et de la caisse, accord « contre-indiqué » et contrôles du serveur, stock mis de côté et ses déductions, lien Telegram ; même modèle d'attaque qu'aux lots 16, 20, 31 et 33, plus le bot écrit depuis n'importe quel compte ; audit fait par Claude seul ; 2. **contrôle des audits précédents** (D154) : S1 à S115 relus contre le code du lot 34, contournements traités comme des failles ; 3. **un test par attaque** (`tests/test_audit_lot36.py` des modules touchés), constats S116 et suivants et risques résiduels dans `AUDIT_SECURITE.md` ; 4. **base de charge complétée** (D155, `charge_pharmacie.sh --lot-34`) : patients avec âge, grossesse ou allaitement, commandes à distance prêtes avec lots mis de côté ; 5. **mesures et corrections** avec les objectifs de D81 : couverture et risque avec la réserve, lots de la caisse, synchronisation d'une file de ventes avec les contrôles de l'historique ; 6. **trois caisses hors ligne** en parallèle sur la base de charge, avec une vente qui prend un lot mis de côté et un contre-indiqué approuvé ; 7. traductions fr / km des nouveaux messages, README, suite pharmacie verte |
| **37** (choisi le 15/12/2026, après 36 ; détaillé le 15/12/2026 avec l'utilisateur, D156-D159 ; **fait le 16/12/2026** : suite pharmacie verte, 586 tests ; instantané rechargé en 1,3 s sur la base de charge ; **feu vert le 16/12/2026**) | caisse hors ligne plus juste | 1. **stock hors ligne** (D156, `chantrea_pharmacie_pos`) : instantané des lots diminué des ventes payées de la caisse pas encore reçues par le serveur, rechargé toutes les 5 minutes en ligne (autres caisses, réceptions, lots mis de côté, rappels) ; lot épuisé plus proposé hors ligne, fin de lot vers le suivant ; 2. **tiers payant** (D157, `chantrea_pharmacie_tiers_payant`) : reste du plafond annuel de chaque carte chargé sans être affiché, part hors ligne plafonnée par ce reste moins les ventes de la session ; 3. **crédit pro** (D158, `chantrea_pharmacie_clients`) : crédit disponible et retard de chaque client pro chargés sans être affichés, vente hors ligne dans le disponible sans code, au-delà ou en retard code du pharmacien ; 4. **même ordonnance** (D159) : code du pharmacien redemandé pour un stupéfiant ou au-delà de 3 médicaments (réglable), serveur qui signale une reprise sans accord ; 5. tests Python, Node (calculs hors ligne) et tours de caisse coupée du réseau ; essai des trois caisses hors ligne rejoué ; 6. traductions fr / km, README, guides du caissier et du pharmacien, suite pharmacie verte |

À la fin de chaque lot : récapitulatif, test à la main, limites, mise à jour de ce plan et de
DECISIONS.md, puis attente du feu vert.

## 10. Points à vérifier pendant le développement

- ✅ Création d'une branche par un manager qui n'est pas administrateur : création en `sudo` limitée
  au groupe manager (`chantrea.pharmacie.create`), testée (`test_seul_un_manager_cree_une_pharmacie`,
  `test_managers_ont_acces_a_la_nouvelle_branche`) (D2, D24).
- ✅ Réapprovisionnement entre entrepôts de deux branches : transit inter-sociétés natif validé et
  utilisé au lot 3 (D36, `test_transferts`).
- ⏳ Rendu du khmer sur imprimante thermique : l'impression ePOS passe par une image du ticket
  dessinée par le navigateur, d'où la police embarquée ; **essai sur imprimante réelle à ta charge**.
- ✅ Valorisation du stock par entrepôt : rapport « Stock value by pharmacy » (valeur des quants par
  pharmacie, réservée par Odoo aux managers du stock), testé (`test_valeur_du_stock_par_pharmacie`).

Restent de ton côté : l'essai sur imprimante, la validation des décisions « Proposé » de
DECISIONS.md, celle des hypothèses
réglementaires (D16, D33) par le pharmacien responsable, et la relecture du khmer (`docs/RELECTURE_KM.md`).
