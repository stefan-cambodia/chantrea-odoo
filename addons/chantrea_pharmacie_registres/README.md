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
- *Sales to check* (lot 25, D119) : un écart par ligne (`chantrea.vente.ecart`), groupé par cause ; filtres
  « To check », « Late », « Checked » ; sélection puis « Mark as checked » (voir `chantrea_pharmacie_pos`).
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

## Équilibrage du stock entre pharmacies (lot 26, D124 à D127)

- **Stock balancing** (*Stock and registers*) : chaque matin (après le risque de péremption, bouton
  *Recompute* pour les managers), une proposition de transfert par paire de pharmacies reliées
  (« Resupplied by » sur la fiche de la pharmacie qui reçoit) :
  1. **Will expire here** : un lot qui périmera avant d'être vendu ici part, tel quel, vers une pharmacie qui
     le vendra avant sa date (ventes prévues × jours restants, moins son stock et ce qui lui arrive) ;
  2. **Overstock** : le stock au-delà de 30 jours de ventes prévues (réglage) part vers une pharmacie
     « à commander » (lot 7), à hauteur de son besoin (délai fournisseur + stock à garder) ;
  3. **Dormant stock** : un produit sans vente depuis 90 jours part vers une pharmacie qui le vend.
- Garde-fous (D126) : pharmacies reliées seulement ; stupéfiants jamais proposés ; proposition gardée
  seulement si elle vaut au moins 20 $ au coût (réglage) ; un produit refusé n'est pas reproposé à la même
  pharmacie pendant 30 jours, ni un produit déjà en route ; chaîne du froid signalée en tête.
- **Validation par un manager des pharmacies** (D125), des deux pharmacies : quantités modifiables (un lot à
  risque ne peut pas dépasser la quantité proposée), **Validate the transfer** ou **Refuse** avec un motif.
  La validation prépare le transfert natif (sortie chez la source, réception chez la destination, routes du
  lot 3), réserve les lots à risque puis le reste en FEFO (jamais les lots mis de côté pour une commande à
  distance prête, lot 34), et donne une activité au pharmacien responsable
  de la pharmacie qui envoie. Les propositions ne sont visibles que de qui a **les deux** pharmacies (stock,
  ventes et coût de l'autre, R6 ; audit du lot 31) : un pharmacien des deux les voit sans pouvoir décider. Une
  ligne ne dépasse jamais la quantité proposée ; la liaison et l'absence de stupéfiants sont revérifiées à la
  validation.
- **Stock balancing gains** (*Reporting*, D127), par ligne reçue : **Purchases avoided** (surstock, dormant,
  achat remplacé : quantité reçue × coût de la source) et **Saved from expiry** (quantité du lot à risque
  vendue par la pharmacie qui reçoit après la réception, suivie six mois). Tuile du tableau de bord.
- L'état, les pharmacies, le validateur et le coût ne s'écrivent pas à la main, même par un manager
  (audit du lot 16) ; les lignes sont créées par l'application, seule leur quantité change. Le lien d'un
  transfert vers sa proposition est posé par l'application, jamais recopié (audit du lot 31).

## Réceptions, retours et destructions (lot 8)

- **Réception d'un fournisseur** (transfert natif d'Odoo, dans une pharmacie) : chaque médicament doit
  avoir un lot et la **date de péremption imprimée sur la boîte** (sans saisie, Odoo daterait le lot du
  jour de la réception). Un lot périmé, ou sans date, bloque la validation ; un lot qui périme dans moins
  de **180 jours** (réglable, 0 = sans contrôle) n'entre qu'après le bouton **Accept short-dated lots**
  d'un pharmacien, tracé sur la réception (qui, quels lots, quelles dates). Un lot ajouté ou une date
  changée ensuite demande un nouvel accord. Un bandeau annonce ces lots avant la validation (D46).
- **Scan boxes** (sur la réception) : un code GS1 DataMatrix ou GS1-128 par ligne, lu par la nomenclature
  GS1 native — GTIN (01) → produit par son code-barres ou celui d'un conditionnement (la quantité de la
  boîte), péremption (17, jour 00 = fin du mois), lot (10), quantité (30/37). Les boîtes sont regroupées
  par produit et lot ; les codes non reconnus restent dans la fenêtre avec leur motif, rien n'est ajouté
  pour eux. Un lot déjà connu garde sa date (D47).
