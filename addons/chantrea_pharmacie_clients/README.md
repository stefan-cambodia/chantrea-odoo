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
- Le paiement s'enregistre sur la facture (natif : *Register Payment*), en espèces ou par virement.

## Sécurité (lot 16)

- L'accord de crédit a son propre jeton, qui signe le montant approuvé (`chantrea_credit_plafond`) : la caisse
  le redemande au-delà, le serveur signale un crédit plus grand.
- Un tarif pro utilisé pour un client qui ne l'a pas est signalé.
- La dette et le retard d'un client pro ne sont plus chargés dans la caisse : elle demande au serveur si le crédit
  de la vente passe (`chantrea_situation_credit`), qui ne donne les montants qu'à un pharmacien ; hors ligne,
  l'accord d'un pharmacien est demandé (R8).
- Le relevé de compte est réservé aux pharmaciens ; le niveau de relance n'est écrit que par la tâche planifiée.

## Tests

`scripts/tests.sh --profil pharmacie` : droits, compte client sur chaque caisse, dette, plafond, retard,
tarif (Python) ; facture mensuelle, à chaque
vente, relevé, relances ; tour dans Chrome (crédit refusé à un patient, tarif de la clinique, accord du
pharmacien au-delà du plafond).

## Limites connues

- Pas de règlement des dettes à la caisse (fonction Enterprise d'Odoo) : le paiement se saisit sur la
  facture, dans le back-office.
- Hors ligne, la dette est celle du chargement de la caisse.
- Dans une base existante, `scripts/mettre_a_jour.sh` (sans argument) installe ces modules s'ils sont dans la liste du profil.
