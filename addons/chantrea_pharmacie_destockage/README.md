# chantrea_pharmacie_destockage — déstockage des lots bientôt périmés (lot 32)

Remise proposée sur un lot qui périmera avant d'être vendu et qu'aucun transfert ne sauve, validée par un
manager des pharmacies, appliquée d'office par la caisse à ce lot, signalée par une pastille sur chaque boîte ;
arrêt et quarantaine 30 jours avant la péremption. Dépend de `chantrea_pharmacie_prix` (arrondi des prix, qui
apporte la caisse, les registres, l'équilibrage et le tableau de bord) ; aucune dépendance nouvelle.

## Ce qui est déstocké (D139)

Médicaments **libres** et **conseil**, et produits qui ne sont pas des médicaments (parapharmacie, s'ils sont
suivis par lot avec une date de péremption). **Jamais** un médicament sur ordonnance, un antibiotique ni un
stupéfiant : une remise pousserait à en consommer. Un manager peut aussi exclure une classe thérapeutique (case
*No short-expiry discount* de *Pharmacies › Configuration › Therapeutic classes*) : ses sous-classes le sont aussi.

## Propositions (D140, D141)

Chaque nuit, à la fin de la tâche des péremptions (0 h UTC), **après** le risque de péremption (lot 7) et
l'équilibrage (lot 26) : un lot du **risque de péremption** (quantité qui restera en stock à sa péremption au
rythme des ventes) devient une proposition dans *Pharmacies › Stock and registers › Short-expiry discounts*,
une par lot et par pharmacie, sauf s'il part dans un **transfert d'équilibrage** proposé ou validé, ou dans un
**retour au fournisseur** pas encore fait.

- **Paliers** (*Settings › Short-expiry discounts*, réglages de la société mère) : 20 % à 120 jours de la
  péremption, 35 % à 90 jours, 50 % à 60 jours ; arrêt à 30 jours. Un palier à 0 jour n'est pas utilisé.
- **Prix réduit** : prix de la pharmacie (sa liste de prix) moins la remise du palier, **arrondi au-dessus** au
  pas du prix public (D129, lot 27), **jamais sous le coût** du produit dans la pharmacie : le prix est alors
  gardé au plus bas prix arrondi qui couvre le coût hors taxes (*Limited by the cost*).
- Le manager de la pharmacie (pas celui d'une autre) modifie le prix réduit s'il veut, puis **Validate** ou
  **Refuse** (motif obligatoire) les lignes choisies. Un prix **sous le coût** demande un motif (*Reason for
  selling below cost*), gardé dans l'historique de la fiche avec le prix et l'auteur.
- Une proposition en attente suit le palier atteint ; une remise refusée n'est reproposée qu'au **palier
  suivant** ; une remise en cours reçoit une nouvelle proposition au palier suivant, qui la remplace une fois
  validée (*Replaced by the next step*). Une proposition en attente dont le lot n'est plus à risque est retirée.
- Les champs sont tenus par l'application : seuls le prix réduit et les motifs se modifient, avant la décision.

## Caisse (D142)

Les remises en cours de la pharmacie sont chargées à l'ouverture de la caisse (hors ligne comprise). Quand la
caisse vend le lot (lot FEFO posé d'office, lot changé, ligne répartie sur les lots suivants, client pro choisi),
la **remise s'applique d'office** à la ligne, sans code de pharmacien et hors du plafond de remise de D61 :
remise qui mène du prix de la ligne au prix réduit (arrondie pour ne jamais payer moins). Une remise manuelle
**en plus** suit le plafond et l'accord d'un pharmacien (D61) ; une remise baissée à la main est rétablie.

- **Client pro** : pas de cumul, le prix le plus bas des deux (la remise se calcule sur le prix de son tarif).
- **Fidélité** : une ligne en déstockage ne rapporte pas de points et n'est pas remisée par une récompense
  (`chantrea_pharmacie_fidelite` lit le champ de la ligne, sans dépendre de ce module).
- **Ticket** et écran : « ជិតផុតកំណត់ / Short expiry −X % · ផុតកំណត់ / Exp. jj/mm/aaaa » sous la ligne.
- **Contrôle du serveur** à la synchronisation (la vente n'est jamais refusée, D10) : la ligne est reliée à la
  remise validée de ce lot dans cette pharmacie à la date de la vente ; une remise annoncée sans déstockage
  validé, ou qui fait payer moins que le prix réduit, met la vente **à vérifier** (cause *Short-expiry
  discount*, lot 25). Le lien de la ligne n'est jamais pris de la caisse. Audit du lot 33 : une ligne n'est en
  déstockage que pour un seul lot (S106) ; une vente reçue plus de 15 minutes après sa date et après la fin de la
  remise est signalée (S107) ; prix réduit nul ou négatif refusé (S109) ; quantités de pastilles négatives ramenées
  à zéro (S108).

## Arrêt (D143)

À 30 jours de la péremption (réglable), la remise s'arrête : le reste du lot passe en **quarantaine** (transfert
validé, lot 3) et le pharmacien responsable reçoit une **activité** sur le lot pour le rendre au fournisseur ou
le détruire (lot 8). Une proposition pas encore décidée est retirée. Une remise dont le lot n'a plus de stock
vendable est terminée (*Sold out*).

## Pastilles (D144)

*Short-expiry stickers to print* liste les remises validées (ou passées au palier suivant) dont les pastilles
ne sont pas imprimées. **Print stickers** (pharmaciens) : une pastille par **boîte** du lot en stock (quantité
convertie dans le plus grand conditionnement du produit, lot 4), ou un nombre choisi ; planche A4 de 3 × 8
(70 × 37 mm, celle des étiquettes de rayon du lot 27) ou une par page de 70 × 40 mm pour l'imprimante
d'étiquettes du poste (taille par défaut de D64). Pastille : « ជិតផុតកំណត់ · SHORT EXPIRY −X % », nom anglais et
khmer, date de péremption et lot, ancien prix barré, nouveau prix toutes taxes en dollars et en riels (taux et
arrondi de la pharmacie). Ranger les boîtes à part (bac « prix réduit ») ; réimprimer à chaque palier.

## Suivi (D145)

- Tableau de bord : tuile **Saved by short-expiry sales** (valeur au coût des quantités vendues en déstockage,
  par période, comparée comme les autres), avec les remises accordées en détail ; points d'attention
  « déstockages à valider » (managers) et « lots en déstockage », ou « pastilles à imprimer » ; repris dans le
  résumé quotidien (lot 23).
- *Reporting › Short-expiry sales* : quantités vendues, péremption évitée et remises par pharmacie, classe, lot.

## Limites

- Le coût est celui du produit dans la pharmacie (coût standard ou moyen), pas celui du lot.
- Les quantités mises de côté pour une commande à distance prête (lot 34, D150) ne sont pas proposées au
  déstockage ; elles comptent encore pour juger qu'une remise est épuisée.
- Les quantités se lisent dans le stock de la pharmacie : une boîte rangée dans un sous-emplacement de la
  quarantaine n'est pas comptée.
- Une vente faite hors ligne après l'arrêt d'une remise (caisse restée hors ligne) arrive signalée.
- Démo : `CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --destockage` (trois lots de trop à
  Phnom Penh, deux remises validées, une à valider).
