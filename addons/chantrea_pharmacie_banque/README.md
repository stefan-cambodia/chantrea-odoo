# chantrea_pharmacie_banque — relevés bancaires KHQR (lot 30, D138)

Rapprochement des paiements KHQR des caisses avec le relevé du compte Bakong de chaque pharmacie. Un manager des
pharmacies importe le relevé CSV exporté de la banque ; chaque paiement KHQR (ventes, règlements de dettes,
commandes à distance) y est cherché ; les écarts vont au tableau de bord. Aucune écriture comptable : le
rapprochement bancaire d'Odoo reste natif. Dépend de `chantrea_pharmacie_tableau` ; aucune dépendance nouvelle.

## Formats de banque

*Pharmacies › Configuration › Bank statement formats* (managers) : un format par banque (ABA, ACLEDA, Wing…).
Séparateur, encodage, lignes à sauter avant l'en-tête, noms des colonnes (date, montant reçu, devise, référence,
libellé), formats de date essayés tour à tour (`%d/%m/%Y %H:%M:%S|%d/%m/%Y|…`), séparateur décimal, écart d'heure
admis. Un format type est fourni (`Date, Credit, Currency, Reference, Description`) : **à régler d'après un vrai
relevé de la banque du client** avant la mise en service.

Seul l'argent reçu est lu (montant positif) ; 5 Mo et 20 000 lignes au plus par fichier.

## Relevé

*Pharmacies › Reporting › KHQR bank statements* : pharmacie, format, fichier, puis **Import and match**.

1. Les moyens de paiement KHQR des caisses de la pharmacie sont repris (modifiables, jamais ceux d'une autre).
2. Chaque ligne est cherchée parmi les paiements KHQR de ces moyens (un jour de marge autour de la période) :
   - par la **référence Bakong** du paiement (`transaction_id`, posée par la vérification Bakong, D60), entière ou
     ses 8 premiers caractères, dans la référence ou le libellé de la ligne ;
   - sinon par **montant et devise** (en riels, le montant du QR code) et **heure** (à l'écart admis près) ou, pour un
     relevé sans heure, par **jour** (à un jour près), le plus proche d'abord.
3. Les paiements de la période absents du relevé sont listés (*Payments missing*) ; un paiement déjà retrouvé sur
   un autre relevé n'est pas repris, et un paiement manquant retrouvé plus tard est marqué *Found on a later
   statement*. Un relevé à l'heure ne dit rien des paiements après sa dernière ligne.
4. Le manager écrit une **explication** sur un paiement absent ou une ligne sans paiement (virement d'un client,
   erreur de la banque…) : il ne compte plus.

**Match again** refait le rapprochement (après le réglage d'un format, ou une vérification Bakong arrivée la nuit) ;
**Reset to draft** permet de changer de fichier.

## Tableau de bord

Points d'attention par pharmacie (et résumé par courriel) : paiements KHQR absents du relevé (rouge), encaissements
sans paiement de caisse (orange), tant qu'ils ne sont ni retrouvés ni expliqués.

## Sécurité

- Import, rapprochement, explications : managers des pharmacies seulement ; pharmaciens en lecture.
- Relevés, lignes et absents limités aux sociétés de l'utilisateur.
- Lien ligne ↔ paiement, état, numéro, période : écrits par le rapprochement seulement (pas par un appel direct).
- Audit du lot 33 : boutons refusés sur le relevé d'une pharmacie qu'on n'a pas (S102) ; un format servant aux
  relevés de pharmacies qu'on ne gère pas ne se modifie ni ne se supprime, tolérance d'un jour au plus (S103) ;
  montants non finis refusés (S104) ; chaque fichier importé reste joint à l'historique avec son empreinte SHA-256
  (S105) ; un relevé importé ne se supprime plus (S112) ; chaque explication est notée dans l'historique, avec son
  auteur (S113) ; libellé et référence qui commencent par « = », « + », « - », « @ » gardés en texte (S115).

## Tests

`scripts/tests.sh --profil pharmacie` : retrouvés par référence, par montant et heure, en riels, absents, lignes
sans paiement, point d'attention ; relevés au jour et paiement retrouvé plus tard ; formats (séparateurs, virgule
décimale, lignes sautées, erreurs) ; droits.

## Limites connues

- Pas de lecture directe des API des banques ni de Bakong pour l'historique : fichier CSV exporté à la main.
- Les paiements autres que KHQR (cartes, virements) ne sont pas rapprochés ici.
- Deux paiements du même montant à quelques minutes d'écart sans référence Bakong peuvent être intervertis (le total
  reste juste).
