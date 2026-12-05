# Mettre une pharmacie cliente en service

Guide de démarrage d'un client pharmacie (lot 6). Un client = **sa propre base Odoo**, et une
pharmacie = une branche de cette base (D1, D2). Les noms de menus sont ceux de l'interface en
anglais ; ils sont traduits en français et en khmer.

## 1. Le serveur du client

Suivre [`docs/DEPLOIEMENT.md`](../DEPLOIEMENT.md) (serveur, domaine, courriels, sauvegardes) avec,
dans le `.env` du client :

| Variable | Valeur |
|---|---|
| `PROFIL` | `pharmacie` : modules de `scripts/modules_pharmacie.txt`, sans les modules de Chantrea Systems. |
| `SOCIETE_NOM` | Nom de la société mère du client, par exemple `Sokha Pharmacies Co., Ltd.` |
| `ODOO_DB_NAME` | Nom de la base, par exemple `pharmacie`. |

Puis `scripts/init_serveur.sh` ; l'exploitation de plusieurs clients (taille du serveur, mises à jour,
surveillance) est dans [`EXPLOITATION.md`](EXPLOITATION.md). **Un serveur par client** : chaque installation a son propre Caddy
sur les ports 80 et 443 ; plusieurs clients sur un même serveur demanderaient un proxy commun, non
prévu ici.

## 2. Réglages généraux (administrateur)

- *Pharmacies › Configuration › Settings* : contrôle du visa (aucun / avertissement / blocage),
  rappel des licences, ordonnance des médicaments « sur ordonnance » (facultative par défaut, D33),
  stupéfiants toujours sur ordonnance, validation par le pharmacien (code vérifié par le serveur,
  D43), police khmère du ticket, seuils
  des rappels de péremption, quarantaine automatique, seuil d'approbation des écarts de comptage
  (20 $), fréquences du comptage tournant (A 30 jours, B 90, C 180) et produits par feuille (30).
- Clients pros (lot 13) : *Pharmacies › Professional customers* — type, tarif pro (liste de prix cochée
  « Professional pricelist ») et plafond de crédit, par un manager ; dans les réglages, facturation des
  ventes à crédit (mensuelle par défaut, ou à chaque vente), délai de retard avant accord (60 jours),
  relances (15, 30, 60 jours) ; vérifier que le taux USD/KHR du jour est saisi (facture du 1ᵉʳ du mois).
  Fidélité : *Pharmacies › Configuration › Loyalty programs* (jamais sur les médicaments).
- Tiers payant (lot 17) : *Pharmacies › Third-party payers › Third-party payers* — un organisme par contrat
  (partenaire facturé avec son adresse courriel, taux, plafonds, ordonnance exigée, classes exclues, délai de
  paiement), par un manager ; dans les réglages, le compte de charge des refus passés en perte. Les cartes
  des patients se saisissent sur leur fiche (onglet *Third-party payers*), par un pharmacien.
- Déclarations fiscales (lot 18) : numéro de TVA de la société (fiche de la société mère) et de chaque client
  assujetti ; *Invoicing › Configuration › Settings › Taxes* : taux de l'acompte sur l'impôt sur le bénéfice (1 %
  proposé, **à confirmer par le comptable**) ; *Pharmacies › Configuration › Medicines tax check* : vérifier avec le
  comptable la taxe de vente de chaque groupe de médicaments. Le comptable doit être « administrateur » de la
  facturation.
- CamInv (lot 18, si le client y est inscrit) : identifiants de la GDDE dans *Settings › CamInv*, environnement de
  test d'abord, **Connect to CamInv** ; une facture d'essai à un client assujetti, vérifier son QR code.
- Commandes à distance (lot 19) : dans les réglages *Remote orders*, modes de remise proposés (retrait, livraison
  par la pharmacie, coursier), règle des médicaments sur ordonnance (photo vérifiée par défaut), relance (2 jours)
  et annulation proposée (7 jours) ; *Pharmacies › Configuration › Delivery zones* : zones et frais de chaque
  pharmacie qui livre. Bot Telegram (facultatif) : le créer avec @BotFather au nom du client, coller son jeton
  (administrateur), l'essayer depuis un téléphone. Paiement KHQR avant la remise : moyen KHQR en dollars sur la
  caisse de chaque pharmacie, jeton Bakong pour la vérification automatique.