- **Return to supplier** (listes *Expiring soon* et *Expired*, pharmaciens) : lots d'une seule pharmacie,
  en quarantaine ou en stock ; fournisseur proposé = celui de la dernière réception du lot (à choisir pour
  un lot entré par inventaire), motif, quantités. Le transfert de sortie est préparé avec ces lots exacts
  et validé quand la marchandise part ; le registre des stupéfiants le montre alors en sortie. L'avoir du
  fournisseur se demande dans les Achats natifs (D48) ; avec `chantrea_pharmacie_achats` (lot 15), le retour
  garde son motif, est lié à la commande d'origine et crée un avoir attendu (D79).
- **Destruction reports** : procès-verbal par pharmacie — date, méthode, lieu, témoin (obligatoire),
  représentant des autorités (obligatoire s'il contient un stupéfiant ou un psychotrope : hypothèse à
  faire valider par le pharmacien responsable). **Add quarantine stock** le remplit ; la validation par un
  pharmacien crée les rebuts natifs (sortie du stock et de sa valeur), numérote le procès-verbal
  (`DEST/<code>/<année>/<n°>`) et le fige ; un procès-verbal validé ne s'annule ni ne se supprime. Le
  registre des stupéfiants montre ces sorties sous le numéro du procès-verbal. **PDF** khmer / anglais pour
  les signatures (D49).

## Comptages et écarts (menu *Stock counts*, lot 9)

- **Feuille de comptage à l'aveugle** : un pharmacien ouvre une feuille pour une pharmacie — tout le stock,
  les stupéfiants, un emplacement, des produits choisis ou **les produits dus** (comptage tournant) — et
  désigne le compteur, assistant compris. **Start** crée une ligne par produit, lot et emplacement en stock
  (numéro `INV/<code>/<année>/<n°>`). Le compteur saisit les quantités sans voir le stock théorique et
  ajoute un lot trouvé sur l'étagère (nom et date de la boîte). Le théorique est calculé à **Finish**, à
  l'instant où chaque ligne a été comptée : la pharmacie reste ouverte pendant le comptage. Pour un
  comptage sur papier saisi plus tard, renseigner *Counted at* (D50).
- **Validation** par un pharmacien : second comptage à l'aveugle des lignes en écart (**Recount**),
  motif par ligne (obligatoire pour un stupéfiant). Chaque écart devient un ajustement d'inventaire natif
  au numéro de la feuille, appliqué comme une **différence** (les ventes faites depuis le comptage
  restent ; le stock ne passe pas sous zéro). Coût de la branche figé à la validation. Au-dessus du seuil
  (20 $ par défaut) ou dès qu'un stupéfiant a un écart, un manager des pharmacies approuve ou renvoie la
  feuille. PDF khmer / anglais : feuille de comptage (sans quantités) et procès-verbal des écarts (D51).
- **Stupéfiants** : le 1ᵉʳ de chaque mois, une feuille « stupéfiants » est préparée dans chaque pharmacie
  qui en détient, avec un rappel au pharmacien responsable ; la fiche de la pharmacie montre la date du
  dernier comptage ; le registre PDF liste les comptages validés de la période (D52).
- **Comptage tournant** : les produits sont classés A, B ou C d'après la valeur vendue au coût en
  90 jours dans la pharmacie (A = 80 % de cette valeur, B = les 15 % suivants, C = le reste et les
  produits non vendus) et recomptés tous les 30, 90 et 180 jours. Le périmètre *Products due for
  counting* prend les plus en retard d'abord (jamais comptés en tête), 30 par feuille, sans ceux d'une
  feuille déjà ouverte ni les stupéfiants (comptés chaque mois). Chaque ligne garde sa classe et la date
  du comptage précédent (D53).
- **Stock variances** (*Reporting*) : écarts des comptages validés, en valeur et en quantité, par
  pharmacie, mois, motif, produit, compteur, classe ABC ; filtres manques, excédents, inexpliqués,
  stupéfiants.

## Rappels de lots et pharmacovigilance (lot 10)

