# chantrea_pharmacie_prix — prix de vente et étiquettes de rayon (lot 27)

Prix de vente calculés depuis le coût d'achat, validés par un manager des pharmacies, gardés dans un
historique, puis imprimés sur des étiquettes de rayon bilingues. Dépend de `chantrea_pharmacie_achats`
(coût d'achat) et de `chantrea_pharmacie_tableau` (point d'attention) ; aucune dépendance nouvelle.

## Politique de prix (D128, D129)

Prix de vente calculé = **coût de référence × coefficient**, **arrondi au-dessus** à un pas, un seul prix
public pour toutes les pharmacies (`list_price` du produit ; les listes de prix d'une pharmacie restent
possibles).

- **Coût de référence** : prix à l'unité du dernier achat confirmé, toutes pharmacies (tarif fournisseur
  tenu par le lot 15, `chantrea.prix.fournisseur`) ; sans achat, le coût d'Odoo le plus élevé des
  pharmacies.
- **Coefficient**, le premier non nul : celui du médicament (*Own price coefficient*), de sa classe
  thérapeutique puis des classes parentes, de sa catégorie de produits puis des catégories parentes,
  enfin celui des paramètres (*Default price coefficient*). 0 partout : pas de prix calculé (défaut à
  l'installation, rien n'est proposé avant d'avoir réglé un coefficient).
- **Pas d'arrondi**, le premier non nul : classe et classes parentes, catégorie et catégories parentes,
  paramètres (0,05 $ par défaut). Au comprimé, 0,05 $ est grossier (0,081 → 0,10) : mettre 0,01 $ sur la
  catégorie des médicaments, 0,25 $ sur la parapharmacie, par exemple. L'arrondi de la caisse en riels
  (100 ៛) ne change pas.
- **Prix fixé à la main** (*Price set by hand*) : jamais recalculé ni proposé.

Coefficients et arrondis se règlent sur la classe thérapeutique (*Pharmacies › Configuration ›
Therapeutic classes*), la catégorie (*Price coefficients by category*), le médicament et dans *Settings ›
Sale prices*, **par un manager des pharmacies seulement** (écrits en sudo : un manager sans droit sur les
produits peut régler la politique, rien d'autre).

## Prix changés (D130)

Chaque nuit (19 h 30 UTC, 2 h 30 au Cambodge) et à la confirmation d'un achat d'une pharmacie, le prix
de chaque produit est recalculé. S'il s'écarte du prix actuel de plus du **seuil** (*Price change to
validate above*, 3 %), une proposition apparaît dans *Pharmacies › Sale prices › Price changes* :
coût de référence, coefficient, prix actuel, prix calculé, nouveau prix (modifiable), écart, marge hors
taxes. Une seule proposition ouverte par produit, mise à jour ; elle disparaît si l'écart repasse sous le
seuil. Un prix refusé n'est pas reproposé tant que le calcul donne le même prix.

Le manager sélectionne des lignes, ajuste le nouveau prix s'il veut, puis **Apply the new prices** ou
**Refuse** (motif facultatif). Les pharmaciens voient la liste sans décider, et sans le coût de référence,
le coefficient, le prix calculé, la marge ni la commande d'origine (achats de toutes les pharmacies, R6 ;
audit du lot 31). Un point d'attention du
tableau de bord (managers) compte les prix à valider. Les champs de la proposition sont tenus par
l'application (création, état, calcul) : seul le nouveau prix et le motif se modifient.

Chaque changement de `list_price`, appliqué ou fait à la main, est gardé dans *Price history* (et l'onglet
du même nom de la fiche) : date, ancien et nouveau prix, écart, origine, auteur.

Les règles des listes de prix (liste d'une pharmacie, tarifs pros) changent le prix payé sans toucher au
prix public : *Pricelist rule history* garde chaque règle créée, modifiée ou supprimée (la suppression
d'une liste compte pour ses règles) et chaque liste archivée ou restaurée, avec la règle avant et après et
l'auteur (audit du lot 31, R14). Un produit ou une catégorie ne sont créés avec un coefficient, un arrondi
ou un prix manuel que par un manager.

## Étiquettes de rayon (D131)

Un prix changé marque le produit **Shelf label to print** (*Pharmacies › Sale prices › Shelf labels to
print*, filtre de la liste des médicaments). Imprimer : sélectionner les produits, *Actions › Print shelf
labels* (ou depuis les prix changés), format **Pharmacy shelf labels 3 x 8** de l'assistant d'Odoo,
choisir la pharmacie.

Planche A4 de 3 × 8 étiquettes de 70 × 37 mm (feuilles autocollantes courantes) : nom anglais et khmer
(traduction du nom du produit, s'il y en a une), dosage et forme, code-barres (ou référence), prix
**toutes taxes** en dollars (liste de prix de la pharmacie, sinon prix public) et **en riels** au taux de
la pharmacie (fixe ou officiel du jour, lot 4) arrondi au-dessus au pas de la caisse. Imprimer efface
la marque. Réservé aux pharmaciens, pour une pharmacie qu'ils ont ; 1 000 étiquettes au plus par impression. Les autres formats d'étiquettes d'Odoo restent disponibles.

## Limites

- Le coût de référence vient des commandes **confirmées** (tarif fournisseur), pas des réceptions : une
  réception à un autre prix ne change rien tant que la commande n'est pas corrigée.
- Taxes de vente hors prix (cas de la démo) : le prix TTC de l'étiquette n'est pas forcément rond ;
  l'arrondi porte sur le prix hors taxes.
- Pas d'arrondi « psychologique » (0,99) ni de prix par pharmacie calculé (D128 : un prix public).
