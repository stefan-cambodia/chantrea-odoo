# chantrea_pharmacie_distance — commandes à distance des pharmacies (lot 19)

Le patient commande sans se déplacer : par le bot Telegram des pharmacies, ou par téléphone, Facebook,
WhatsApp (commande saisie par le personnel). La commande est préparée à la caisse avec tous les contrôles du
comptoir, payée par KHQR (vérifié auprès de Bakong) ou à la remise, puis retirée, livrée par la pharmacie ou
confiée à un coursier. Dépend de `chantrea_pharmacie_pos` ; aucune dépendance nouvelle (Telegram est appelé
avec `requests`, déjà fourni par Odoo). Menu *Pharmacies › Remote orders*.

## Commandes (D95)

Une commande par demande : pharmacie, patient (téléphone), canal (*Telegram* ou *Entered by the staff*),
demande du patient (texte), photos et documents, mode de remise, zone et adresse, lignes préparées, montant.

| État | Signification |
|---|---|
| New | reçue, signalée à la caisse (compteur) et dans le back-office |
| Being prepared | un employé l'a prise (*Prepare*) ; le patient est prévenu |
| Ready | préparation enregistrée, montant (et QR KHQR) envoyé au patient ; *Paid by KHQR* une fois payée |
| Out for delivery | partie avec le livreur ou le coursier |
| Handed over | ticket encaissé, commande remise |
| Cancelled | annulée (motif envoyé au patient) |

Chaque pharmacie ne voit que ses commandes et ses zones (règles par société). Assistants : lire, saisir,
préparer ; managers : tout, plus zones et conversations ; pharmaciens : vérifier une ordonnance, confirmer un
paiement à la main. Bouton *Message to the patient* : texte envoyé par Telegram (ou noté sur la commande pour
le lui dire soi-même, commande saisie). 5 commandes ouvertes au plus par patient.

## Bot Telegram (D96)

Un bot pour toutes les pharmacies du client, créé avec @BotFather ; son jeton se colle dans *Pharmacies ›
Settings › Remote orders* (administrateurs seulement). Sans jeton : pas de bot, saisie seulement.

Le serveur n'a pas d'adresse publique : la tâche *Remote orders: Telegram messages and KHQR payments* relève
les messages chaque minute (`getUpdates`, pas de webhook). Conversations privées seulement. Étapes
(*Telegram conversations*, une par discussion) :

1. langue (khmer ou anglais) ;
2. téléphone partagé par le bouton Telegram (son propre numéro seulement) → fiche patient retrouvée par le
   numéro (+855, 0…, chiffres seuls comparés), sinon créée ;
3. pharmacie, mode de remise (ceux proposés dans les réglages), zone et adresse (texte ou position) pour
   une livraison ;
4. textes, photos et PDF vont dans la commande ouverte (créée au premier envoi). `/start` recommence les
   choix, `/cancel` annule une commande pas encore préparée.

Limites : 30 messages par heure, 10 Mo par fichier, 20 fichiers par jour et par conversation, photos (JPEG, PNG,
WebP) et PDF seulement ; une conversation peut être bloquée par un manager (seul réglage modifiable à la main).
Ce que le patient envoie n'est qu'une donnée. Le numéro partagé ne rattache jamais la fiche d'un utilisateur ou
d'un employé ; un numéro commun à plusieurs fiches est signalé sur la commande. Messages du bot en khmer et en
anglais (`i18n/km.po`).

Sûreté (audit du lot 20) : conversation, canal, état, ordonnance vérifiée, paiement, lignes et montants ne
s'écrivent que par les étapes, la caisse et le bot ; pharmacie et patient sont figés après la préparation,
remise, zone et frais après « prête ». Le relevé Telegram enregistre son décalage message par message : un message
qui échoue n'est jamais rejoué. Le QR KHQR d'une commande ne vaut que pour son ticket ; un ticket plus petit que la
préparation est signalé. Une copie neutralisée de la base (`odoo neutralize`) perd le jeton du bot.

## Préparation à la caisse (D97, D98)

Bouton *Remote orders* de la caisse (avec le nombre de nouvelles commandes) : liste des commandes de la
pharmacie de la caisse. *Prepare* ouvre un ticket au nom du patient avec la demande et les photos ; les
médicaments s'ajoutent comme au comptoir (lots FEFO, interactions, ordonnance, code du pharmacien).