- **Lot recalls** (*Stock and registers*) : un pharmacien saisit l'avis du fabricant, du Ministère de la
  Santé, du fournisseur ou une décision interne — médicament, lots (ou tous les lots), référence, motif,
  fournisseur à qui rendre le stock. **Launch the recall** (manager des pharmacies seulement, le rappel
  touche toutes les pharmacies) : numéro `RCL/<année>/<n°>`, lots marqués « Recalled » (bandeau sur la
  fiche du lot), stock vendable de chaque pharmacie mis en **quarantaine** (transfert validé au numéro du
  rappel), stock trouvé figé, une activité par pharmacien responsable pour retirer les boîtes des
  étagères. La caisse ne propose plus ces lots et refuse une boîte scannée ou saisie (D54).
- **Ventes et patients** : onglet *Sales* — chaque vente de caisse des lots (pharmacie, date, quantité,
  patient et téléphone de l'ordonnance, sinon client de la vente). Le pharmacien coche **Told** après
  l'appel (qui, quand, note). Une vente sans patient ne peut être suivie : affichage en pharmacie. Une
  vente faite hors ligne après le lancement rejoint le rappel à la synchronisation (D55).
- **Fin du rappel** : **Return to supplier** prépare un retour par pharmacie (assistant D48, motif
  « rappel »), **Destroy** un procès-verbal de destruction en brouillon (D49), avec le stock en
  quarantaine. Le stock restant (toutes pharmacies) est suivi ; un manager **clôt** le rappel quand il
  n'en reste plus, ou avec un motif (D56).
- **Journal du rappel** (PDF khmer / anglais) : avis, lots, stock trouvé, sorties, stock restant, ventes
  et patients prévenus, sans les numéros de téléphone.
- **Adverse reactions** (*Prescriptions*, pharmaciens) : déclaration d'un effet indésirable — patient
  (nom ou initiales, âge, sexe, poids), médicament et lot, posologie, dates, description, gravité,
  évolution, mesures. Numéro `ADR/<code>/<année>/<n°>`, **PDF** khmer / anglais pour le Ministère de la
  Santé, date et référence de l'envoi. Un lot visé par plusieurs déclarations est signalé ; **Prepare a
  recall** ouvre une fiche de rappel en brouillon (D57, hypothèse : destinataire et formulaire officiel
  à faire valider).

## Dépôts en banque (menu *Stock and registers*, lot 11)

- **Bank deposits** : dépôt des espèces à la banque — date, dollars et riels, banque, bordereau ;
  validé par un pharmacien (`DEP/<code>/<année>/<n°>`). La fiche de la pharmacie montre les **espèces
  à déposer** : comptées à chaque clôture, fond déduit, moins les dépôts, depuis la date de départ des
  réglages ; rappel quotidien au pharmacien responsable au-delà de 500 $ (réglage) (D62).

## Rapports et tableau de bord (menu *Reporting*)

- Ventes par pharmacie (analyse native des ventes de caisse : pharmacie, caisse, session, vendeur, mois ;
  chiffre d'affaires, marge, quantités), complétée par la classe thérapeutique, le nom générique, la
  classe de délivrance, les antibiotiques, le mode de délivrance (sur ordonnance, sur dérogation, sans
  ordonnance), l'heure et le jour de la semaine à l'heure de la pharmacie (fuseau de la branche, Phnom
  Penh à défaut).
- **Medicines dispensed** : médicaments par classe thérapeutique et mode de délivrance ; avec le filtre
  *Antibiotics*, la part des antibiotiques vendus sans ordonnance.
- **Busy hours** : ventes par heure et par jour de la semaine, pour planifier le personnel.
- Valeur du stock par pharmacie (managers du stock : Odoo leur réserve la valeur) : vue SQL `chantrea.valeur.stock`,
  quantité × coût du produit dans la branche (lot 16 : le calcul d'Odoo, quant par quant, prenait 47 s pour
  10 pharmacies ; voir `docs/pharmacy/PERFORMANCES.md`).
- Ordonnances et dérogations par pharmacie et par mois ; périmés.
- **Losses** : valeur au coût des médicaments détruits (procès-verbaux validés), par pharmacie et par mois.
- **Stock variances** : démarque constatée aux comptages (voir ci-dessus).
- **Cash differences** : écarts de caisse des sessions clôturées, par pharmacie, caisse, mois,
  responsable ; **KHQR payments** : paiements KHQR à vérifier ; **Discounts and refunds** : remises,
  retours, lignes effacées et tickets abandonnés (lot 25, D123) par employé, accord du pharmacien (lot 11).
- Tableau de bord : cartes des pharmacies (caisses, ventes du jour, sessions ouvertes, lots bientôt périmés,
  lots périmés en stock, licence).

## Configuration

*Pharmacies › Configuration › Settings* (administrateur) : seuils des rappels de péremption, quarantaine
automatique, délai fournisseur et stock à garder (réapprovisionnement), durée de vie minimale d'un lot à
la réception, seuil d'approbation des écarts de comptage, fréquences du comptage tournant par classe
et nombre de produits par feuille, jours de ventes gardés et valeur minimale de l'équilibrage du stock
(lot 26). Fiche pharmacie : « Resupplied by ».

## Tests

`scripts/tests.sh --profil pharmacie` : ordonnances (création, rapprochement, droits), registre (entrées,
ventes, quarantaine, cloisonnement, PDF par période), péremptions (seuils, unicité, quarantaine manuelle et
automatique), transferts (FEFO, réception, registres des deux pharmacies), rapports, couverture et
réapprovisionnement, réceptions (date de la boîte, accord du pharmacien, scan GS1), retours au fournisseur,
destructions (rebuts, valeur, stupéfiants devant les autorités, droits), comptages (aveugle, théorique à
l'instant du comptage, écarts appliqués en différence, approbation, comptage mensuel des stupéfiants,
classes ABC et produits dus, droits du compteur), rappels (lancement par un manager, quarantaine dans
toutes les pharmacies, ventes et patients prévenus, retours, destructions, clôture, cloisonnement),
effets indésirables (droits, signalement d'un lot, envoi, rappel préparé), équilibrage du stock
(`tests/test_equilibrage.py` : péremption puis surstock, stock dormant, garde-fous, refus, validation par
un manager des deux pharmacies, lot réservé, réception et gains, champs tenus par l'application). `tests/test_audit_lot16.py` : une
attaque par appel direct par test (second audit de sécurité, `docs/pharmacy/AUDIT_SECURITE.md`).

## Données des autres pharmacies (lot 16, R6)

Le risque de péremption suggère une pharmacie qui vend le produit plus vite seulement parmi celles de
l'utilisateur (la liste complète est gardée en base, illisible). Le rapport *Cash differences* montre si le
responsable d'un écart l'a confirmé par son code (R9, `chantrea_pharmacie_pos`).

## Limites connues

- Valeur du stock par pharmacie : suppose le coût standard ou moyen (réglage des pharmacies) ; un produit au
  coût FIFO y est valorisé à son coût de la branche.

- Les quantités prescrites ne sont pas saisies à la caisse : une ordonnance n'a pas d'état « partiellement
  délivrée » ; elle liste ce qui a été délivré.
- Le registre ne reprend que les mouvements faits dans Odoo : le stock d'ouverture passe par l'import
  *Import opening stock* de la fiche pharmacie (un inventaire), jamais par une modification directe des
  quantités.
- Réception contrôlée : seules les réceptions d'un fournisseur dans l'entrepôt d'une pharmacie ; un
  transfert entre pharmacies garde les lots et les dates de la pharmacie source.
- Scan des boîtes : une fenêtre de saisie pour douchette (un code par ligne), pas d'application mobile
  de codes-barres. Un code sans lot ni péremption (EAN-13 simple) n'ajoute rien : saisie à la main.
- Retour au fournisseur : l'avoir n'est pas créé ici ; son suivi est dans `chantrea_pharmacie_achats` (lot 15).
- Destruction de stupéfiants devant un représentant des autorités : hypothèse à faire valider par le
  pharmacien responsable (comme D16).
- Rappels : seules les ventes de caisse sont retrouvées (lot saisi à la ligne) ; une caisse ouverte avant
  le lancement et restée hors ligne peut encore vendre le lot (vente signalée à la synchronisation). Le
  patient se prévient par téléphone, hors d'Odoo.
