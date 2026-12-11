# chantrea_pharmacie_tableau — tableau de bord du gérant (lot 14)

Page *Pharmacies › Dashboard* (composant OWL, D71) et résumé hebdomadaire par courriel (D74). Dépend de
`chantrea_pharmacie_registres` ; aucune dépendance nouvelle.

## Qui la voit (D72)

- **Managers des pharmacies** : toutes les pharmacies de leurs branches et le consolidé (avec une ligne
  par pharmacie), même si les branches ne sont pas cochées dans le sélecteur de sociétés ; un bouton
  « Tick my pharmacies » les coche pour que les analyses ouvertes depuis les tuiles les montrent.
- **Pharmacien responsable** d'une pharmacie (fiche de la pharmacie) : sa pharmacie, marge comprise.
- Les autres pharmaciens voient un message ; les assistants n'ont pas le menu.

Le calcul est fait par le serveur (`chantrea.pharmacie.tableau_de_bord`), en `sudo`, limité à ces
pharmacies ; une pharmacie demandée hors de la liste est refusée.

## Indicateurs (D73)

Période jour, semaine (lundi → dimanche), **mois** (défaut) ou année, à l'heure du Cambodge, avec les
flèches pour remonter le temps. La période en cours s'arrête à aujourd'hui et se compare **à date
égale** : du 1ᵉʳ au 4 décembre contre du 1ᵉʳ au 4 novembre et du 1ᵉʳ au 4 décembre de l'an dernier.
Jour et semaine se comparent 7 jours et 52 semaines plus tôt (même jour de la semaine) ; l'année
n'a que l'an dernier.

| Tuile | Calcul | Ouvre |
|---|---|---|
| Sales (excl. tax) | ventes de caisse hors taxes, retours déduits | *Sales by pharmacy* |
| Margin, Margin rate | chiffre d'affaires − coût des lignes (coût d'Odoo à la vente) | idem |
| Sales count, Average basket | tickets payés (retours exclus) ; chiffre d'affaires / tickets | idem |
| Stock variances | valeur nette des feuilles de comptage validées (lot 9) | *Stock variances* |
| Losses destroyed | procès-verbaux de destruction validés (lot 8) | *Losses* |
| Cash differences | écarts nets des clôtures, nombre à expliquer (lot 11) | *Cash differences* |
| Stock balancing gains | péremption évitée (à la pharmacie qui envoie) + achats évités (à celle qui reçoit), par date de réception (lot 26) | *Stock balancing gains* |

**Au jour** (sans comparaison) : valeur du stock, ruptures (médicament vendu en 90 jours sans stock
vendable), à commander (lot 7), lots périmés hors quarantaine, lots bientôt périmés, valeur à risque
de péremption, rappels en cours, espèces à déposer. **Points d'attention** : lots périmés en stock,
rappels, licence à renouveler ou expirée, ruptures, comptages à approuver, stupéfiants pas comptés
depuis plus de 31 jours, clôtures à expliquer, espèces au-delà du seuil de dépôt, ventes à vérifier (en rouge
s'il y en a en retard, lot 25, D122), transferts proposés à décider (chez la pharmacie qui recevrait, lot 26)
— repris dans le résumé quotidien des alertes.

Graphique : chiffre d'affaires hors taxes des 13 mois qui finissent avec la période, par pharmacie.
Les mois finis depuis plus d'un mois sont gardés (`chantrea.tableau.mois`, écrit par la page en sudo) :
seuls le mois en cours et le précédent sont relus dans les ventes (lot 20). Une vente créée ou modifiée
plus tard dans un mois gardé (caisse restée hors ligne, correction) fait oublier ce mois, relu à
l'ouverture suivante. Valeur du stock : celle de
l'écran *Stock value by pharmacy* (vue SQL), sauf les produits au coût FIFO ou valorisés par lot, dont la
valeur est calculée par Odoo.
Dates et noms des mois mis en forme par le serveur (Babel) : le Chrome de bureau n'a pas les données
du khmer et retomberait sur la langue du système.

## Résumé hebdomadaire (D74)

Chaque lundi à 7 h (heure du Cambodge) : la semaine passée contre la précédente et la même semaine
l'an dernier, le tableau par pharmacie (managers), les chiffres du jour et les points d'attention,
avec un lien vers la page. Consolidé aux managers des pharmacies, sa pharmacie à chaque pharmacien
responsable, dans la langue de chacun, seulement à qui a une adresse. Réglage *Pharmacies ›
Configuration › Settings › Dashboard* pour l'arrêter.

## Tests

Python : accès, chiffre d'affaires / marge / panier et comparaisons, pertes, écarts de caisse,
consolidé, chiffres du jour, ruptures, points d'attention, gains de l'équilibrage du stock, résumé hebdomadaire ; périodes (mois
courts, 29 février). Node (`tests/calculs.test.mjs`) : évolutions et couleurs. Tour dans Chrome : page,
choix de la pharmacie et de la période, ouverture de l'analyse des ventes.

## Limites connues

- Ventes de caisse seulement (les factures saisies hors caisse n'y sont pas).
- La marge dépend du coût des produits dans chaque branche (coût d'Odoo au moment de la vente).
- Une analyse ouverte depuis une tuile ne montre que les branches cochées dans le sélecteur de sociétés
  (comportement d'Odoo) : bouton « Tick my pharmacies ».
