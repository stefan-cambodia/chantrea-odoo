# chantrea_pharmacie_achats — achats des pharmacies (lot 15)

Achats groupés entre pharmacies, comparaison des prix fournisseurs, alerte de marge et suivi des avoirs
fournisseur. Dépend de `chantrea_pharmacie_registres` et de `purchase_stock` (Achats natifs, déjà dans le
profil pharmacie) ; aucune dépendance nouvelle. Menu *Pharmacies › Purchases*.

## Droits (D75)

| Groupe | Achats natifs | Peut |
|---|---|---|
| Pharmacien | acheteur (`purchase.group_purchase_user`) | préparer les demandes de prix de ses pharmacies, voir les achats groupés qui les concernent, suivre les avoirs, créer un avoir fournisseur |
| Manager des pharmacies | responsable (`purchase.group_purchase_manager`) | confirmer les commandes des pharmacies (seul à le pouvoir), faire les achats groupés, abandonner un avoir |

Les assistants ne voient pas les Achats. Une commande de la société mère (qui n'est pas une pharmacie)
suit les règles natives.

## Achat groupé (D76)

*Purchases › Grouped purchases* : fournisseur, pharmacies, livraison.

1. **Fill from needs** : pour chaque pharmacie, les médicaments « à commander » de la couverture du stock
   (lot 7) que ce fournisseur vend (tarif ou achat passé ; case pour tous les médicaments), quantité pour
   revenir au maximum (moyenne prévue × (délai fournisseur + stock à garder) − stock vendable − en
   commande), arrondie aux boîtes entières de l'unité d'achat du fournisseur. Une quantité changée à la
   main n'est plus touchée ; son besoin est mis à jour.
2. **Prix** : celui du tarif du fournisseur pour la quantité **totale** de l'achat (paliers par quantité).
3. **Create the requests for quotation** puis **Confirm the orders** (manager ; prix à marge trop faible à
   accepter d'abord, voir D78) :
   - *One pharmacy receives and distributes* : une commande dans la pharmacie qui reçoit. À chaque réception
     validée, la part des autres pharmacies part par un **transfert entre pharmacies** (routes du lot 3),
     préparé avec les **lots reçus** (FEFO), prêt à valider par la pharmacie qui expédie. À l'arrivée, le
     stock est valorisé **au prix d'achat** de la commande (et non au coût de la pharmacie qui reçoit).
     Réception incomplète : chaque pharmacie reçoit au prorata de ce qui lui reste dû, à l'unité inférieure ;
     le reste (arrondis, boîtes en plus) reste à la pharmacie qui reçoit.
   - *One order per pharmacy* : une commande par pharmacie, livrée et facturée chez chacune, au prix obtenu
     sur le total.
4. Suivi sur la fiche : commandes, transferts, reçu par pharmacie ; l'achat passe à « Received » quand plus
   aucune réception n'est attendue.

La facture du fournisseur est celle de la commande (native). Avec une seule commande, elle est dans la
pharmacie qui reçoit ; les autres pharmacies reçoivent leur part par transfert (même société mère, même
comptabilité).

## Prix fournisseurs (D77)

*Purchases › Supplier prices* : une ligne par pharmacie, médicament et fournisseur, prix **à l'unité du médicament**
(comprimé, gélule…), dans la devise de la société, remise déduite, hors taxes :

- dernier prix d'achat et sa date, prix moyen et quantité achetée sur 12 mois (commandes confirmées de la
  pharmacie : chacun ne voit que ses pharmacies, R6 du second audit) ;
- tarif du fournisseur (prix de base, quantité minimale ≤ 1, en cours de validité ; riels convertis au
  dernier taux) ;
- meilleur prix (vert) et écart au meilleur.

À la confirmation d'une commande, le tarif de base du fournisseur prend le prix de la commande et devient
**commun aux pharmacies** ; les tarifs par quantité ne sont pas touchés. Les pharmacies (branches) voient
aussi les tarifs de la société mère (Odoo ne garde sinon que ceux de la société de la commande).

Sur une commande d'une pharmacie, colonne *Cheaper supplier* et bandeau quand un autre fournisseur a vendu
ce médicament moins cher dans les 12 derniers mois ou le propose moins cher au tarif, au-delà d'un écart
(réglage *Cheaper supplier: minimum difference*, 5 %). Bouton *Supplier prices* sur la commande.

## Prix d'achat trop haut (D78)

Marge = (prix de vente public hors taxes − prix d'achat) / prix de vente, à l'unité. Sous le seuil
(réglage *Minimum margin on purchases*, 0 % = prix d'achat au moins égal au prix de vente), la ligne est
en rouge ; à la confirmation, le manager coche « I accept these purchase prices » (nom et date notés sur la
commande, message dans l'historique). Dans un achat groupé, la case est sur la fiche de l'achat.
*Purchases › Low margin medicines* : médicaments dont le dernier prix d'un fournisseur laisse une marge sous
le seuil. Les tarifs pro (lot 13) ne comptent pas.

## Avoirs fournisseur (D79)

Chaque **retour au fournisseur validé** dans une pharmacie crée un avoir attendu (*Purchases › Supplier
credits*) : assistant de retour du lot 8, retours de fin de rappel du lot 10, retour natif d'une réception.

- Valeur : prix d'achat de la commande d'origine du lot (cherchée dans la pharmacie, puis dans toutes),
  au coût à défaut (« At cost »).
- L'assistant de retour **lie le mouvement à la ligne de commande d'origine** quand le lot a été reçu dans
  la même pharmacie chez ce fournisseur : la quantité reçue de la commande diminue. Ce qui n'était pas
  encore facturé est simplement **déduit de la facture** du fournisseur (aucun avoir attendu pour cette
  part) ; le déjà facturé attend un avoir.
- **Create the credit note** : brouillon d'avoir fournisseur natif (lignes liées à la commande), à
  comptabiliser à l'arrivée de l'avoir du fournisseur. Un avoir fait depuis la commande (« Create Bill »)
  ou saisi à la main se rattache dans l'onglet *Credit notes* ; celui qui vient d'une commande du retour est
  rattaché tout seul à sa comptabilisation.
- État d'après les avoirs **comptabilisés**, hors taxes : attendu, partiel, réglé ; abandon par un manager
  avec un motif (la valeur devient une perte).
- Relance : une activité à l'acheteur de la commande d'origine (sinon au pharmacien responsable) quand
  l'avoir est attendu depuis N jours (réglage *Remind of a supplier credit after*, 30 ; tâche planifiée
  quotidienne).

## Transférer plutôt qu'acheter (lot 26, D124)

Sur une demande de prix d'une pharmacie (hors achat groupé), la colonne **Another pharmacy** montre la
pharmacie reliée (« Resupplied by ») qui a ce médicament en trop et **It can send** la quantité qu'elle peut
céder en gardant ses jours de ventes (réglages de l'équilibrage du stock, moins ce qui est déjà promis à un
transfert validé). Le bandeau propose **Transfer instead** : une proposition d'équilibrage (motif *Instead
of a purchase*) par pharmacie source, la ligne de la demande de prix réduite d'autant (unités converties)
ou retirée. Un pharmacien la prépare et un manager des pharmacies la valide ; demandée par un manager, elle
est validée aussitôt. Refusée, la demande de prix est prévenue dans sa discussion.

## Réglages

*Pharmacies › Configuration › Settings › Purchases* (société mère, recopiés sur les branches) : marge
minimale, écart « moins cher ailleurs », délai de relance des avoirs.

## Limites

- Tant qu'une part d'un achat réparti n'est pas transférée, la couverture du stock de la pharmacie servie ne
  la compte pas « en commande » : elle peut encore paraître « à commander ».
- Pas d'appels d'offres (module natif `purchase_requisition` écarté, D77).
- La marge se calcule sur le prix de vente public de la fiche du médicament.

## Sécurité (lot 16)

Second audit (`docs/pharmacy/AUDIT_SECURITE.md`, S15 à S20, `tests/test_audit_lot16.py`) :
- une commande d'une pharmacie ne passe à « confirmée » que par `button_approve` d'un manager (variable du
  serveur pendant la confirmation, pas le contexte) ; confirmée, ses lignes (produit, quantité, prix) ne
  changent que par un manager ;
- l'acceptation des prix (D78) est écrite par l'assistant, exigée par `button_approve`, et tombe quand un prix
  change ou que la commande repasse en brouillon ;
- l'achat groupé d'une commande, le prix de valorisation d'un mouvement et les montants d'un avoir attendu ne
  s'écrivent pas à la main ; un avoir attendu naît seulement d'un retour ; un avoir rattaché est du bon
  fournisseur et de la bonne pharmacie ;
- un achat groupé ne porte que sur des pharmacies de l'utilisateur ; un pharmacien n'en voit que les lignes de sa
  pharmacie (R6) ;
- un avoir n'est valorisé au prix d'achat d'une autre pharmacie que pour un lot venu d'un achat groupé qui la
  concernait ; sinon, au coût de la pharmacie (R6).

## Tests

`tests/test_commandes.py` (droits, prix à l'unité, marge, moins cher ailleurs, tarifs, comparaison),
`tests/test_achat_groupe.py` (besoins, droits, répartition à la réception avec prorata et valorisation,
une commande par pharmacie, marge), `tests/test_avoirs.py` (retour après et avant la facture, avoir depuis
la commande, lot sans commande, relance et abandon), `tests/test_equilibrage.py` (transférer plutôt
qu'acheter : pharmacien puis manager, validation immédiate par un manager, quantité déjà promise, pharmacies
non reliées).