- Achats (lot 15) : réglages *Purchases* — marge minimale sur les achats (0 % : alerte quand le prix
  d'achat atteint le prix de vente), écart « fournisseur moins cher » (5 %), relance des avoirs (30 jours).
  Le pharmacien prépare les demandes de prix, seul un manager confirme ; les tarifs des fournisseurs
  saisis dans la société mère valent pour toutes les pharmacies.
- Tableau de bord (lot 14) : *Pharmacies › Dashboard*, pour les managers et le pharmacien responsable
  de chaque pharmacie (à renseigner sur la fiche) ; résumé hebdomadaire par courriel le lundi à 7 h
  (réglage *Dashboard*), à condition que chacun ait une adresse et que les courriels sortants marchent.
- Conseil au comptoir (lot 12) : posologie habituelle et contre-indications sur la fiche des médicaments
  courants ; liste des interactions (*Pharmacies › Drug interactions*) établie par le pharmacien
  responsable (aucune liste fournie) ; sur chaque caisse, le mode des étiquettes de délivrance
  (imprimante de tickets par défaut, ou imprimante d'étiquettes et son format).
- Contrôle de caisse (lot 11) : plafond de remise sans accord (10 %), retours approuvés par un
  pharmacien (oui), alerte sur les retours (5 % des ventes), date de départ et seuil du rappel des
  dépôts en banque (500 $) ; sur chaque caisse (*Point of Sale › Configuration › Settings*), l'écart
  de caisse à expliquer (2 $). Odoo réserve la clôture aux « Employees with manager access » de la caisse
  (les managers des pharmacies y sont ajoutés d'office).
- Taux USD/KHR du jour présent (*Invoicing › Configuration*), récupéré chaque jour sur le site de la
  GDT.

## 3. Pharmacies, licences, personnel

1. *Pharmacies › Pharmacies › New* : nom (anglais et khmer), code de 5 caractères au plus (préfixe des
   caisses et des tickets), adresse et province. La branche, l'entrepôt (FEFO) et l'emplacement de
   quarantaine sont créés d'office.
2. *Licences* : la licence du Ministère de la Santé en vigueur (rappel avant échéance).
3. Employés de la branche (bouton *Staff*) : un **code PIN** pour chacun (connexion à la caisse) ;
   pour chaque pharmacien, cocher **Pharmacist** et saisir son **code de validation** (6 à 12 chiffres,
   différent du PIN : il valide ordonnances et dérogations et n'est jamais envoyé à la caisse, D43) ;
   choisir le **pharmacien responsable** sur la fiche de la pharmacie.
4. Utilisateurs (*Settings › Users*) : rôle *Pharmacy* — *Assistant / Cashier*, *Pharmacist* ou
   *Pharmacies Manager* — et, dans les sociétés autorisées, la ou les branches de leurs pharmacies.

## 4. Catalogue

*Pharmacies › Medicines › Import* (bouton d'import d'Odoo) : modèle « Import template for
medicines » (`addons/chantrea_pharmacie/static/import/medicaments.csv`) — nom, référence interne,
code-barres, nom générique, dosage, forme, voie, classe ATC par son code (J01, N02…), délivrance
(*Over the counter*, *Prescription only*…), prix, coût, n° et échéance du visa, fournisseur (avec son
prix d'achat et son délai ; cocher « créer s'il n'existe pas » sur cette colonne à l'import). Le
fournisseur sert au bouton « Order » de l'écran *Replenishment* (lot 7). Les antibiotiques
(J01) passent d'office sur ordonnance. Ensuite, sur chaque fiche au besoin : conditionnements
(*Packagings* : blister de 10, boîte de 100) pour le bouton *Box / blister* de la caisse.

## 5. Stock d'ouverture

Sur la fiche de chaque pharmacie, **Import opening stock** (managers) : un fichier CSV d'une ligne
par lot (modèle `addons/chantrea_pharmacie/static/import/stock_ouverture.csv`) — produit (référence
interne, code-barres ou nom), lot, péremption (`2027-06-30`, `30/06/2027` ou `06/2027` pour la fin du
mois), quantité **dans l'unité du produit** (comprimé, flacon…), coût unitaire facultatif.

*Read the file* montre chaque ligne : erreurs en rouge (à corriger dans le fichier, puis relire),
lots périmés en orange (ils iront en quarantaine). *Validate the opening stock* fait entrer le stock
par un ajustement d'inventaire : registre des stupéfiants et valeur du stock partent du bon solde
(D42). Ne jamais saisir le stock d'ouverture en modifiant directement les quantités.

## 6. Caisses

1. **New till** sur la fiche de la pharmacie : caisse de la branche, avec son tiroir d'espèces et la
   connexion par employés (PIN).
2. KHQR : identifiant Bakong de la pharmacie sur sa fiche (section *KHQR (Bakong)*), puis
   **Set up KHQR** (moyens « KHQR in dollars » et « KHQR in riels » sur ses caisses). Voir aussi
   `docs/DEPLOIEMENT.md`, « Caisse et paiement KHQR », pour le jeton Bakong.
3. Riels à la caisse : taux officiel du jour ou taux fixe de la pharmacie, arrondi (100 ៛).
4. Imprimante de tickets : à essayer avec un ticket khmer (police embarquée).

## 7. Avant d'ouvrir

- La fiche de chaque pharmacie n'affiche plus **To do before opening** (pharmacien responsable,
  licence, pharmacien coché, caisse et connexion par employés, stock d'ouverture).
- Vente d'essai à la caisse : un médicament en vente libre, un antibiotique avec ordonnance (code de validation du
  pharmacien), paiement en dollars et riels, ticket bilingue ; clôture de la session.
- Le stock a baissé du bon lot (*Stock* sur la fiche) ; l'ordonnance est dans *Prescriptions*.
- La liste de contrôle de `docs/DEPLOIEMENT.md` (§ 11) est cochée : sauvegardes, restauration
  d'essai, alertes.

## 8. Au quotidien

- Ouvrir la caisse avec le fond en dollars et en riels ; la clôturer en comptant les deux (un
  employé « manager access » de la caisse), motif obligatoire au-delà de 2 $ d'écart ;
  imprimer le rapport de clôture. Puis déposer les espèces à la banque (*Stock and registers ›
  Bank deposits*, bordereau).
- Tiers payant : à la caisse, choisir le patient puis **Third-party payer** (la part de l'organisme se met
  seule, le patient paie le reste) ; demander la carte et vérifier sa validité. Le 1ᵉʳ du mois, les
  bordereaux sont préparés (*Third-party payers › Statements*) : les relire, **Send** ; au paiement de
  l'organisme, rapprocher son règlement des lignes de son compte client ; une vente refusée :
  **Refused sales** sur le bordereau (reprise sur le patient ou perte). Les ventes signalées sont dans
  *Third-party sales* (filtre *To check*).
- Chaque mois, avant l'échéance de la GDT : *Invoicing › Reporting › Tax returns (Cambodia)* — **New** (T7001, mois
  précédent), **Compute**, contrôler les cases (loupe : les écritures), l'acompte et les autres taxes, **Purchase and
  sales books** pour la déclaration en ligne, **Print**, puis **Validate** (le mois est verrouillé pour les taxes) ;
  idem WT003 s'il y a des retenues. Factures CamInv refusées : filtre *CamInv: to send or refused*.
- Chaque semaine : lire le résumé du lundi (ou *Pharmacies › Dashboard*), puis *Reporting › Cash
  differences*, *KHQR payments*, *Discounts and refunds*.
- Réception d'une commande fournisseur : **Scan boxes** (codes GS1 des boîtes) ou saisie du lot et de la
  **date imprimée sur la boîte** ; un lot périmé est refusé, un lot qui périme dans moins de 180 jours
  (réglable) demande **Accept short-dated lots** par un pharmacien.
- Rappels de péremption chaque matin (90 et 30 jours, puis périmé) : mettre en quarantaine.
- Achats (*Pharmacies › Purchases*) : une fois par mois, un **achat groupé** par grossiste (*Fill from needs*,
  livré à une pharmacie qui répartit ou une commande par pharmacie) ; à la réception, la pharmacie qui
  reçoit valide les transferts préparés vers les autres. Avant de confirmer, regarder la colonne *Cheaper
  supplier* et les lignes rouges (marge) ; *Supplier prices* et *Low margin medicines* pour négocier.
- Après chaque retour au fournisseur : *Purchases › Supplier credits* — créer l'avoir, le comptabiliser
  à l'arrivée de celui du fournisseur ; relance au bout de 30 jours.
- Lots en quarantaine : **Return to supplier** (listes *Expiring soon* et *Expired*) si le fournisseur
  les reprend, sinon *Stock and registers › Destruction reports* — procès-verbal validé devant un
  témoin (et un représentant des autorités pour les stupéfiants), PDF à faire signer.
- Comptages (*Stock counts*) : le 1ᵉʳ du mois, démarrer la feuille des stupéfiants préparée
  d'office ; chaque semaine, une feuille *Products due for counting* (comptage tournant, 30 produits)
  confiée à un assistant. Le pharmacien recompte les écarts, donne les motifs et valide ; au-delà du
  seuil, un manager approuve. Suivi de la démarque : *Reporting › Stock variances*.
- Registre des stupéfiants : PDF mensuel signé (*Stock and registers › Print the narcotics register*).
- Rappel de lot (avis du fabricant, du Ministère ou du fournisseur) : *Stock and registers › Lot recalls*,
  lancé par un manager le jour même ; chaque pharmacien retire les boîtes, appelle ses patients (onglet
  *Sales*, « Told »), puis retour au fournisseur ou destruction ; journal PDF au dossier.
- Effet indésirable signalé par un patient : *Prescriptions › Adverse reactions*, PDF envoyé au Ministère
  de la Santé, date et référence notées.
- Analyses : *Reporting* (cocher les pharmacies dans le sélecteur de sociétés, en haut à droite).
