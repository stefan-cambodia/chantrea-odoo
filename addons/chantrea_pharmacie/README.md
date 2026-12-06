# chantrea_pharmacie — pharmacies au Cambodge

Socle back-office pour une entreprise qui exploite **une ou plusieurs pharmacies**, chacune avec une
ou plusieurs caisses. Une base Odoo par client (profil `pharmacie`, voir `docs/pharmacy/PLAN.md`).
Les règles réglementaires sont des hypothèses à faire valider par le pharmacien responsable :
elles sont réglables, jamais codées en dur (`docs/pharmacy/DECISIONS.md`).

## Ce que fait le module

**Pharmacies** (menu *Pharmacies › Pharmacies*)
- Une pharmacie = une **branche** de la société (adresse, téléphone, n° de TVA si assujettie) = un
  **entrepôt**. Enregistrer une nouvelle pharmacie crée sa branche, son entrepôt (sortie FEFO : premier
  périmé, premier sorti) et un emplacement **Quarantine** hors du stock vendu par les caisses ; le stock
  est mis à jour à chaque vente.
- Nom anglais et khmer, code court (5 caractères : code de l'entrepôt, préfixe des caisses), horaires,
  pharmacien responsable (employé coché « Pharmacist »), personnel (employés de la branche), liste de
  prix des caisses.
- Boutons : caisses, sessions ouvertes, ventes du jour, stock, licences, personnel ; bouton
  **New till** (caisse créée dans la branche, avec ses journaux et moyens de paiement).

**Licences** (menu *Pharmacies › Licences*) : type (Pharmacy, Depot A, Depot B — liste modifiable), numéro,
dates d'émission et d'expiration, scan. État valide / à renouveler / expirée. Chaque jour à 7 h, une
activité rappelle au pharmacien responsable (à défaut, à un manager) de renouveler la licence, N jours
avant l'expiration, une seule fois par date.

**Médicaments** (menu *Pharmacies › Medicines*, ou case « Medicine » sur une fiche produit)
- Toujours stockés, suivis **par lot avec date de péremption**, catégorie « Medicines » en FEFO.
- DCI, dosage, forme galénique, voie, classe thérapeutique (ATC de l'OMS), fabricant, pays d'origine,
  conservation (chaîne du froid), visa du Ministère de la Santé et son état (bandeau si absent ou expiré).
- Délivrance : libre, conseil pharmacien, sur ordonnance, stupéfiant/psychotrope. Les antibiotiques
  (classe J01) sont sur ordonnance par défaut ; tout reste modifiable.
- **Boîtes, blisters, comprimés** (solution native d'Odoo 19) : l'unité du produit est la plus petite
  unité délivrée (comprimé…) ; « Box of 30 », « Blister of 10 » sont des unités rattachées à « Units »
  et ajoutées aux *Packagings* du produit, avec leur code-barres. Scanner une boîte à la caisse ajoute
  30 comprimés ; prix de la boîte par une règle de liste de prix à quantité minimale.

- **Conseil au comptoir** (lot 12) : sur l'onglet *Medicine*, la **posologie habituelle** (quantité par prise
  et unité, matin, midi, soir, coucher, repas, durée, note) qui préremplit la ligne de caisse (D63) ; les
  **contre-indications** (âge minimum, grossesse, allaitement) rappelées avant la vente ; une **clé
  générique** (nom générique, dosage, forme) qui désigne les équivalents (D65). *Pharmacies › Drug
  interactions* : liste tenue par les pharmaciens (nom générique ou classe de chaque côté, gravité, conseil
  en anglais et en khmer) ; **aucune donnée clinique n'est fournie** (D66).

**Caisses** : la pharmacie d'une caisse est celle de sa branche ; une caisse doit vendre depuis
l'entrepôt de sa pharmacie.

**Écrans d'Odoo en khmer** (lot 22) : Odoo ne traduit en khmer que quelques pour cent de ses textes. Les
quelque 4 600 textes que voit le personnel (caisse, listes, formulaires, recherche, messagerie, stock, achats,
employés, présences, connexion) sont traduits dans `i18n_clients/km.po` (et `km_contexte.po` quand un même texte
anglais a un autre sens sur certains écrans : *State*, province ou état), chargés par le mécanisme de
`chantrea_kh`. Quelques traductions d'Odoo fausses y sont corrigées (*Duplicate*, *Archive*, *Tags*…). Après
une mise à jour d'Odoo, `scripts/lib/textes_odoo_pharmacie.py` (sur la démo) refait la liste en gardant nos
traductions et donne les nouveaux textes à traduire. Traduction par Claude, à faire relire
(`docs/RELECTURE_KM.md`, partie 4).

## Droits d'accès

| Profil (Paramètres › Utilisateurs › Pharmacy) | Peut |
|---|---|
| Assistant / Cashier | vendre à la caisse ; voir les pharmacies auxquelles il est affecté |
| Pharmacist | + stock, lots, licences (lecture) de ses pharmacies |
| Pharmacies Manager | + pharmacies, licences, médicaments, listes, caisses, dans toutes ses pharmacies |

« Affecté à une pharmacie » = la branche de la pharmacie fait partie des **sociétés autorisées** de
l'utilisateur. Caisses, sessions, commandes, entrepôts et stock suivent les règles multi-sociétés
d'Odoo ; les pharmacies et leurs licences restent visibles de toute personne affectée, même si la
branche n'est pas cochée dans le sélecteur de sociétés. Les médicaments sont communs à toutes les
pharmacies du client.

## Configuration

1. Installer le profil pharmacie (`PROFIL=pharmacie` dans `.env`, `scripts/init_local.sh` ou
   `scripts/init_serveur.sh`). Lots, emplacements, entrepôts et conditionnements sont activés d'office.
2. *Pharmacies › Configuration › Settings* (administrateur) : contrôle du visa (aucun / avertissement /
   blocage, défaut avertissement), délai du rappel des licences (60 jours). Réglages de la société mère,
   recopiés sur toutes les pharmacies.
3. Créer les pharmacies, puis leurs caisses (bouton *New till*), les employés (case « Pharmacist » et
   code PIN pour les pharmaciens), les licences, les médicaments.
4. **Catalogue** : *Medicines › Import* (bouton d'import d'Odoo) propose le modèle
   `static/import/medicaments.csv` (nom générique, dosage, forme, voie, classe ATC par son code,
   délivrance, prix, coût, visa, fournisseur avec son prix d'achat et son délai — cocher « créer s'il
   n'existe pas » sur la colonne du fournisseur —). Lot et date de péremption restent imposés aux
   médicaments importés.
5. **Stock d'ouverture** (managers) : bouton *Import opening stock* de la fiche pharmacie, fichier CSV
   d'une ligne par lot (modèle `static/import/stock_ouverture.csv` : produit par référence interne,
   code-barres ou nom ; lot ; péremption 2027-06-30, 30/06/2027 ou 06/2027 — fin du mois — ; quantité
   dans l'unité du produit ; coût unitaire facultatif). Lecture et aperçu ligne par ligne (erreurs en
   rouge, lots périmés en orange), puis validation par **ajustement d'inventaire** : les registres et la
   valorisation partent d'un solde juste (D42). Les lots périmés vont directement en quarantaine ; le
   coût moyen des lignes devient le coût du produit dans la branche.
La fiche de la pharmacie affiche **« To do before opening »** tant qu'il manque quelque chose :
   pharmacien responsable, licence en vigueur, pharmacien coché sur sa fiche employé, caisse (et sa
   connexion par employés), stock d'ouverture.
6. Donner aux utilisateurs leur profil et les branches de leurs pharmacies (sociétés autorisées).

Listes modifiables : *Configuration › Licence types, Dosage forms, Routes of administration, Therapeutic
classes*. Traductions : `i18n/fr.po`, `i18n/km.po` (khmer à faire relire, `docs/RELECTURE_KM.md`).

## Tests

`scripts/tests.sh --profil pharmacie` : réglages et profils, création des pharmacies (branche, entrepôt,
FEFO, quarantaine), licences et rappels, médicaments, caisses, cloisonnement entre deux pharmacies.
