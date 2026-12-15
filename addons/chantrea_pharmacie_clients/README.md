# chantrea_pharmacie_clients — clients pros des pharmacies (lot 13)

Cliniques, ONG, entreprises et autres pharmacies qui achètent régulièrement : tarif négocié, ventes à
crédit au compte client, facturation par vente ou mensuelle, relevé de compte et relances. Dépend de
`chantrea_pharmacie_pos` (accord du pharmacien par son code de validation, D43). Décisions D67 à D69
(`docs/pharmacy/DECISIONS.md`).

## Client pro (fiche client, onglet *Sales & Purchase*, D67)

- **Professional customer** (clinique, ONG, entreprise, pharmacie, autre), **Professional pricelist** et
  **Credit limit** : modifiables par les managers des pharmacies seulement (refus au serveur sinon).
- Liste : *Pharmacies › Professional customers* (tarif, plafond, dette, jours de retard, niveau de relance).
- **Tarif pro** : une liste de prix cochée « Professional pricelist », choisie sur la fiche (champ propre,
  le même dans toutes les branches ; la liste de prix native du client dépend de la société). Les caisses
  des pharmacies chargent les tarifs pro sans les proposer au choix et les appliquent au choix du client.

## Vente à crédit à la caisse (D67, D68)

- Moyen **Customer Account** (natif, « pay later ») ajouté à chaque caisse de pharmacie (Odoo ne le met que
  sur la première d'une société), à l'installation et par « New till ».
- Refusé par la caisse à un client sans plafond (patient, client non pro) ; signalé par le serveur sinon.
- **Dette** = solde du compte client dans toutes les pharmacies + ventes à crédit des sessions pas encore
  clôturées ; **retard** = échéance impayée la plus ancienne. Relues au serveur au moment de la vente
  (hors ligne : celles chargées avec le client).
- Dette + vente au-delà du plafond, ou retard au-delà du réglage (60 jours) : **code de validation d'un
  pharmacien** (jeton vérifié par le serveur ; hors ligne, PIN de la caisse, signalé), motif, noté sur la
  vente (*Credit approved by*).

## Facturation, relevé, relances (D69)

- Réglage *Pharmacies › Configuration › Settings › Professional customers* : **à chaque vente à crédit**
  (facture tout de suite, aux conditions de paiement du client) ou **mensuelle** (par défaut : le 1ᵉʳ du
  mois, une facture par client et par caisse regroupant ses ventes à crédit du mois passé, par la
  facturation native de plusieurs ventes de caisse). Odoo coche « facturer » dès qu'un client est une
  société : pour une vente à crédit, c'est le réglage qui décide (caisse et serveur).
- Bouton **Invoice credit sales** (managers) : facturer tout de suite les ventes à crédit d'un client.
- Une facture impossible (taux USD/KHR du jour manquant, `chantrea_kh_facture`) : activité au pharmacien
  responsable, les autres factures continuent.
- **Statement of account** (bouton de la fiche) : PDF khmer / anglais, factures impayées (reste, retard),
  ventes à crédit pas encore facturées, total dû et part en retard.
- **Relances** chaque jour à 15, 30 et 60 jours de retard (réglages) : courriel avec le relevé si le client
  a une adresse, activité au pharmacien responsable de la pharmacie de la facture ; niveau sur la fiche,
  remis à 0 une fois tout payé.
- Le paiement s'enregistre sur la facture (natif : *Register Payment*), en espèces ou par virement, ou à la
  caisse (ci-dessous).

## Règlement des dettes à la caisse (lot 30, D134 à D137)

- Bouton **Settle debt** de la caisse, client pro choisi, ticket vide, en ligne seulement : la caisse demande au
  serveur (`chantrea_dettes_a_regler`) les factures impayées du client **dans toutes les pharmacies** et ses ventes
  à crédit pas encore facturées (une ligne), plus anciennes d'abord. Toutes cochées ; le montant proposé est le total
  coché, modifiable : réparti des plus anciennes aux plus récentes, la dernière payée en partie. Jamais plus que le
  dû coché (pas d'acompte). Tout caissier, sans accord.
- Le ticket reste **sans article** : l'argent reçu (espèces, KHQR) et un paiement négatif du même montant sur
  « Customer Account » (le principe du module Enterprise `pos_settle_due`). Pas de facture, pas de stock, hors du
  nombre de ventes du tableau de bord et du rapport de clôture (ligne à part *Debt payments*).
- À la **clôture de la session**, la ligne de crédit du compte client de chaque règlement est lettrée sur les
  factures choisies, plus anciennes d'abord (factures d'une autre pharmacie comprises : même société mère). Un
  règlement de ventes pas encore facturées reste ouvert et est lettré sur leur facture mensuelle quand elle est
  faite. D'ici là, la dette, le relevé et la caisse comptent déjà les règlements des sessions ouvertes.
- Reçu bilingue (factures payées, reste dû, total encore dû), onglet *Debt payment* et filtre *Debt payments* sur
  les ventes, section *Payments received (last 60 days)* sur le relevé de compte.
- Contrôles du serveur à la synchronisation (vente à vérifier, cause « crédit ») : règlement pour un client non pro,
  factures qui ne sont pas des impayés du client, montant au-delà du dû, règlement avec article, compte client
  négatif dans une vente ordinaire. Les champs du règlement ne changent plus après la caisse.


## Sécurité (lot 16)

- L'accord de crédit a son propre jeton, qui signe le montant approuvé (`chantrea_credit_plafond`) : la caisse
  le redemande au-delà, le serveur signale un crédit plus grand.
- Un tarif pro utilisé pour un client qui ne l'a pas est signalé.
- La dette et le retard d'un client pro ne sont plus chargés dans la caisse : elle demande au serveur si le crédit
  de la vente passe (`chantrea_situation_credit`), qui ne donne les montants qu'à un pharmacien ; hors ligne,
  l'accord d'un pharmacien est demandé (R8). Assoupli au lot 37 (D158, choix de l'utilisateur) : la caisse garde,
  sans l'afficher, le crédit encore disponible et « facture en retard » de chaque client pro (`chantrea_credit_pos`,
  rechargé toutes les 5 minutes) ; hors ligne, une vente dans ce disponible, diminué des ventes à crédit de la
  session, passe sans accord (`regles_credit.js`, testé avec Node) ; au-delà, en retard, ou sur une autre erreur que
  la coupure, accord du pharmacien. Le serveur revérifie à la réception. Assoupli au lot 30 : pour régler une dette, tout caissier voit les
  factures impayées du client choisi (numéro, pharmacie, échéance, reste) ; plafond et retard restent aux
  pharmaciens.
- Le relevé de compte est réservé aux pharmaciens ; le niveau de relance n'est écrit que par la tâche planifiée.

## Tests

`scripts/tests.sh --profil pharmacie` : droits, compte client sur chaque caisse, dette, plafond, retard,
tarif (Python) ; facture mensuelle, à chaque
vente, relevé, relances ; tour dans Chrome (crédit refusé à un patient, tarif de la clinique, accord du
pharmacien au-delà du plafond) ; règlements de dettes (lettrage à la clôture, facture d'une autre pharmacie,
ventes pas encore facturées, droits, attaques signalées) et leur tour dans Chrome ; répartition du montant
(`tests/reglement.test.mjs`, Node) ; crédit hors ligne (lot 37) : `tests/test_hors_ligne_lot37.py`,
`tests/credit.test.mjs` (Node) et tour `ChantreaClientsCreditHorsLigne`.

## Limites connues

- Pas de règlement de dette hors ligne (les dettes sont lues au serveur) ni d'acompte au-delà du dû.
- Un règlement annulé après la clôture (remboursement) se défait à la main dans la comptabilité.
- Hors ligne, le crédit disponible est celui du dernier rechargement (5 minutes au plus), moins les ventes à
  crédit de cette caisse : les ventes à crédit des autres caisses pendant la coupure restent inconnues (signalées
  à la réception). Le disponible est lisible dans les données du navigateur par un caissier curieux (R8 affaibli,
  accepté).
- Dans une base existante, `scripts/mettre_a_jour.sh` (sans argument) installe ces modules s'ils sont dans la liste du profil.
