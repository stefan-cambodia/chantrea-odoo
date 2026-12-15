# chantrea_pharmacie_tiers_payant — tiers payant des pharmacies (lot 17)

Une part des médicaments payée par un assureur, un employeur ou une ONG à la place du patient. Dépend de
`chantrea_pharmacie_clients` ; aucune dépendance nouvelle. Menu *Pharmacies › Third-party payers*.

## Organismes (D83)

*Third-party payers › Third-party payers* (managers des pharmacies) : un organisme par contrat, commun aux
pharmacies du client.

| Règle | Effet |
|---|---|
| Partenaire facturé | son compte client reçoit la part du tiers de chaque vente |
| Prise en charge (%) | part des lignes couvertes payée par l'organisme |
| Plafond par vente | au plus, pour une vente (0 : sans) |
| Plafond annuel par adhérent | au plus, pour une carte sur l'année civile (0 : sans) ; une carte peut avoir le sien |
| Médicaments seulement | un produit qui n'est pas un médicament n'est jamais couvert |
| Ordonnance exigée | seules les lignes délivrées sur ordonnance sont couvertes (pas les dérogations) |
| Classes exclues | médicaments de ces classes thérapeutiques ou de leurs sous-classes non couverts |
| Délai de paiement | échéance du bordereau |

Aucun organisme réel n'est fourni : les contrats viennent du client.

## Cartes (D84)

Onglet *Third-party payers* de la fiche du patient (ou menu *Cards*), saisies par un pharmacien : organisme,
numéro, assuré principal (pour un ayant droit), validité, photo de la carte ; plafond annuel propre fixé par un
manager, jamais au-dessus de celui de l'organisme. La caisse reçoit les cartes valables du patient. Utilisé et
reste de l'année (pharmaciens) calculés d'après les prises en charge (refus exclus), pour le patient chez cet
organisme : une carte refaite ne remet pas le compteur à zéro. Une carte qui a servi s'archive, elle ne se
supprime pas. La carte est commune aux pharmacies : modifiée (patient, organisme, numéro, assuré principal,
dates) par une pharmacie alors qu'une autre s'en est servie, elle porte un bandeau, les managers de ces pharmacies
reçoivent une activité et la vente suivante avec la carte est à vérifier (R11, lot 20).

## À la caisse (D85)

Moyen de paiement **Third-party payer** sur chaque caisse de pharmacie (compte client détaillé par vente,
ajouté à l'installation et à chaque nouvelle caisse). Le patient choisi, ce moyen :

1. propose ses cartes valables (une seule : prise d'office) ;
2. demande au serveur la part de l'organisme : lignes couvertes × taux, plafond de la vente, reste du plafond
   annuel ; elle est mise en paiement, le patient paie le reste par un autre moyen ;
3. hors ligne : règles de l'organisme chargées avec la caisse (`regles_tiers.js`, testé avec Node), et reste du
   plafond annuel de la carte (lot 37, D157) : envoyé avec la carte (`chantrea_adhesions_pos`), rechargé toutes les
   5 minutes, jamais affiché ; la part s'arrête à ce reste, diminué des parts des ventes de la session sur la carte.

À la réception de la vente, le serveur enregistre la **prise en charge** (*Third-party sales*) et recalcule la
part : plus grande que la part couverte, carte d'un autre patient, vente sans carte → vente signalée au
pharmacien responsable (D10, jamais refusée). Une vente en tiers payant n'est pas facturée au patient et ne compte
pas comme une vente à crédit (`_chantrea_est_credit`, `chantrea_pharmacie_clients`).

## Comptabilité (D86)

À la clôture de la session, la part du tiers devient, vente par vente, une **créance sur l'organisme** (son compte
client), pas sur le patient (`pos.session._get_split_receivable_vals`). Chaque prise en charge retrouve sa ligne.
Le paiement de l'organisme se rapproche de ces lignes comme d'une facture.

## Bordereau mensuel et refus (D87)

*Statements* : le 1er du mois, un bordereau par organisme et pharmacie regroupe les ventes du mois écoulé (sessions
clôturées) ; bouton *Prepare the statements now* pour tout ce qui attend. PDF khmer / anglais (patient, carte,
ordonnance, médicaments, part du tiers), **Send** par courriel à l'organisme (adresse de l'organisme, sinon celle
du partenaire), échéance d'après son délai. Le bordereau est payé quand toutes ses créances sont rapprochées ou
refusées. Les prises en charge **à vérifier** (part plus grande que le calcul du serveur, carte d'un autre patient,
vente antidatée, ventes du jour au-delà du plafond par vente, retour d'articles, créance introuvable à la clôture)
restent hors bordereau jusqu'à ce qu'un manager les lève (*Mark as checked*).

**Refused sales** (managers) : l'organisme refuse une vente ; au choix :
- **reprise sur le patient** : écriture qui transfère la créance au compte client du patient (il la doit) ;
- **passée en perte** : écriture sur le compte de charge des réglages (*Settings › Third-party payers*).

Dans les deux cas la créance de l'organisme est soldée (rapprochée) et le motif est noté ; une créance en partie
payée n'est reprise que pour le reste dû.

## Droits

| Groupe | Peut |
|---|---|
| Caissier | utiliser le tiers payant à la caisse (lire organismes et cartes) |
| Pharmacien | saisir les cartes ; lire prises en charge et bordereaux de ses pharmacies |
| Manager des pharmacies | organismes (adresse, compte, règles : manager de toutes les pharmacies) ; plafond propre d'une carte ; lever une prise en charge à vérifier ; préparer, envoyer, annuler les bordereaux ; refus |

## Limites

- Retour d'une vente en tiers payant : le moyen « Third-party payer » ne sert pas au remboursement (la caisse
  refuse une part nulle ou négative) ; la caisse rend au patient ce qu'il a payé, et la part de l'organisme se
  régularise avec lui à la main (avoir sur son compte client). Le retour est signalé et la prise en charge
  retenue jusqu'à sa vérification.
- Vente en tiers payant et à crédit : jamais facturée au patient, même avec la facturation « par vente » ; sa part
  à crédit reste une créance sur lui.
- Le plafond annuel est vérifié par le serveur à la vente quand la caisse est en ligne ; hors ligne, avec le reste
  gardé par la caisse, et toujours à la réception (vente signalée s'il est dépassé, par exemple par une autre caisse
  pendant la coupure). Le reste est lisible dans les données du navigateur par un caissier curieux (S61 affaibli,
  accepté au lot 37) ; les dépenses et la photo de la carte restent aux pharmaciens.
- Pas d'échange électronique avec les assureurs : le bordereau est un PDF envoyé par courriel.

## Tests

`tests/test_tiers_payant.py` (part du tiers : médicaments, ordonnance, classe exclue, plafonds ; carte expirée ;
prise en charge et contrôles ; créance sur l'organisme à la clôture, bordereau, paiement rapproché ; refus repris
sur le patient ou en perte ; droits), `tests/test_audit_lot20.py` (une attaque par test, T1 à T10),
`tests/test_tours.py` (tour de caisse : part de l'assureur mise en paiement),
`tests/regles_tiers.test.mjs` (règle hors ligne), `tests/test_hors_ligne_lot37.py` et tour
`ChantreaTiersPayantHorsLigne` (lot 37 : plafond annuel hors ligne).
