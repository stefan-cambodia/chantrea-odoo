# chantrea_pharmacie_pos — caisse de pharmacie

Caisse des pharmacies (`chantrea_pharmacie`), construite sur la caisse en dollars et en riels de
`chantrea_caisse` et la connexion des employés de `pos_hr`. Tout fonctionne **hors ligne** : lots et
pharmaciens sont chargés à l'ouverture, les délivrances sont enregistrées avec la vente à la
synchronisation. Règles réglementaires : hypothèses réglables (`docs/pharmacy/DECISIONS.md`).

## À la caisse

- **Lots (FEFO)** : à l'ajout d'un médicament, le lot qui périme le premier est choisi d'office, sans
  question ; les lots périmés ou épuisés (y compris par les commandes en cours) sont écartés. Un lot
  changé à la main, saisi ou lu dans un code-barres GS1 DataMatrix est refusé s'il est périmé, **rappelé**
  (message « mettre la boîte de côté, prévenir le pharmacien », D54) ou absent du stock de la pharmacie ;
  une boîte dont la date de péremption (AI 17) est passée est refusée au scan.
- **Fin de lot** : au paiement, une ligne dont le lot n'a plus assez de stock est complétée par de
  nouvelles lignes sur les lots suivants (le premier à périmer d'abord), même prix, posologie et
  ordonnance ; le caissier en est prévenu. Au-delà de tout le stock connu, le surplus reste sur le lot
  de la ligne (vente jamais bloquée, D10 ; écart corrigé par un inventaire).
- **Visa du Ministère** absent ou expiré : rien, avertissement ou refus, selon le réglage.
- **Conseil pharmacien** : rappel à l'ajout du médicament.
- **Sur ordonnance** — réglage « Prescription-only medicines » (au Cambodge l'ordonnance n'est souvent
  pas présentée) : **facultative** par défaut (la caisse propose de l'enregistrer, bouton « Vendre sans
  ordonnance »), **obligatoire** (ordonnance, ou dérogation avec motif obligatoire), ou **non demandée**.
  Fenêtre : patient (nom, âge, téléphone facultatif), prescripteur, établissement, n° et date de
  l'ordonnance, photo facultative. Validation par un **pharmacien** (employé coché « Pharmacist ») avec son
  **code de validation** (D43) : 6 à 12 chiffres, haché sur le serveur, **jamais envoyé à la caisse**. Caisse
  en ligne : le serveur vérifie le code et renvoie un jeton signé lié à la délivrance, qui arrive « vérifiée » ;
  5 codes faux bloquent le pharmacien 15 minutes. Hors ligne (ou pharmacien sans code) : PIN de la caisse
  vérifié sur place, et la délivrance est signalée au pharmacien responsable à la synchronisation. Réglage
  « Pharmacist approval » : vérifiée en ligne (défaut), toujours (aucune validation hors ligne), ou PIN de la
  caisse seulement (ancien fonctionnement : l'empreinte du PIN chargée par `pos_hr` le laisse retrouver en
  moins d'une seconde). « Même ordonnance » pour les médicaments suivants de la vente.
- **Stupéfiants / psychotropes** : ordonnance obligatoire, aucune dérogation possible (réglage
  « Narcotics: prescription always required », coché par défaut).
- **Paiement** impossible tant qu'un médicament dont l'ordonnance est obligatoire n'a pas sa délivrance.
- **À la pièce ou par boîte** : le stock est au comprimé ; bouton « Box / blister » pour vendre un
  conditionnement entier, ou scan du code-barres de la boîte.
- **Riels** : taux officiel ou fixe et arrondi réglés sur la fiche pharmacie (« Riels at the till »),
  repris par toutes ses caisses, modifiables une à une. Espèces $ + ៛, KHQR : `chantrea_caisse`.
- **Ticket** khmer + langue du client : nom khmer et anglais de la pharmacie, n° de licence, n° de TVA de
  la branche s'il est renseigné, totaux en USD et en KHR, ordonnances et dérogations (n°, date,
  prescripteur, pharmacien). Posologie : note client de la ligne (native). Police khmère embarquée
  (Noto Sans Khmer ou Noto Serif Khmer, licence OFL dans `static/src/fonts/OFL.txt`), chargée dès
  l'ouverture de la caisse pour imprimer aussi hors ligne.

- **Allergies** : si le client de la vente a une allergie connue (classe thérapeutique, y compris ses
  sous-classes, ou nom générique), la caisse le signale à l'ajout du médicament et avant le paiement ; le
  pharmacien décide.
- **KHQR par pharmacie** : identifiant Bakong sur la fiche pharmacie, bouton « Set up KHQR » (compte de la
  branche, journal, « KHQR en dollars » et « KHQR en riels » sur toutes ses caisses).

## Conseil au comptoir (lot 12)

- **Posologie** (D63) : la posologie habituelle du médicament préremplit la ligne ; bouton **Posology**
  pour la changer (quantité, unité, moments, repas, durée, note), aperçu en direct. Phrases **fixes** en
  khmer (chiffres khmers) et en anglais, écrites dans `static/src/js/regles.js` (à faire relire en khmer) ;
  affichées sous la ligne et sur le ticket, enregistrées sur la ligne de vente.
- **Étiquettes de délivrance** (D64) : une par médicament, après le ticket — pharmacie, patient,
  médicament et générique, posologie en khmer et en anglais avec pictogrammes (matin, midi, soir, coucher,
  repas), lot, péremption, pharmacien. Réglage par caisse (*Point of Sale › Settings › Dispensing labels*) :
  pas d'étiquettes, imprimante de tickets (une coupe par étiquette, par défaut) ou imprimante d'étiquettes
  du poste (impression du navigateur au format réglé, 70 × 40 mm par défaut ; Chrome en « kiosk printing »
  évite la fenêtre d'impression). Bouton **Print labels** sur l'écran du ticket.
- **Équivalents** (D65) : un médicament sans lot vendable fait proposer ses équivalents en stock (même nom
  générique, dosage et forme) ; bouton **Equivalents** sur la ligne pour remplacer le médicament (quantité,
  posologie et ordonnance gardées). Le pharmacien choisit, rien n'est remplacé d'office.
- **Contre-indications et interactions** (D66) : à l'ajout d'un médicament, la caisse montre ses
  contre-indications et ses interactions avec la vente en cours et les médicaments du patient des 30
  derniers jours ; le pharmacien confirme (« Checked, sell ») ou renonce ; les alertes confirmées sont
  notées sur la ligne de vente.
- **Patient choisi ou changé après les médicaments** (lot 34, D149) : toutes les lignes sont revérifiées
  (interactions avec ses médicaments récents, âge, grossesse, allaitement) dans une seule fenêtre ; la caisse
  revérifie aussi avant le paiement ce qui n'a pas été confirmé. Chaque contrôle confirmé est noté sur la ligne
  (`chantrea_controles`, figé après paiement).
- **Âge, grossesse, allaitement** (lot 34, D151) : « déconseillé » se confirme ; « contre-indiqué » demande le
  code d'un pharmacien (accord `contre_indication`, médicaments approuvés et motif sur la vente, jeton vérifié par
  le serveur). Ce qui manque est demandé à la caisse (date de naissance, enceinte et terme, allaite) et noté sur la
  fiche si le patient a consenti (sinon gardé pour la vente seulement, ou hors ligne). Sans patient : simple rappel.
- **Au serveur** : une vente reçue où un contrôle n'a pas été confirmé (interaction avec la vente ou les médicaments
  du patient des 30 derniers jours, ou âge, grossesse, allaitement d'après sa fiche à la date de la vente) ou un
  contre-indiqué sans accord vérifié passe et devient « à vérifier » (cause *Counter advice*).

## Patients (fiche client, onglet « Health », pharmaciens)

Consentement (obligatoire avant toute donnée de santé), allergies (classes ATC, noms génériques), notes de
santé (réservées aux pharmaciens), bouton « Dispensings » : ordonnances et dérogations du patient. Les
allergies sont lues par la caisse pour l'alerte. Groupe *Age, pregnancy, breastfeeding (checked at the till)*
(lot 34, D151) : date de naissance, terme prévu de la grossesse (effacé après), allaitement à revoir le (6 mois après
la réponse par défaut, *Point of Sale › Settings*) ; effacés chaque jour une fois passés. La caisse n'en reçoit que
l'âge et deux oui/non, et seulement avec le consentement ; rien d'autre n'y est chargé. Ces trois valeurs ne sont
lisibles que par les utilisateurs de la caisse.

Une réponse de la caisse ne remplace ni une date de naissance connue, ni un terme encore à venir, et ne raccourcit
pas un allaitement : ces dates se corrigent sur la fiche. Le consentement ne se retire qu'une fois ces données
effacées, comme les allergies (audit du lot 36, S116, S121, S123). Un médicament contre-indiqué demande l'accord
d'un pharmacien de la pharmacie, même quand le serveur ne vérifie pas les codes (S122).

## Stock mis de côté (lot 34, D150)

`chantrea.stock.reserve` : quantités de lots mises de côté par un document (commande à distance prête,
`chantrea_pharmacie_distance`), écrites par le serveur seulement, lues par le personnel. Déduites des lots proposés
par la caisse (en ligne et instantané hors ligne), et du stock disponible de la couverture, du risque de péremption,
de l'équilibrage (`chantrea_pharmacie_registres`) et du déstockage.

## Caisse hors ligne plus juste (lot 37, D156, D159)

- **Stock** : la caisse déduit du stock lu (serveur en ligne, instantané hors ligne) ses ventes payées que ce
  stock ne compte pas encore — pas encore reçues par le serveur, ou reçues depuis l'instantané (crochet
  `postSyncAllOrders`) ; stock sorti à la clôture : toutes celles de la session. Tant qu'elle est en ligne, elle
  recharge l'instantané toutes les 5 minutes (`pos.config.chantrea_instantane_hors_ligne`, que les autres modules
  étendent) : ventes des autres caisses, réceptions, transferts, lots mis de côté, rappels ; un lot épuisé est relu
  à 0. Hors ligne, un lot épuisé n'est plus proposé et la fin de lot passe au suivant ; un lot saisi malgré tout se
  vend, et le serveur signale la vente si le stock manquait (cause « Lot », « sold beyond the pharmacy's stock »).
- **Même ordonnance** : reprendre une ordonnance déjà saisie dans la vente redemande l'accord d'un pharmacien
  (code vérifié par le serveur, PIN hors ligne) pour un stupéfiant — ajouté, ou déjà sur l'ordonnance — et au-delà
  de 3 médicaments sur l'ordonnance (réglage *Same prescription*, 0 : pas de limite). La reprise approuvée est une
  nouvelle saisie de la même ordonnance (même n°, prescripteur, date), avec son pharmacien et son jeton. Le serveur
  signale (cause « Prescription ») une saisie partagée par un stupéfiant, ou plus d'une saisie partagée, ou plus de
  médicaments que le seuil sur une seule.

## Contrôle de caisse (lot 11)

- **Clôture** en dollars et en riels (`chantrea_caisse`, D58) : au-delà du seuil, le pharmacien
  responsable reçoit une activité. L'écart est attribué au **responsable de la session**, l'employé
  connecté au comptage de clôture ; la session liste les employés qui ont encaissé (D59). Odoo réserve
  la clôture aux « Employees with manager access » de la caisse (les managers y sont ajoutés d'office).
- **Remises et retours** (D61) : au-delà du plafond de remise (10 % par défaut) et pour tout retour
  (réglage), la caisse demande avant le paiement le motif et l'accord d'un pharmacien — son code de
  validation vérifié par le serveur, jeton lié à la vente ; hors ligne, son PIN, signalé. Une ligne
  saisie puis effacée avant le paiement est journalisée avec la vente. Chaque lundi, un employé dont
  les retours dépassent 5 % de ses ventes (réglage) est signalé aux managers.
- **Tickets abandonnés** (lot 25, D123) : un ticket supprimé avec des articles (ou des lignes déjà effacées)
  devient une vente **annulée** marquée « Abandoned ticket » (heure, employé, articles, montant), envoyée par la
  file de la caisse : tout de suite en ligne, au retour du réseau hors ligne (`static/src/js/tickets_abandonnes.js`).
  Pas de stock ni de contrôle ; elle apparaît dans *Discounts and refunds* (filtre « Abandoned tickets »).
  Ni le ticket, ni ses lignes, ni la liste des lignes effacées d'une vente ne se modifient ou ne se suppriment
  hors du serveur (audit du lot 31).
- **KHQR** (D60) : un paiement confirmé à la main que Bakong ne connaît pas la nuit suivante arrive
  au pharmacien responsable.

## Au serveur (réception d'une vente)

La vente n'est **jamais refusée** (elle est payée). Les écarts aux règles **en vigueur** (selon les
réglages ci-dessous) sont notés sur la commande (bandeau rouge et onglet « Pharmacy check » avec les
délivrances ; colonne et filtres « To check », « Late », « Checked » de la liste), dans son historique, et
**une ligne par écart, avec sa cause** (`chantrea.vente.ecart`, lot 25, D119 : ordonnance, lot, remise ou
retour, tarif pro, crédit, pharmacien pointé, tiers payant, commande à distance, fidélité, autre) : menu
*Pharmacies › Prescriptions › Sales to check* de `chantrea_pharmacie_registres`, groupé par cause. Plus
d'activité par vente (D121) : le nombre de ventes à vérifier est sur le tableau de bord et dans le résumé
quotidien. Écarts relevés : médicament sur ordonnance sans délivrance, stupéfiant sur
dérogation, validation par un non-pharmacien, ordonnance incomplète, dérogation sans motif, lot périmé,
rappelé ou inconnu, visa invalide en mode « blocage », remise au-delà du plafond ou retour sans accord d'un
pharmacien, accord non vérifié par le serveur.

**Vérification** (lot 25, D120-D122) : bouton « Mark as checked » de la vente, ou plusieurs ventes de la liste
(action « Mark sales as checked ») ; conclusion (justifiée, corrigée, signalée) et commentaire, notés dans
l'historique. La vérifient le **pharmacien responsable** de la pharmacie ou un **manager**, jamais un utilisateur
impliqué (vendeur, approbateur d'une remise, d'un crédit, d'une délivrance, employé de la période sans
pharmacien) : `_chantrea_peut_verifier`. Les impliqués sont gardés par le serveur au contrôle ; vendeur,
utilisateur, approbateurs et date d'une vente payée ne se réécrivent plus (audit du lot 31) ; ni ses paiements,
lignes et lots, ni sa session et ses montants, ni son client une fois choisi (audit du lot 33, S100, S101, S114 :
`models/vente_figee.py`, « faites un remboursement »). Une vente se
vérifie une fois. Non vérifiée 3 jours après sa **réception** (réglage « Sales to check: late after »),
la vente est **en retard** : signalée aux managers dans le résumé quotidien. Les champs de vérification ne
viennent jamais de la caisse. Migration `19.0.1.0.1` : écarts repris des ventes déjà signalées (cause retrouvée
en refaisant le contrôle), activités « Check the sale » closes.

## Configuration

- *Pharmacies › Configuration › Settings* (administrateur) : ordonnances (obligatoire / facultative / non
  demandée), stupéfiants, validation par le pharmacien (D43), police khmère du ticket, contrôle du visa.
- Fiche pharmacie : « Riels at the till ». Les caisses créées par « New till » se connectent avec les
  employés ; donner un **PIN** aux pharmaciens et aux caissiers (fiche employé, onglet Paramètres RH), et un
  **code de validation** à chaque pharmacien (fiche employé, sous « Pharmacist » ; managers et RH).

## Sécurité (lot 16)

Second audit (`docs/pharmacy/AUDIT_SECURITE.md`) :
- jeton d'accord du pharmacien : une portée par objet (délivrance, remise ou retour, crédit) ; pour une remise
  ou un retour, il signe le plafond approuvé (`chantrea_accord_plafond` : « plus grande remise|montant rendu
  hors taxes ») ; la caisse redemande l'accord au-delà (`regles.js`, `accordCouvre`), le serveur signale une
  vente qui en sort ; changer l'approbateur sans jeton fait tomber la vérification ;
- anomalie et « à vérifier » : écrits par le contrôle du serveur, jamais crus de la caisse ;
- une ligne vendue sous le prix du tarif (prix baissé au lieu d'une remise) est signalée (R10) ;
- historique des médicaments du patient : utilisateurs de la caisse, ventes de leurs pharmacies seulement ;
- lots rappelés envoyés aux caisses : communs ou de la pharmacie de la caisse ;
- clôture avec un écart au-delà du seuil (R9) : l'employé qui clôture se nomme et tape son code de validation
  (tout employé peut en avoir un, sur sa fiche), vérifié par le serveur (`pos.session.chantrea_confirmer_cloture`,
  5 essais puis 15 minutes de blocage) ; il devient le responsable « confirmé par code » de l'écart. Sans code, la
  clôture reste possible et l'écart est signalé « non confirmé ».

## Tests

`scripts/tests.sh --profil pharmacie` : chargement des données, ventes reçues (délivrances, écarts,
brouillon renvoyé), règles JavaScript (Node), et quatre **tours** dans Chrome (image de test) : vente
libre, vente sur ordonnance validée par PIN, vente sans ordonnance et par boîte, paiement mixte
dollars + riels. `test_verification.py` (lot 25) : causes, droits de vérification, retards, tickets abandonnés ;
tour `ChantreaPharmacieTicketAbandonne` (ticket supprimé hors ligne, reçu au retour du réseau).
`test_conseil_patient.py` (lot 34) : fiche, réponses de la caisse, dates effacées, contrôles du serveur ; tour
`ChantreaPharmaciePatientApres` (patient choisi après les médicaments : questions, accord du pharmacien).
`test_audit_lot36.py` (sixième audit, D153) : une attaque par test, S116, S121 à S123.
`test_hors_ligne_lot37.py` (lot 37) : instantané rechargé, lot vendu au-delà du stock, reprises d'ordonnance ; tours
`ChantreaPharmacieStockHorsLigne` (seconde vente hors ligne sur le lot suivant) et `ChantreaPharmacieVenteOrdonnance`
(stupéfiant repris sur l'ordonnance avec le code du pharmacien).

## Limites connues

- Hors ligne, les ventes des autres caisses faites pendant la coupure restent inconnues (le serveur signale le lot
  vendu au-delà du stock). Après un rechargement de la page hors ligne, les ventes reçues par le serveur depuis le
  dernier instantané (5 minutes au plus) ne sont plus déduites.
- Les noms des caisses ne sont pas traduisibles dans Odoo (« PNH – Till 2 » reste dans la langue de la
  personne qui l'a créée) ; ceux des moyens de paiement créés par la pharmacie le sont (espèces, KHQR).
- Conseil au comptoir : le poids du patient n'est pas demandé (doses pédiatriques au jugement du pharmacien).
