# chantrea_pharmacie_registres — registres et pilotage des pharmacies

Back-office des pharmacies (`chantrea_pharmacie`, `chantrea_pharmacie_pos`) : ordonnances, registre des
stupéfiants, péremptions et quarantaine, transferts entre pharmacies, rapports. Menus réservés aux
pharmaciens et aux managers ; chacun ne voit que ses pharmacies.

## Ordonnances (menu *Prescriptions*)

- Au Cambodge l'ordonnance est souvent absente (réglage de la caisse, D33) : une ordonnance est
  **enregistrée quand le patient en apporte une**. À la réception d'une vente, chaque ordonnance saisie à
  la caisse est retrouvée (même pharmacie, n°, prescripteur — casse et espaces près — et date) ou créée :
  patient, prescripteur, établissement, photo, pharmacien, médicaments délivrés (lots, posologie) et ventes.
  Une ordonnance peut aussi être saisie au back-office.
- *Dispensings* : toutes les délivrances (ordonnances et dérogations) ; *Exceptions journal* : les
  dérogations, avec leur motif et le pharmacien qui les a validées.

## Stock et registres (menu *Stock and registers*)

- **Registre des stupéfiants et psychotropes** : tiré des mouvements de stock validés (aucune saisie en
  double) — entrées, sorties, solde cumulé par pharmacie, produit et lot, n° d'ordonnance des ventes. Un
  mouvement interne (quarantaine) ne change pas le solde ; un transfert sort d'une pharmacie et entre dans
  l'autre. **PDF** khmer / anglais par pharmacie et par période : solde d'ouverture, mouvements, solde de
  clôture, pharmacien responsable et signature.
- **Péremptions** : chaque jour à 7 h, activité pour le pharmacien responsable de la pharmacie qui détient
  le lot, à **90** puis **30** jours (réglables) et à la péremption, une seule fois par lot, pharmacie et
  seuil. Vues *Expiring soon* et *Expired* par pharmacie, bouton **Move to quarantine** (transfert interne
  validé vers l'emplacement de quarantaine, que les caisses ne voient pas) ; quarantaine automatique en
  option.
- **Transferts entre pharmacies** : sur la fiche, « Resupplied by » (réapprovisionnement natif d'Odoo par
  le transit inter-sociétés des branches) et bouton **Request stock** : livraison chez la pharmacie source
  (lots en FEFO, jamais périmés), réception chez la destination. Les règles de réapprovisionnement min/max
  natives (Inventaire › Opérations › Réapprovisionnement) peuvent utiliser ces routes.

## Réapprovisionnement et pertes (menu *Stock and registers*, lot 7)

- **Stock cover** : par pharmacie et produit, stock vendable (non périmé, hors quarantaine), périmé encore
  en stock, en commande, ventes nettes des retours sur 30 et 90 jours, moyenne par jour, **saison** (l'an
  dernier, les 30 jours qui viennent comparés aux 30 derniers : évolution de toute la pharmacie × celle du
  produit dans toutes les pharmacies, comptée d'autant moins que les ventes étaient rares ou irrégulières,
  entre 0,5 et 3 ; D45), moyenne prévue et
  jours de couverture. Filtres **To order** (vendu, et le stock avec ce qui arrive dure moins que le délai
  fournisseur, en rouge), **Dormant stock** (aucune vente en 90 jours, en gris), **Expired in stock**.
- **Reorder from sales** (fiche pharmacie, managers ; et chaque semaine) : règles de réapprovisionnement
  min/max natives d'après les ventes prévues (saison comprise) — minimum = ventes pendant le délai fournisseur, maximum = minimum +
  stock à garder (réglages, 7 et 30 jours par défaut) — puis l'écran natif *Replenishment* : « Order » crée
  la demande de prix au fournisseur du produit, ou le transfert depuis une pharmacie qui la réapprovisionne.
  Une règle faite à la main n'est jamais modifiée.
- **Expiry risk** (recalculé chaque matin, bouton *Recompute*) : lots qui périmeront avant d'être vendus au
  rythme actuel, le premier à périmer vendu d'abord ; quantité et **valeur au coût**, et la pharmacie qui
  vend ce produit plus vite (« Sells faster » : un transfert peut sauver le lot) (D44).

## Rapports et tableau de bord (menu *Reporting*)

- Ventes par pharmacie (analyse native des ventes de caisse : pharmacie, caisse, session, vendeur, mois ;
  chiffre d'affaires, marge, quantités), complétée par la classe thérapeutique, le nom générique, la
  classe de délivrance, les antibiotiques, le mode de délivrance (sur ordonnance, sur dérogation, sans
  ordonnance), l'heure et le jour de la semaine à l'heure de la pharmacie (fuseau de la branche, Phnom
  Penh à défaut).
- **Medicines dispensed** : médicaments par classe thérapeutique et mode de délivrance ; avec le filtre
  *Antibiotics*, la part des antibiotiques vendus sans ordonnance.
- **Busy hours** : ventes par heure et par jour de la semaine, pour planifier le personnel.
- Valeur du stock par pharmacie (managers du stock : Odoo leur réserve la valeur).
- Ordonnances et dérogations par pharmacie et par mois ; périmés.
- Tableau de bord : cartes des pharmacies (caisses, ventes du jour, sessions ouvertes, lots bientôt périmés,
  lots périmés en stock, licence).

## Configuration

*Pharmacies › Configuration › Settings* (administrateur) : seuils des rappels de péremption, quarantaine
automatique, délai fournisseur et stock à garder (réapprovisionnement). Fiche pharmacie : « Resupplied by ».

## Tests

`scripts/tests.sh --profil pharmacie` : ordonnances (création, rapprochement, droits), registre (entrées,
ventes, quarantaine, cloisonnement, PDF par période), péremptions (seuils, unicité, quarantaine manuelle et
automatique), transferts (FEFO, réception, registres des deux pharmacies), rapports.

## Limites connues

- Les quantités prescrites ne sont pas saisies à la caisse : une ordonnance n'a pas d'état « partiellement
  délivrée » ; elle liste ce qui a été délivré.
- Le registre ne reprend que les mouvements faits dans Odoo : le stock d'ouverture passe par l'import
  *Import opening stock* de la fiche pharmacie (un inventaire), jamais par une modification directe des
  quantités.
