# chantrea_pharmacie_fidelite — fidélité des pharmacies (lot 13)

Programmes de fidélité **natifs** d'Odoo (`loyalty`, `pos_loyalty`, dépendance acceptée et isolée dans ce
module) aux caisses des pharmacies, **hors médicaments** (D70) : *Pharmacies › Configuration › Loyalty
programs* (managers).

## Règles, quel que soit le programme

- Une ligne de **médicament ne rapporte pas de points** : une règle « tous les produits » devient la liste
  des produits hors médicaments ; la caisse écarte les médicaments (`isLineValidForLoyaltyPoints`).
- Une **remise de fidélité ne s'applique jamais à un médicament** : domaine des remises hors médicaments
  au serveur ; la caisse rend les lignes de médicaments non remisables (`isDiscountable`). Le domaine
  envoyé à la caisse reste celui d'Odoo (elle l'évalue sur les données brutes du produit).
- Un **médicament ne peut pas être une récompense** (refus à l'enregistrement du programme).
- Les **clients pros** (`chantrea_pharmacie_clients`, tarif négocié) n'accumulent pas de points.
- Cartes cadeaux et porte-monnaie électronique (moyens de paiement) restent utilisables sur toute la vente.

## Contrôle au serveur (lot 16)

La caisse calcule seule les remises de fidélité : à la réception d'une vente, le serveur signale une remise plus
grande que la part hors médicaments de la vente, ou un médicament offert (anomalie au pharmacien responsable,
D10). Les points annoncés par la caisse après la vente (`confirm_coupon_programs`) sont plafonnés par le serveur
(audit du lot 33, S110) : au plus ce que les règles du programme donnent sur les lignes qui comptent (hors
médicaments et déstockage), une seule fois par vente, sur la carte du client de la vente ; les points retirés, au
plus le coût des récompenses de la vente et ce que rendent ses retours. Hors de la vente, la carte (points,
titulaire, programme, code, échéance, « Update balance ») et son historique ne sont modifiés que par un manager
des pharmacies ou le serveur ; chaque changement de points à la main est noté dans l'historique de la carte avec
son auteur (R7 revu en R17, choix de l'utilisateur le 15/12/2026). Le caissier garde la lecture et la vente.

## Tests

Règles et récompenses (Python) ; tour dans Chrome : 25 points pour 2,50 $ de thermomètre, rien pour le
paracétamol de la même vente, rien pour une clinique.

## Limites connues

- `pos_discount` (remise globale) n'est pas installé dans les pharmacies : `isDiscountable` le
  concernerait aussi.