*Order ready* envoie la préparation au serveur (lignes, lot, prix, remise, posologie, alertes confirmées),
qui revérifie la règle des ordonnances, calcule le montant (frais de livraison compris), l'enregistre sur la
commande et demande le paiement ; le ticket est **vidé** (un ticket en brouillon bloquerait la clôture de la
session). **Lots mis de côté** (lot 34, D150) : dès « prête », les lots préparés sont réservés à la commande
(`chantrea.stock.reserve`) ; la caisse ne les propose plus aux autres ventes (sauf au ticket de la remise), la
couverture, le réapprovisionnement, l'équilibrage et le déstockage les déduisent. Libérés à la remise ou à
l'annulation (relances comprises) ou à la suppression de la commande ; une nouvelle préparation remplace la
réserve. Jamais plus que le stock du lot dans la pharmacie, moins ce qui est déjà mis de côté pour d'autres
commandes ; une ligne sans lot ne met rien de côté (audit du lot 36, S119, S120). Une vente au comptoir reçue hors
ligne qui a pris un lot mis de côté passe, devient « à vérifier » (cause *Remote order*), et la commande reçoit une
activité « Prepare … again ».

Règle des médicaments sur ordonnance commandés à distance (réglages, `regles_distance.js` testé avec Node,
revérifiée par le serveur) :

| Règle | Effet |
|---|---|
| Checked prescription photo, no narcotics (défaut) | médicament sur ordonnance seulement si un pharmacien a coché *Prescription checked* (photo jointe) ; original montré à la remise ; stupéfiants jamais à distance |
| Same rules as at the counter | règles de la caisse (D33) |
| No prescription-only medicines | médicaments libres et de conseil seulement |

## Paiement (D99)

À *Order ready*, le patient reçoit le détail, le montant et, si la pharmacie a un moyen **KHQR en dollars**
(`chantrea_qr_khqr`), le QR à payer depuis n'importe quelle application bancaire cambodgienne. La tâche de
chaque minute demande à Bakong si le QR a été payé (`chantrea_verifier_khqr`, 10 jours au plus) et note le
paiement (*Checked by Bakong*) ; le patient est remercié. Sans jeton Bakong, un pharmacien confirme le
paiement vu dans l'application bancaire (*Payment received*, non coché « vérifié » : revérifié la nuit
quand la vente est encaissée). Sans KHQR : paiement à la remise.

À la remise, le ticket reprend le paiement KHQR avec son empreinte (une empreinte ne sert qu'une fois, audit
du lot 16). Commande payée puis annulée : activité *Refund the KHQR payment* pour le pharmacien responsable.

## Remise (D100)

Modes proposés au choix dans les réglages : retrait à la pharmacie, livraison par la pharmacie (zones de
*Pharmacies › Configuration › Delivery zones*, frais forfaitaires par zone), coursier externe (Grab,
Nham24… réservé à la main : frais et référence saisis). Les frais sont une ligne *Delivery fee* du ticket.

Le ticket est encaissé quand l'argent est à la pharmacie :

- **retrait** : *Hand over* recharge la préparation au prix enregistré (lots revérifiés : un lot vendu ou
  périmé entre-temps est signalé), le patient paie ou le paiement KHQR est repris ;
- **livraison payée par KHQR** : encaissée au départ (*Hand over to the driver*), puis *Delivered* ;
- **livraison non payée** : *Out for delivery*, puis *Cash in (driver back)* au retour du livreur.

Relances (tâche quotidienne *Remote orders: reminders*) : commande prête non retirée → patient relancé après
2 jours, annulation proposée au pharmacien responsable après 7 (réglables). Une commande vendue ne s'annule
plus : remboursement à la caisse.

## Démo et tests

- Démo : `CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --distance` (zones, coursier, quatre
  commandes « DEMO » dont une avec la photo d'une ordonnance ; bot inactif).
- Tests : `tests/test_distance.py` (faux Telegram, faux Bakong : conversation, règle des ordonnances,
  paiement, remise, relances, droits), `tests/test_audit_lot20.py` (une attaque par test, D1 à D10),
  `tests/test_tours.py` (tour de caisse : préparation puis remise avec paiement KHQR repris),
  `tests/test_reserve.py` (lot 34 : lots mis de côté, déduits, libérés ; vente au comptoir qui en prend un),
  `tests/test_audit_lot36.py` (sixième audit : réserve plafonnée au stock, libérée à la suppression),
  `tests/regles_distance.test.mjs` (Node).
