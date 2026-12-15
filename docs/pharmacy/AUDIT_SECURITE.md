# Audit de sécurité des modules pharmacie — 01/12/2026

Périmètre : `chantrea_pharmacie`, `chantrea_pharmacie_pos`, `chantrea_pharmacie_registres` (branche
`feature/pharmacy`). Odoo 19 et OCA hors périmètre, sauf leurs comportements qui touchent ces modules.

## Méthode

1. **Lecture du code** : routes HTTP (aucune), méthodes publiques appelables par RPC (`call_kw` :
   toute méthode sans `_` initial), usages de `sudo()` (48), SQL brut (1 : vue du registre, sans
   paramètre), droits d'accès, règles d'enregistrement, champs réservés (`groups`), contenu HTML.
2. **Tests d'intrusion** sur la base locale de démonstration `pharmacie`, avec les droits réels des
   utilisateurs de démonstration (caissier, pharmacien de Phnom Penh, manager), chaque appel étant
   celui qu'un attaquant ferait par RPC ; tout annulé ensuite. Script rejoué après correction.
3. **Tests de non-régression** : `chantrea_pharmacie_registres/tests/test_securite.py` (une attaque par
   test) et un tour de caisse joué par un utilisateur qui n'a que le rôle de caissier.

## Constats

| # | Gravité | Constat | État |
|---|---|---|---|
| S1 | **Élevée** | Un caissier pouvait **modifier une délivrance** d'une vente payée (ordonnance changée en dérogation, motif, pharmacien validateur) ou **en créer une** au nom d'un pharmacien, par appel direct : falsification de la traçabilité (ordonnances, stupéfiants). | Corrigé : hors synchronisation d'une vente par la caisse, seul un pharmacien crée ou corrige une délivrance. Le passage par la caisse est reconnu par une variable du serveur, pas par le contexte (que le client fournit). |
| S2 | Moyenne | Un caissier pouvait **mettre en quarantaine** n'importe quel lot de sa pharmacie, même non périmé (transfert validé par le système) : médicament retiré de la vente. | Corrigé : réservé aux pharmaciens. |
| S3 | Moyenne | Un pharmacien pouvait **demander du stock pour une pharmacie qui n'est pas la sienne** (bons de livraison et de réception créés par le système dans deux autres branches). | Corrigé : la pharmacie destinataire doit être accessible à l'utilisateur. |
| S4 | Faible | Un caissier pouvait lancer **« Set up KHQR »** (compte bancaire, journal, moyens de paiement créés par le système). Les valeurs restaient celles du manager. | Corrigé : réservé aux managers. |
| S5 | Faible | **Rappels de péremption** sans règle multi-sociétés : un pharmacien pouvait lire ceux des autres pharmacies (lots, pharmacie). | Corrigé : règle sur la société de la pharmacie. |
| F1 | **Bloquant (fonctionnel)** | Un utilisateur qui n'a que le rôle **« Assistant / Cashier »** ne pouvait **pas enregistrer la vente d'un médicament** : Odoo cherche le lot avec ses droits, et seuls les utilisateurs du stock lisent les lots. Les tours de caisse passaient parce qu'ils tournaient avec un manager. | Corrigé : lecture seule des lots pour les caissiers ; tour de caisse joué par un caissier. |

Vérifié sans faille : création de pharmacie, de caisse, du stock d'ouverture et modification de la
pharmacie par un caissier ; lecture des notes de santé et du consentement ; lecture des ordonnances
et du registre par un caissier ; modification des médicaments et des lots par un caissier ; lots,
délivrances, ordonnances, registre, ventes et quarantaine d'une autre pharmacie ; impression du
registre d'une autre pharmacie (vide) ; demande de stock à une autre pharmacie **pour la sienne**
(fonction voulue, D36 : la route de réapprovisionnement est déclarée au passage) ; nom de caisse contenant du HTML dans « To do before
opening » (échappé).

## Risques résiduels (décisions à prendre)

| # | Gravité | Risque | Recommandation |
|---|---|---|---|
| R1 | Élevée → **traité (D43)** | **PIN des pharmaciens.** Pour fonctionner hors ligne, Odoo (`pos_hr`) envoie à chaque caisse l'empreinte SHA-1 du PIN de chaque employé : un PIN de 4 chiffres se retrouve en moins d'une seconde, et un caissier pouvait valider une ordonnance au nom d'un pharmacien. | D43 (01/12/2026) : validation par un **code de validation** propre au pharmacien, haché sur le serveur et jamais envoyé à la caisse ; jeton signé lié à la délivrance ; 5 codes faux, 15 minutes de blocage. Reste : hors ligne, le PIN de la caisse sert encore, mais la délivrance est **signalée** au pharmacien responsable ; le réglage « toujours » supprime ce repli. La connexion à la caisse sous le nom d'un pharmacien (PIN de `pos_hr`) reste possible, sans lui permettre de valider. |
| R2 | Moyenne | **Données envoyées par la caisse** (prix, quantités, délivrances) : Odoo leur fait confiance (fonctionnement natif). Le serveur ne refuse jamais une vente payée (D10) mais signale les écarts : médicament sur ordonnance sans délivrance, validateur non pharmacien, lot inconnu ou périmé. | Accepté (D10). Suivre les ventes « To check ». |
| R3 | Faible | Un pharmacien peut corriger une délivrance sans trace de l'ancienne valeur. | Option : suivi des modifications (historique) sur les délivrances. |
| R4 | Faible | Les allergies des patients et l'historique de leurs délivrances sont lisibles par les caissiers de la pharmacie (alerte d'allergie à la caisse, D31) ; notes de santé et consentement restent réservés aux pharmaciens. | Accepté (D31). |

Hors périmètre, à vérifier au déploiement (`docs/DEPLOIEMENT.md`) : HTTPS, double authentification,
gestionnaire de bases fermé, sauvegardes chiffrées, mots de passe.

---

# Second audit — 05/12/2026 (lot 16, D80)

Résultat : 24 failles corrigées (S6 à S29), chacune couverte par un test ; risques résiduels tranchés le
05/12/2026 : R5 et R7 acceptés ; R6, R8, R9 et R10 traités.

Périmètre : ce qui a été ajouté depuis le premier audit (lots 7 à 15) : `chantrea_pharmacie_registres`
(couverture, réceptions, retours, destructions, comptages, rappels, effets indésirables, dépôts en banque),
`chantrea_caisse` et `chantrea_pharmacie_pos` (contrôle de caisse, conseil au comptoir),
`chantrea_pharmacie_clients`, `chantrea_pharmacie_fidelite`, `chantrea_pharmacie_tableau`,
`chantrea_pharmacie_achats`.

## Méthode

Même modèle d'attaque qu'au premier audit : un utilisateur connecté (caissier, pharmacien d'une pharmacie,
manager limité à certaines pharmacies) appelle directement n'importe quelle méthode publique (RPC), avec
n'importe quels arguments, identifiants et contexte, ou envoie une vente fabriquée à `sync_from_ui`.

1. **Lecture du code**, en quatre relectures indépendantes (registres des lots 7-8, registres des lots 9-11,
   caisse et clients, achats et tableau de bord), vérifiée contre le source d'Odoo 19.
2. **Un test par attaque** (`tests/test_audit_lot16.py` de chaque module concerné, et les tests de la caisse) :
   chaque test rejoue l'appel de l'attaquant et vérifie qu'il est refusé ou signalé.

**Cause la plus fréquente** : dans Odoo, `readonly=True` ne protège que l'écran. Un appel direct écrit tout
champ que les droits du modèle laissent modifier : état, numéro, validateur, accord, montant calculé. Les
champs que seule l'application doit écrire sont désormais refusés hors du serveur
(`chantrea_pharmacie/models/outils.py`, `refuser_champs_serveur`), et les actions les écrivent en sudo après
leurs propres contrôles. Odoo ne revérifie pas non plus les règles d'accès après une écriture : un
enregistrement ne peut plus être « déplacé » vers une pharmacie que l'utilisateur n'a pas.

## Constats

Numérotés à la suite du premier audit.

| # | Gravité | Constat | État |
|---|---|---|---|
| S6 | Moyenne | Le contrôle de réception (D46 : lot périmé, péremption courte) se sautait avec le contexte `skip_sanity_check` : lots périmés entrés en stock vendable sans trace. | Corrigé : contrôle refait à la validation, où il ne peut pas être évité. |
| S7 | Moyenne | L'accord de péremption courte s'écrivait à la main (au nom d'un autre pharmacien, sans message) ; un accord pour 2 boîtes valait pour 200. | Corrigé : écrit seulement par le bouton, lié à la quantité. |
| S8 | Moyenne | Procès-verbal de destruction créé « validé » sans rebut, ou modifié (témoin, quantités, coût) après validation, ou remis en brouillon puis supprimé. | Corrigé : état, numéro et validateur écrits par l'action ; procès-verbal figé une fois validé. |
| S9 | Faible | L'assistant de retour au fournisseur, créé par appel direct, ne vérifiait pas la pharmacie (bloqué en pratique par Odoo). | Corrigé : pharmacie accessible, lots de cette pharmacie. |
| S10 | **Élevée** | Une ligne de comptage posée sur l'emplacement d'une **autre pharmacie** en lisait le stock et, à la validation, le modifiait (en sudo). | Corrigé : emplacement et lot de la pharmacie de la feuille seulement. |
| S11 | Moyenne | Un pharmacien écrivait l'écart, le coût ou la case « stupéfiant » d'une ligne : approbation du manager évitée, comptage absent du registre des stupéfiants ; validateur et approbateur falsifiables ; le compteur choisissait l'heure de référence (un vol caché par une réception). | Corrigé : ces champs ne s'écrivent que par les actions ; l'heure d'un comptage sur papier est fixée par un pharmacien. |
| S12 | Moyenne | Un pharmacien de n'importe quelle pharmacie clôturait, annulait ou supprimait un rappel lancé par un manager. | Corrigé : état et dates par les actions ; suppression d'un brouillon par son auteur ou un manager. |
| S13 | Moyenne | Un dépôt en banque validé se réécrivait (espèces manquantes cachées), ou se créait « validé » avec un montant négatif ; un caissier lisait les espèces du coffre. | Corrigé : dépôt figé ; espèces à déposer réservées aux pharmaciens. |
| S14 | Faible | Une déclaration d'effet indésirable envoyée au Ministère se rouvrait et se réécrivait ; le déclarant se choisissait. | Corrigé : figée une fois envoyée ; déclarant = celui qui déclare. |
| S15 | **Élevée** | D75 contourné : un pharmacien confirmait seul une commande (écriture de l'état, ou création « confirmée ») ; une commande confirmée grossissait ou changeait de prix sous sa main. | Corrigé : confirmation reconnue par une variable du serveur pendant `button_approve` (pas le contexte) ; lignes d'une commande confirmée modifiées par un manager seulement. |
| S16 | Moyenne | Rattacher sa commande à un achat groupé déclenchait, à la réception, une répartition en sudo vers d'autres pharmacies. | Corrigé : rattachement écrit par l'achat groupé seulement. |
| S17 | Moyenne | Avoir attendu (D79) abandonné, soldé, déplacé ou rattaché à l'avoir d'un autre fournisseur par un pharmacien. | Corrigé : créé seulement par un retour ; abandon et montants par les actions ; avoir rattaché du bon fournisseur et de la bonne pharmacie. |
| S18 | Faible | D78 : `button_approve` appelé directement ou une clé de contexte confirmaient une marge trop faible sans accord noté ; accord resté après un retour en brouillon ou un prix changé ; acceptation falsifiable. | Corrigé : accord obligatoire, écrit par l'assistant, effacé quand un prix change. |
| S19 | Faible | Prix de valorisation d'un achat groupé écrit à la main sur un mouvement de stock. | Corrigé. |
| S20 | Faible | Un manager limité à certaines pharmacies faisait un achat groupé (commandes et transferts en sudo) pour les autres. | Corrigé : toutes les pharmacies de l'achat dans les siennes. |
| S21 | **Élevée** | **Jeton d'accord du pharmacien** (D43) : un seul jeton par vente, non lié à ce qui était approuvé. Un accord pour 12 % couvrait 100 % de remise, un retour plus gros ou un crédit sans limite ; le jeton d'une délivrance valait accord de remise et de crédit. | Corrigé : une portée par objet (délivrance, remise ou retour, crédit) ; le jeton signe le plafond approuvé (remise maximale et montant rendu, montant à crédit) ; la caisse redemande l'accord au-delà, le serveur signale une vente qui en sort ; changer l'approbateur sans jeton fait tomber la vérification. |
| S22 | **Élevée** | **KHQR** : l'état « vérifié par Bakong » venait de la caisse (champ envoyé, ou tout `transaction_id`) ; un vrai paiement Bakong pouvait couvrir plusieurs ventes ; un QR en riels se comparait à un montant donné par la caisse. Un caissier encaissait en espèces et déclarait un KHQR. | Corrigé : le serveur note chaque paiement que Bakong lui confirme (`chantrea.khqr.verification`) ; un paiement n'est vérifié qu'avec sa vérification, qui couvre le montant et ne sert qu'une fois ; état écrit par le serveur seulement ; la vérification de nuit refuse un paiement Bakong déjà compté et un QR en riels trop petit. |
| S23 | Moyenne | **Écart de caisse** : le comptage en dollars et riels était indépendant du total compté qu'Odoo comptabilise (on déclarait l'attendu, puis on clôturait avec le vrai comptage) ; écart, responsable et fond réécrits après coup. | Corrigé : champs du comptage écrits par la caisse seulement ; à la clôture, un comptage qui ne correspond pas au total d'Odoo est toujours signalé, et l'écart d'Odoo fait foi. |
| S24 | Moyenne | **Données de santé** : l'historique des médicaments des 30 derniers jours d'un patient, toutes pharmacies, lisible par tout utilisateur interne. | Corrigé : utilisateurs de la caisse seulement, ventes de leurs pharmacies seulement. |
| S25 | Moyenne | Fidélité : une remise de récompense pouvait couvrir des médicaments (contrôle seulement dans la caisse). | Signalé : une remise plus grande que la part hors médicaments de la vente, ou un médicament offert, est une anomalie (D10 : pas de refus). |
| S26 | Faible | Tarif pro appliqué à un patient ou à un autre client, sans signalement. | Signalé comme anomalie. |
| S27 | Faible | Niveau de relance d'un client écrit à la main (relances arrêtées ou renvoyées) ; relevé de compte (toutes pharmacies) imprimable par un caissier. | Corrigé : niveau tenu par la tâche planifiée ; relevé réservé aux pharmaciens. |
| S28 | Faible | Anomalie et « à vérifier » d'une vente effaçables par le caissier. | Corrigé : écrits par le contrôle du serveur seulement. |
| S29 | Faible | Lots rappelés des autres pharmacies envoyés à chaque caisse ; recalcul du risque de péremption de toutes les pharmacies par n'importe quel pharmacien. | Corrigé : lots communs ou de la pharmacie ; recalcul limité aux pharmacies de l'utilisateur. |

Vérifié sans faille : tableau de bord (pharmacie demandée contrôlée, période et décalage bornés, SQL
paramétré, résumé hebdomadaire calculé avec les droits de chaque destinataire) ; vue SQL des prix fournisseurs
(aucune donnée de l'utilisateur dans la requête) ; champs réservés des comptages pour un caissier (lecture,
recherche, regroupement, export, rapport) ; code de validation (vérifié par le serveur, blocage après 5 essais) ;
réglages (administrateur seulement) ; tâches planifiées (non appelables) ; aucun `t-raw`, messages échappés.

## Risques résiduels (décisions du 05/12/2026)

| # | Gravité | Risque | Décision |
|---|---|---|---|
| R5 | Moyenne → **accepté (05/12/2026)** | **Comptage à l'aveugle** : un caissier lit le stock par les écrans et l'API natifs d'Odoo (quantités en stock, lots), pas seulement par la feuille. Le comptage reste à l'aveugle dans l'application, pas face à un caissier qui va chercher le chiffre. | Accepté : les écarts importants sont recomptés par une autre personne (bouton de recomptage). Retirer la lecture du stock natif aux caissiers obligerait à refaire le chargement des lots de la caisse. |
| R6 | Faible → **traité (05/12/2026)** | **Informations d'autres pharmacies** : rythme de vente d'une autre pharmacie (transfert suggéré, D44), prix et quantités achetés par toutes les pharmacies (D77), lignes des autres pharmacies d'un achat groupé (D76), prix d'achat d'une autre pharmacie repris sur un avoir. | Fait (ta décision : pas d'acceptation) : pharmacie suggérée choisie parmi celles de l'utilisateur ; prix fournisseurs calculés par pharmacie (ses achats, les tarifs qui valent pour elle) avec une règle par société ; lignes d'un achat groupé visibles par pharmacie ; avoir au coût de la pharmacie, sauf lot venu d'un achat groupé qui la concernait. Tests `test_r6_*`. |
| R7 | Faible → **accepté (05/12/2026)** | **Points de fidélité** calculés par la caisse et carte de points modifiable par un caissier (fonctionnement natif de `pos_loyalty`). Les remises sur médicaments sont signalées (S25), pas les points. | Accepté : points en trop repérables dans l'historique de la carte. Revu au lot 33 : points de la caisse plafonnés (S110), carte modifiée par les managers seulement (R17, 15/12/2026). |
| R8 | Faible → **traité (05/12/2026)** | Dette et retard des clients pros lisibles par les caissiers. | Fait : plus chargés dans la caisse ; la caisse demande au serveur si le crédit de la vente passe (`chantrea_situation_credit`), qui ne donne les montants qu'à un pharmacien ; champs réservés aux pharmaciens ; hors ligne, l'accord d'un pharmacien est demandé. Assoupli au lot 30 (12/12/2026, D134) : pour encaisser une dette, tout caissier voit les factures impayées du client pro choisi (numéro, pharmacie, échéance, reste, `chantrea_dettes_a_regler`, réservé aux utilisateurs de la caisse et aux caisses de leurs pharmacies) ; plafond et retard restent aux pharmaciens. |
| R9 | Faible → **traité (05/12/2026)** | Le responsable d'un écart de caisse était l'employé connecté (PIN de `pos_hr`, qui se partage ou se devine). | Fait : au-delà du seuil, l'employé qui clôture se nomme et tape son code de validation (tout employé peut en avoir un), vérifié par le serveur avec blocage après 5 essais ; responsable « confirmé par code » dans *Cash differences* ; sans code, l'écart est signalé « non confirmé ». Tests `test_r9_*`, tour de clôture. |
| R10 | Faible → **traité (05/12/2026)** | Un prix baissé ligne par ligne (au lieu d'une remise) n'était pas signalé (R2 du premier audit : la caisse fixe les prix). | Fait : une ligne vendue sous le prix du tarif de la vente est une anomalie signalée au pharmacien responsable (test `test_prix_baisse_a_la_main`). |

---

# Troisième audit — 05/12/2026 (lot 20, D101)

Résultat : 35 failles corrigées (S30 à S64) et 6 points vérifiés en plus corrigés (S65 à S70), chacun couvert par
un test (sauf S59, sérialisation de deux caisses, vérifiée par relecture) ; un risque résiduel, R11, traité au choix de l'utilisateur (06/12/2026) par un signalement.

Périmètre : ce qui a été ajouté depuis le second audit (lots 17 à 19) : `chantrea_pharmacie_tiers_payant`,
`chantrea_kh_declarations`, `chantrea_kh_caminv` (avec `chantrea_kh_facture`), `chantrea_pharmacie_distance`,
et leurs changements dans `chantrea_pharmacie_clients` et `chantrea_pharmacie_pos`.

## Méthode

Même modèle d'attaque qu'aux deux premiers audits (utilisateur connecté qui appelle n'importe quelle méthode
publique, ou envoie une vente fabriquée à `sync_from_ui`), plus un **attaquant extérieur sur Telegram** (n'importe
quel compte qui écrit au bot, avec des messages et des boutons fabriqués) et la **comptabilité** (comptable d'une
seule branche, facturière).

1. **Lecture du code**, en quatre relectures indépendantes (tiers payant, déclarations, CamInv, commandes à
   distance), vérifiée contre le source d'Odoo 19.
2. **Un test par attaque** : `tests/test_audit_lot20.py` de `chantrea_kh_caminv`, `chantrea_kh_declarations`,
   `chantrea_pharmacie_tiers_payant` et `chantrea_pharmacie_distance`.

La cause la plus fréquente reste celle du second audit (`readonly=True` ne protège que l'écran) : les nouveaux
modules n'avaient pas encore la protection des champs du serveur. Deux causes nouvelles : une **tâche planifiée**
qui tombe sur une donnée inattendue annule tout son passage et recommence chaque minute ; un **client web
générique** (déclarations, CamInv) ne sait rien des pharmacies, ses contrôles doivent tenir compte des branches.

## Constats

| # | Gravité | Constat | État |
|---|---|---|---|
| S30 | Moyenne | **CamInv** : une facture marquée « envoyée, acceptée » à la main, avec le lien du QR de vérification vers une fausse page (F1). | Corrigé : champs d'envoi écrits par le serveur seulement. |
| S31 | Moyenne | Facture envoyée à CamInv remise en brouillon (écriture de l'état) puis modifiée, ou annulée (F2). | Corrigé : jamais en brouillon ni annulée ; bouton d'Odoo masqué. |
| S32 | Faible | Facture fournisseur ou facture d'un patient sans TVA envoyée à CamInv (F3). | Corrigé : seules les factures concernées partent. |
| S33 | Faible | Un nom de client avec un caractère de contrôle faisait échouer tout l'envoi, à chaque passage (F4). | Corrigé : caractère retiré ; une facture impossible à convertir est « refusée », les autres partent. |
| S34 | Faible | Identifiant de document qui visait un autre chemin de l'API ; statut demandé par un simple lecteur (F5). | Corrigé : identifiant encodé ; statut réservé à qui peut envoyer, 50 factures à la fois. |
| S35 | Faible | Factures d'un client détournées vers la boîte CamInv d'un tiers (identifiant modifiable par tout gestionnaire de contacts) (F6). | Corrigé : réservé à la facturation, suivi des modifications. |
| S36 | Faible | Jetons CamInv envoyés à une autre adresse au renouvellement suivant (F7). | Corrigé : adresse en https, jetons oubliés quand elle change. |
| S37 | Moyenne | **Déclarations fiscales** : cases d'une déclaration validée réécrites (TVA à payer à zéro), effacées ou ajoutées (K1). | Corrigé : cases en lecture seule, écrites par le calcul. |
| S38 | Moyenne | Déclaration « validée » à la main, jamais calculée, au nom d'un autre ; déplacée vers une autre société (K2). | Corrigé : état, chiffres, validation et société écrits par les boutons. |
| S39 | Moyenne | Mois en cours (ou 2099) validé : taxes verrouillées pour toutes les pharmacies, sans écran pour reculer la date ; un comptable d'une seule branche verrouillait toute la société (K3). | Corrigé : mois terminé seulement ; validation réservée à qui a toutes les branches ; la remise en brouillon de la dernière déclaration rouvre le mois. |
| S40 | Moyenne | Comptable d'une branche : annexe des autres branches, livres et détail de toutes (K4, K7). | Corrigé : calcul, validation, impression, livres, détail réservés à qui a toutes les branches ; annexe visible branche par branche. |
| S41 | Faible | Nom de client « =HYPERLINK(…) » devenu formule dans les livres Excel du comptable (K5). | Corrigé : textes écrits comme du texte. |
| S42 | Moyenne | Taux USD/KHR d'une facture validée changé par la facturation (riels de la TVA faussés) (K6). | Corrigé : figé une fois validée. |
| S43 | Faible | Acompte, crédit reporté ou autres taxes négatifs, taux d'acompte au-delà de 100 % (K8). | Corrigé : contrainte. |
| S44 | **Élevée** | **Commandes à distance** : un caissier rattachait sa commande à la **conversation Telegram d'un autre patient** : le bot envoyait son texte (hameçonnage) à tout patient, et les messages et photos d'ordonnance du patient arrivaient dans la commande de l'attaquant (D1). | Corrigé : conversation et canal écrits par le bot seulement ; la commande ouverte du bot est une commande Telegram du patient de la conversation. |
| S45 | Moyenne | Ordonnance « vérifiée », paiement « reçu », état, lignes et montants écrits à la main par un caissier ; lignes changées après « prête » (D2). | Corrigé : champs écrits par les étapes ; lignes en lecture seule ; pharmacie et patient figés après la préparation, remise, zone et frais après « prête » ; zone de la pharmacie de la commande. |
| S46 | Moyenne | Une commande sans moyen KHQR (ou prête sans date) faisait tomber la tâche de chaque minute : messages Telegram rejoués, rien enregistré, pour toutes les pharmacies (D3). | Corrigé : chaque commande et chaque message à part ; décalage Telegram enregistré et validé message par message. |
| S47 | Moyenne | QR KHQR d'une commande annulée (et remboursée) repris sur une vente au comptoir : paiement « vérifié par Bakong », espèces gardées (D4). | Corrigé : le QR d'une commande ne vaut que pour son ticket ; ailleurs, le paiement est signalé. |
| S48 | Faible | Commande « remise » par un ticket à un centime, un retour, ou un second ticket (D5). | Corrigé : jamais un retour, un ticket à zéro ni une commande déjà encaissée ; ticket plus petit que la préparation signalé. |
| S49 | Faible | « Posologie » d'une ligne qui changeait le prix sur le ticket du pharmacien (D6). | Corrigé : seules les valeurs de posologie passent (serveur et caisse). |
| S50 | Faible | Photo d'ordonnance d'un autre dossier détachée de son enregistrement en la mettant sur une commande (D7). | Corrigé : seulement ses propres pièces nouvelles. |
| S51 | Faible | Conversations Telegram de tous les patients lisibles et modifiables par un manager d'une seule pharmacie (D8). | Corrigé : règle par pharmacie ; seul « Bloquée » se change à la main. |
| S52 | Faible | Jeton du bot dans le journal à chaque panne réseau (D9). | Corrigé : retiré des messages. |
| S53 | Faible | Bouton fabriqué qui choisissait une pharmacie ou une zone archivée (D10). | Corrigé. |
| S54 | Moyenne | **Tiers payant** : vente antidatée (carte expirée, plafond d'une autre année) acceptée sans signalement (T1). | Corrigé : date hors de la session → carte vérifiée à la réception, signalée. |
| S55 | Moyenne | Vente en tiers payant rendue en espèces : l'organisme la payait quand même (T2). | Corrigé : retour signalé, prise en charge retenue jusqu'à sa vérification par un manager. |
| S56 | Moyenne | Plafond d'une carte relevé par un pharmacien ; carte supprimée et refaite pour remettre le compteur à zéro (T3). | Corrigé : plafond par un manager, jamais au-dessus de celui de l'organisme ; carte utilisée archivée, pas supprimée ; plafond suivi par patient et organisme. |
| S57 | Moyenne | Carte d'une vente changée avant la clôture : créance sur un autre organisme ou sur le patient (T4). | Corrigé : carte posée par la caisse seulement ; clôture selon la prise en charge ; créance introuvable signalée. |
| S58 | Faible | Échange à zéro (+100, −100) payé 80 par l'organisme et 80 sortis de la caisse (T5). | Corrigé : part jamais au-dessus de la vente, signalée. |
| S59 | Faible | Deux caisses, même carte, même instant : plafond annuel dépassé sans signalement (T7). | Corrigé : la carte est verrouillée, la seconde vente est rejouée et voit la première. |
| S60 | Faible | Prises en charge signalées facturées quand même au montant de la caisse (T6). | Corrigé : hors bordereau jusqu'à leur levée par un manager (bouton « Mark as checked »). |
| S61 | Faible | Photo des cartes et dépenses de santé de l'année de chaque patient lisibles par un caissier (T8). | Corrigé : réservées aux pharmaciens ; la caisse ne reçoit plus le reste du plafond. |
| S62 | Faible | Bordereau annulé sans libérer ses ventes, déplacé, ou envoyé à un autre organisme (T9). | Corrigé : écrit par ses boutons. |
| S63 | Faible | Organisme partagé (adresse, compte, taux) modifié par un manager d'une seule pharmacie (T10). | Corrigé : manager de toutes les pharmacies ; les notes restent libres. |
| S64 | Faible | Déclarations : action « détail » refusée quand une branche est archivée. | Corrigé : sociétés actives de l'utilisateur. |
| S65 | Faible | Refus d'une créance en partie payée : le patient se voyait réclamer toute la part. | Corrigé : seulement le reste dû. |
| S66 | Moyenne | Vente en tiers payant et à crédit, facturation « par vente » : facture au patient qui réclamait aussi la part de l'organisme. | Corrigé : jamais facturée au patient ; sa part à crédit reste une créance sur lui. |
| S67 | Faible | Paiement du tiers sans patient ni carte : clôture de la session bloquée. | Corrigé : refusé à la réception (la caisse ne peut pas le produire). |
| S68 | Faible | Plafond par vente contourné en coupant la vente en deux. | Signalé. |
| S69 | Faible | Fiche d'un employé (numéro professionnel) rattachée à une conversation de patient ; même numéro pour plusieurs patients. | Corrigé : jamais un utilisateur ni un employé ; numéro partagé signalé sur la commande. |
| S70 | Faible | 30 messages par heure de 10 Mo : des gigaoctets par jour et par compte Telegram ; copie de la base qui relevait le même bot et répondait aux vrais patients. | Corrigé : 20 fichiers par jour et par conversation ; jeton retiré d'une copie neutralisée (`odoo neutralize`, `scripts/restauration.sh`). |

Vérifié sans faille : partage du contact Telegram (le sien seulement), discussions privées seulement, valeurs des
boutons contrôlées, taille des fichiers vérifiée trois fois, aucun HTML venu du patient, SQL paramétré (bot,
déclarations, formules sans `eval`), jeton du bot réservé aux administrateurs, KHQR d'une commande (montant ou
empreinte changés : Bakong compare, une vérification ne sert qu'une fois), prises en charge créées en sudo et
toujours recalculées par le serveur, assistant de refus (montant de la comptabilité, journal de la pharmacie),
renvoi d'une vente déjà payée (ignoré par Odoo), taux GDT et réglages (administrateurs).

## Risque résiduel (à trancher)

| # | Gravité | Risque | Proposition |
|---|---|---|---|
| R11 | Faible | Les **cartes de tiers payant** sont celles du patient, communes à toutes les pharmacies (D84) : un pharmacien de n'importe quelle pharmacie change le numéro ou les dates d'une carte dont une autre pharmacie se sert. Changements suivis dans l'historique de la carte. | **Traité (06/12/2026, choix de l'utilisateur : garder et signaler).** La carte reste modifiable dans toutes les pharmacies ; un changement du patient, de l'organisme, du numéro, de l'assuré principal ou des dates d'une carte dont une autre pharmacie s'est servie est noté sur la carte (bandeau), une activité va aux managers de ces pharmacies, et la vente suivante avec la carte passe « à vérifier » (test `test_r11_carte_changee_par_une_autre_pharmacie`). |

# Quatrième audit — 12/12/2026 (lot 31, D132)

Résultat : 29 failles corrigées (S71 à S99), chacune couverte par un test ; trois risques résiduels (R12 à R14),
tranchés par l'utilisateur le 12/12/2026 : R12 gardé et signalé, R13 gardé, R14 historisé.

Périmètre : ce que les lots 21 à 27 ont ajouté : `chantrea_pharmacie_equipes`, `chantrea_pharmacie_alertes`,
`chantrea_pharmacie_prix`, `chantrea_pharmacie_guides`, et leurs changements dans `chantrea_pharmacie_pos` (ventes à
vérifier, tickets abandonnés, caisse hors ligne), `chantrea_pharmacie_registres` (équilibrage des stocks),
`chantrea_pharmacie_achats` (« Transfer instead ») et `chantrea_pharmacie_tableau`.

## Méthode

Même modèle d'attaque qu'aux audits précédents : un utilisateur connecté qui appelle n'importe quelle méthode
publique (ou route), ou une caisse qui envoie une vente fabriquée ou rejouée à `sync_from_ui` ; plus les **données de
santé dans les alertes** poussées (courriel, Telegram) et la **borne de pointage** d'Odoo (routes publiques).

1. **Lecture du code** par Claude seul, en quatre relectures indépendantes (équilibrage et achats ; prix et
   alertes ; équipes et guides ; caisse et ventes à vérifier), vérifiée contre le source d'Odoo 19.
2. **Un test par attaque** : `tests/test_audit_lot31.py` de `chantrea_pharmacie_registres`,
   `chantrea_pharmacie_achats`, `chantrea_pharmacie_pos`, `chantrea_pharmacie_equipes`,
   `chantrea_pharmacie_alertes` et `chantrea_pharmacie_prix` (tests `test_sNN_…`).

Causes les plus fréquentes : des **champs gardés** (related stockés, liens, marques) encore écrivables à la main,
qu'un contrôle relisait ensuite comme une vérité ; des **règles d'accès vérifiées avant l'écriture seulement** (une
ligne « déplacée » vers une pharmacie qu'on n'a pas) ; un **secret faible réutilisé** (le PIN de la caisse, dont
chaque caisse reçoit l'empreinte SHA-1, servait aussi à la borne) ; et des **tâches planifiées** qu'une pharmacie en
échec arrêtait pour toutes.

## Constats

| # | Gravité | Constat | État |
|---|---|---|---|
| S71 | Haute | **Équilibrage** : les sociétés gardées sur une proposition (champs liés stockés) s'écrivaient : un manager de Phnom Penh seulement réécrivait la destination puis validait, et le stock d'une pharmacie qu'il n'a pas sortait (en sudo). Valeur, chaîne du froid, gains et transferts s'écrivaient aussi ; les lignes s'ajoutaient et se supprimaient. | Corrigé : écriture en liste blanche (motif de refus, quantité d'une ligne existante) ; validation et « peut décider » lisent les pharmacies elles-mêmes. |
| S72 | Moyenne | N'importe quel transfert (caissier, pharmacien) se rattachait à une proposition : annulé, la proposition passait « annulée » ; validé, « reçue » avec ses gains. | Corrigé : lien posé par le serveur seulement, reliquats rattachés par lui ; suivi des propositions validées ou reçues seulement. |
| S73 | Faible | Le lien était recopié avec le transfert : un retour comptait comme reçu. | Corrigé : jamais recopié. |
| S74 | Moyenne | R6 : un pharmacien d'une des deux pharmacies lisait le stock, les ventes par jour et le coût de l'autre sur les propositions. | Corrigé : propositions visibles de qui a les deux pharmacies ; le pharmacien qui demande un transfert ne voit que sa demande de prix réduite. |
| S75 | Faible | « Recompute » d'un manager de certaines pharmacies supprimait les propositions vers les autres sans les refaire. | Corrigé : calcul sur toutes les pharmacies ; seules les paires entièrement accessibles sont refaites. |
| S76 | Faible | Ligne sans lot : quantité sans plafond (sous la garde des 30 jours de la source) ; la validation ne revérifiait ni la liaison des pharmacies ni les stupéfiants. | Corrigé : quantité ≤ proposée ; liaison et stupéfiants revérifiés à la validation. |
| S77 | Faible | Le calcul de l'équilibrage tournait dans la tâche des péremptions : un échec annulait alertes et quarantaine de toutes les pharmacies. | Corrigé : point de reprise, échec journalisé. |
| S78 | Haute | **Caisse** : une vente fabriquée réutilisait l'ordonnance vérifiée d'une autre vente pour un stupéfiant (par identifiant ou par les correspondances d'uuid de la synchronisation, qui réécrivaient la vente de la délivrance) ; la délivrance d'une vente payée se détachait par un appel direct (registre des stupéfiants faussé). | Corrigé : délivrance d'une autre vente signalée ; correspondances limitées aux délivrances de la vente ; lien posé à la synchronisation d'une vente en brouillon seulement, jamais déplacé. |
| S79 | Moyenne | « Personne ne vérifie sa propre vente » contourné : vendeur, utilisateur, approbateur ou date réécrits avant la vérification. | Corrigé : figés hors brouillon ; les impliqués vus au contrôle sont gardés par le serveur (créateur compris). |
| S80 | Moyenne | **Tickets abandonnés** supprimés, démarqués, ou liste des lignes effacées d'une vente payée vidée. | Corrigé : figés ; ni le ticket ni ses lignes ne se suppriment hors du serveur. |
| S81 | Faible | Vente datée de 2099 : jamais « en retard », jamais dans le résumé des managers. | Corrigé : retard compté depuis la réception ; date à venir signalée. |
| S82 | Faible | Vente déjà vérifiée revérifiée (une conclusion « signalée » écrasée). | Corrigé : refusé. |
| S83 | Moyenne | Vente créée « payée » par un appel direct, ou passée de brouillon à payée : aucun contrôle. | Corrigé : refusé hors de la caisse ; payée par le bouton d'Odoo, contrôlée comme une vente de la caisse. |
| S84 | Haute | **Borne de pointage** : elle demandait le PIN de la caisse, dont chaque caisse reçoit l'empreinte SHA-1 non salée (pos_hr), retrouvée en moins d'une seconde : un caissier pointait le pharmacien et vendait des médicaments « en sa présence ». | Corrigé : la borne d'une pharmacie demande le code de validation (chiffré, jamais envoyé à la caisse), mêmes 5 essais. Guides et README mis à jour. |
| S85 | Moyenne | Un manager (droits de pointage d'Odoo) créait un pointage du pharmacien, ou en avançait l'arrivée. | Corrigé : seuls les pointages du serveur (borne, caisse) font un « présent » ; un pointage saisi ou corrigé à la main ne compte plus. Migration : pointages existants de la borne repris. |
| S86 | Moyenne | Pharmacien parti, la caisse envoyait une vente datée de sa présence : aucun écart. | Corrigé : vente reçue plus de 15 minutes après sa date, sans pharmacien présent à la réception, à confirmer. |
| S87 | Faible | Départ oublié fermé à l'arrivée suivante : jusqu'à 16 heures de plus au relevé. | Corrigé : fermé sans heures. |
| S88 | Faible | Créneau déplacé vers une pharmacie qu'on n'a pas. | Corrigé : refusé. |
| S89 | Faible | La caisse nommait n'importe quel employé « manager qui a autorisé » la vente sans pharmacien : il ne pouvait plus la vérifier. | Corrigé : seul un manager des pharmacies qui a la pharmacie est gardé. |
| S90 | Moyenne | Lignes du relevé des heures écrites à la main avant l'impression ou l'export (paie). | Corrigé : lecture seule ; toujours recalculées avant l'impression et l'export. |
| S91 | Moyenne | Le badge seul (route publique de la borne) pointait sans code ; le bouton de pointage d'Odoo pointait de n'importe où. | Corrigé : refusés aux employés d'une pharmacie. |
| S92 | Moyenne | **Alertes** : un manager d'une pharmacie déplaçait sa ligne de destinataire (avec son Telegram) vers une autre : il en recevait le résumé et les alertes. | Corrigé : refusé. |
| S93 | Moyenne | Un employé archivé, parti de la pharmacie ou non pharmacien recevait encore tout (sur son Telegram personnel). | Corrigé : destinataire revu à chaque envoi ; seul un pharmacien ou manager actif de la pharmacie s'inscrit. |
| S94 | Moyenne | Une pharmacie en échec annulait tout le passage : les messages Telegram déjà partis repartaient toutes les 15 minutes, aucun courriel ne partait. | Corrigé : point de reprise par pharmacie ; Telegram après l'enregistrement seulement. |
| S95 | Faible | En-tête du courriel dans la langue de la tâche, pas du destinataire. | Corrigé. |
| S96 | Faible | **Prix** : R6 : un pharmacien lisait le coût de référence (achats de toutes les pharmacies), le coefficient, la marge et la commande d'origine des propositions. | Corrigé : réservés aux managers. |
| S97 | Faible | Pas d'arrondi ou coefficient négatif, ou coût minuscule : prix proposé à 0 (refusé par la base), confirmation d'achat et tâche du soir bloquées. | Corrigé : négatifs refusés ; rien proposé à 0 ; une proposition impossible ne bloque pas l'achat. |
| S98 | Faible | **Étiquettes** : tout utilisateur effaçait la marque « à imprimer » de tout le catalogue sans rien imprimer ; un pharmacien imprimait les prix et le taux d'une autre pharmacie ; 10 millions d'étiquettes occupaient le serveur. | Corrigé : pharmaciens seulement, produits et pharmacie lisibles, 1 000 étiquettes au plus. |
| S99 | Faible | **« Transfer instead »** : deux demandes de prix (ou deux lignes) réclamaient le même surplus ; la validation aussitôt par un manager d'une seule des deux pharmacies échouait et annulait la demande. | Corrigé : surplus déjà demandé déduit ; la proposition attend un manager des deux pharmacies. |

Vérifié sans faille : contrôleur des guides (PDF hors de `static/`, rôles et langues en liste blanche, chaque guide réservé à son groupe),
accord du manager « sans pharmacien » (jeton lié à la vente et au manager, jamais conservé), pointage à la caisse
(code de validation vérifié par le serveur, compteur d'essais), alertes sans donnée de santé (ni patient, ni
produit, ni prescripteur, ni motif), chat Telegram numérique, historique des prix écrit par le serveur seulement,
politique de prix réservée aux managers, tableau de bord (agrégats filtrés par les pharmacies de l'utilisateur,
SQL paramétré), migration du lot 25 (point de reprise par vente, 16 465 ventes reprises en 12 minutes sur la base de
charge).

## Risques résiduels (tranchés le 12/12/2026)

| # | Gravité | Risque | Décision |
|---|---|---|---|
| R12 | Faible | **Blocage volontaire** : 5 codes faux bloquent un employé 15 minutes, à la borne comme à la caisse. Un collègue malveillant bloque le pharmacien à l'ouverture (ses ventes passent alors « sans pharmacien », signalées). | **Traité (choix de l'utilisateur : garder et alerter).** Le blocage reste par employé. Au blocage, à la caisse comme à la borne, une alerte immédiate « Validation code blocked » (nom de l'employé, heure) part aux destinataires des alertes de sa pharmacie (`chantrea_pharmacie_alertes`), une par blocage ; un employé de la société mère (manager) n'en déclenche pas (test `test_r12_code_bloque_previent_la_pharmacie`). |
| R13 | Faible | **« It can send »** sur une demande de prix (D124) : le pharmacien de Phnom Penh voit qu'une pharmacie reliée peut lui envoyer N unités d'un produit (pas son stock ni ses ventes). C'est le service voulu, mais c'est une information de l'autre pharmacie (R6). | **Accepté (choix de l'utilisateur : garder).** La quantité reste affichée : c'est l'objet du lien entre deux pharmacies, choisi par un manager des deux. |
| R14 | Faible | **Prix hors historique** : les règles de liste de prix (remises par pharmacie) modifiables par les managers ne passent pas par l'historique des prix ; un produit ou une catégorie créés avec un coefficient échappent au contrôle « manager » (création réservée de toute façon aux droits d'Odoo sur les produits). | **Traité (choix de l'utilisateur : historiser).** *Sale prices › Pricelist rule history* garde chaque règle de liste de prix créée, modifiée, supprimée (avec la liste) et chaque liste archivée ou restaurée : liste, règle, avant, après, auteur ; écrit par l'application seulement, lu par les pharmaciens des sociétés de la liste. Un produit ou une catégorie créés avec un coefficient, un arrondi ou un prix manuel : par un manager seulement (test `test_r14_regles_de_liste_de_prix_historisees`). |

# Cinquième audit — 14/12/2026 (lot 33, D146, D147)

Résultat : 16 failles corrigées (S100 à S115), chacune couverte par un test ; trois risques résiduels (R15 à R17),
tranchés par l'utilisateur le 15/12/2026 : R15 et R16 gardés, R17 (qui revoit R7, accepté le 05/12/2026) traité :
cartes de fidélité modifiées à la main par les managers seulement.

Périmètre : ce que les lots 30 et 32 ont ajouté : `chantrea_pharmacie_banque` (relevés KHQR),
`chantrea_pharmacie_destockage`, les règlements de dettes de `chantrea_pharmacie_clients`, et leurs changements dans
`chantrea_pharmacie_pos`, `chantrea_pharmacie_fidelite`, `chantrea_pharmacie_prix` et `chantrea_pharmacie_tableau` ;
plus une relecture des constats S1 à S99 contre le code des lots 21 à 32 (D147).

## Méthode

Même modèle d'attaque qu'aux audits précédents : un utilisateur connecté qui appelle n'importe quelle méthode
publique par RPC, ou une caisse qui envoie une vente fabriquée ou rejouée à `sync_from_ui` ; plus le **fichier de la
banque** (CSV piégé ou retouché) et ce qu'un caissier peut faire **après** la synchronisation d'une vente.

1. **Lecture du code** par Claude seul, vérifiée contre le source d'Odoo 19 (droits donnés par Odoo aux utilisateurs
   de la caisse sur `pos.payment`, `pos.order.line`, `pos.pack.operation.lot` ; `pos_loyalty`).
2. **Un test par attaque** : `tests/test_audit_lot33.py` de `chantrea_pharmacie_pos`, `chantrea_pharmacie_banque`,
   `chantrea_pharmacie_destockage`, `chantrea_pharmacie_fidelite`, `chantrea_pharmacie_alertes` et
   `chantrea_pharmacie_prix` (tests `test_sNNN_…`), chacun vu en échec avant son correctif.
3. **Relecture des anciens constats** (D147) : S1 à S99 relus contre le code actuel ; S98 était contourné (S108), le
   résumé quotidien de S95 ne suivait pas le rôle du destinataire (S111) ; rien d'autre.

Cause la plus fréquente : ce qui est contrôlé **à la synchronisation** restait modifiable **après** elle, par les
droits qu'Odoo donne à la caisse (paiements, lignes, lots, client, points de fidélité).

## Constats

| # | Gravité | Constat | État |
|---|---|---|---|
| S100 | Haute | **Paiements d'une vente payée** : Odoo donne aux utilisateurs de la caisse tous les droits sur les paiements. Un caissier baissait ou supprimait un paiement en espèces (argent gardé, aucun écart à la clôture), réduisait un règlement de dette, ajoutait un paiement. | Corrigé : montant, moyen, vente, date, devise, espèces et riels d'un paiement figés hors brouillon ; ni création ni suppression hors de la caisse (synchronisation) ou du serveur. |
| S101 | Haute | **Lignes et lots d'une vente payée** : remise, prix, quantité, produit, lot d'une ligne payée réécrits après les contrôles (remise sans accord, lot d'un stupéfiant changé, ligne supprimée). | Corrigé : figés hors brouillon, comme les paiements ; « faites un remboursement ». |
| S102 | Moyenne | **Relevé d'une autre pharmacie** : les boutons écrivent avec les droits du système ; un manager de Phnom Penh remettait en brouillon, réimportait ou rapprochait le relevé de Siem Reap, qu'il ne voit pas. | Corrigé : droits d'écriture vérifiés sur le relevé avant chaque bouton. |
| S103 | Moyenne | **Format de banque partagé** : un manager de Phnom Penh élargissait la tolérance d'un format servant aussi à Siem Reap (plusieurs jours) : un paiement absent trouvait toujours une ligne du même montant. | Corrigé : un format servant aux relevés de pharmacies qu'on ne gère pas ne se modifie ni ne se supprime ; tolérance d'un jour au plus. |
| S104 | Faible | **Montants non finis** dans le fichier (`nan`, `inf`, `1e400`) : import en erreur technique, ou ligne qui s'apparie à n'importe quel montant. | Corrigé : montant fini et inférieur à 10¹² exigé, sinon le fichier est refusé avec le numéro de la ligne. |
| S105 | Moyenne | **Fichier remplacé sans trace** : un relevé remis en brouillon recevait un fichier retouché (paiement absent ajouté) ; le premier disparaissait. | Corrigé : chaque fichier importé reste joint à l'historique du relevé avec son empreinte SHA-256. |
| S106 | Moyenne | **Ligne de plusieurs lots en déstockage** : la remise d'un lot couvrait toute la quantité de la ligne, lots normaux compris. | Corrigé : une ligne n'est en déstockage que pour un seul lot ; sinon l'écart est signalé. |
| S107 | Faible | **Vente antidatée** : une vente datée d'avant la fin d'une remise de déstockage, mais reçue bien après, passait sans écart (date reculée pour profiter d'une remise arrêtée). | Corrigé : vente reçue plus de 15 minutes après sa date et après la fin de la remise, signalée (« vérifiez qu'elle a été faite hors ligne »). |
| S108 | Faible | **Quantités négatives** (contournement de S98) : pastilles de déstockage et étiquettes de rayon acceptaient des quantités négatives, qui compensaient une quantité énorme sous le plafond de 1 000. | Corrigé : quantités ramenées à zéro au moins avant le plafond, dans les deux rapports. |
| S109 | Faible | **Prix réduit nul ou négatif** écrit par un manager sur un déstockage : lot vendu gratuitement. | Corrigé : refusé. |
| S110 | Haute | **Points de fidélité** (partie de R7, accepté le 05/12/2026) : `pos_loyalty` ajoute aux cartes les points que la caisse annonce (appel RPC après la vente). Un caissier créditait 100 000 points à la carte d'un ami (puis des récompenses gratuites), sur une vente de médicaments, plusieurs fois, ou les points de la vente d'un autre client ; rien ne le montrait comme une vente à vérifier. | Corrigé pour la voie de la caisse : points plafonnés à ce que les règles du programme donnent sur les lignes qui comptent (hors médicaments et déstockage, D70), une seule fois par vente, sur la carte du client de la vente ; points retirés plafonnés au coût des récompenses et aux retours. L'autre partie de R7 (carte modifiable par un caissier) : R17. |
| S111 | Faible | **Résumé quotidien** construit avec l'utilisateur de la tâche planifiée : les points réservés aux managers (prix et déstockages à valider) ne suivaient pas le rôle du destinataire. | Corrigé : construit avec les droits et dans la langue de chaque destinataire ; texte des alertes immédiates lu par le serveur. |
| S112 | Moyenne | **Relevé importé supprimé** par un manager : fichiers, paiements absents et historique disparaissaient. | Corrigé : seul un relevé jamais importé se supprime. |
| S113 | Faible | **Explication sans trace** : un manager expliquait un paiement KHQR absent (« payé autrement ») ; l'écart disparaissait sans que l'on sache qui l'avait expliqué. | Corrigé : chaque explication (paiement absent, ligne bancaire seule) est notée dans l'historique du relevé, avec son auteur, avant et après. |
| S114 | Moyenne | **Client, session et montants d'une vente payée** : un caissier passait une vente à crédit (sa dette) ou un règlement à un autre client, ou une vente dans la session d'une autre caisse (écart de caisse déplacé), ou changeait ses montants. | Corrigé : session, montants, liste de prix et position fiscale figés hors brouillon ; le client peut être ajouté à une vente qui n'en a pas (pour la facturer), pas changé. |
| S115 | Faible | **Formules dans le fichier de la banque** : libellé et référence (texte d'un tiers) exportés vers Excel par Odoo ; « =HYPERLINK(…) » devenait une formule. | Corrigé : un texte qui commence par `=`, `+`, `-`, `@` est gardé en texte (apostrophe en tête). Taille (5 Mo, 20 000 lignes) et encodage (remplacement des caractères illisibles) déjà bornés. |

Vérifié sans faille : règlements de dettes (D134 : dettes lues par le caissier de la pharmacie seulement, montant
réparti par le serveur, règlement rejoué ignoré par Odoo, champs du règlement figés), réimport d'un relevé (paiements
déjà retrouvés sur un autre relevé exclus), moyens KHQR d'une autre pharmacie (Odoo refuse un moyen d'une autre
société), coût et prix plancher du déstockage (managers seulement), valeur sauvée de la péremption (calculée avec le
coût, lisible de toute façon par les utilisateurs internes), remise de déstockage revérifiée par le serveur (jamais
prise de la caisse), pastilles (pharmaciens, déstockages lisibles en cours seulement). Trouvé par la base de charge
(D148, pas une faille) : plusieurs paliers suivants validés d'un coup violaient l'index « une remise en cours par
lot » ; corrigé (test `test_paliers_suivants_valides_ensemble`).

## Risques résiduels (à trancher)

| # | Gravité | Risque | Proposition |
|---|---|---|---|
| R15 | Faible | **15 minutes de tolérance** (S107, comme S86) : une vente datée jusqu'à 15 minutes avant la fin d'une remise de déstockage, reçue juste après, passe sans écart. Sans tolérance, chaque vente faite pendant une coupure réseau de quelques secondes serait signalée. | **Gardé (choix de l'utilisateur).** 15 minutes, comme pour les ventes sans pharmacien (S86). |
| R16 | Faible | **Client choisi à la caisse** : le caissier choisit le client de la vente ; il peut mettre un ami comme client de l'achat d'un autre, qui reçoit alors les points (au plus ce que la vente rapporte, S110). C'est le fonctionnement de toute caisse. | **Gardé (choix de l'utilisateur)**, sans alerte. |
| R17 | Moyenne | **R7 revu** : la carte de fidélité reste modifiable par un caissier (droits natifs de `pos_loyalty` : écriture des points, assistant « Update balance ») ; S110 ne ferme que la voie de la caisse. Un caissier peut donc encore se créditer des points à la main, visibles seulement dans l'historique de la carte. | **Traité (choix de l'utilisateur : managers seulement).** Hors de la vente, dont les points sont plafonnés (S110), seuls un manager des pharmacies ou le serveur changent les points, le titulaire, le programme, le code, l'échéance d'une carte, en créent une avec des points, ou utilisent « Update balance » ; l'historique des cartes ne s'écrit plus qu'ainsi (un caissier ne le réécrit ni ne l'efface). Chaque changement de points à la main est noté dans l'historique avec son auteur (« Changed by hand by … ») ; l'assistant garde sa ligne avec le motif saisi. Le caissier garde la lecture et la vente (test `test_r17_carte_modifiee_par_un_manager_seulement`). |

# Sixième audit — 15/12/2026 (lot 36, D153, D154)

Résultat : 9 failles corrigées (S116 à S124), chacune couverte par un test ; deux risques résiduels (R18, R19)
soumis à l'utilisateur.

Périmètre : ce que le lot 34 a ajouté :
- l'âge, la grossesse et l'allaitement du patient, et le contrôle du conseil refait par le serveur
  (`chantrea_pharmacie_pos`) ;
- l'accord d'un pharmacien pour un médicament contre-indiqué ;
- le stock mis de côté pour les commandes à distance prêtes (`chantrea_pharmacie_pos`, `chantrea_pharmacie_distance`)
  et ce qui le déduit : couverture, risque de péremption, équilibrage, déstockage ;
- le lien du bot Telegram des pharmacies (`chantrea_pharmacie_alertes`).

S'y ajoute une relecture des constats S1 à S115 contre le code du lot 34 (D154).

## Méthode

Même modèle d'attaque qu'aux audits précédents : un utilisateur connecté de n'importe quel rôle qui appelle
n'importe quelle méthode publique par RPC, ou une caisse qui envoie une vente fabriquée à `sync_from_ui`. S'y ajoute
**quiconque écrit au bot** depuis n'importe quel compte Telegram.

1. **Lecture du code** par Claude seul, vérifiée contre le source d'Odoo 19. Un point s'y est vérifié : un assistant
   (`TransientModel`) n'est réservé à son auteur par aucune règle implicite.
2. **Un test par attaque** : `tests/test_audit_lot36.py` de `chantrea_pharmacie_pos`, `chantrea_pharmacie_distance`
   et `chantrea_pharmacie_alertes` (tests `test_sNNN_…`), chacun vu en échec avant son correctif.
3. **Relecture des anciens constats** (D154) : S1 à S115 relus contre le code du lot 34. Quatre ont été rouverts
   par le lot 34 :
   - S24 (données de santé réservées à la caisse) : contourné par le nouveau champ de la caisse (S116) ;
   - S45 (lignes revérifiées à « prête ») : la quantité, sans plafond, sert maintenant au stock mis de côté (S119) ;
   - S92 et S93 (destinataires des alertes) : le chat Telegram suit désormais le compte, plus la ligne (S118, S124).

   Rien d'autre.

Cause la plus fréquente : une donnée qui sert maintenant à **autre chose** qu'avant le lot 34. La quantité préparée
déduit désormais le stock. Le chat Telegram est désormais celui du compte. Le lien est désormais gardé dans un
assistant lisible par tous.

## Constats

| # | Gravité | Constat | État |
|---|---|---|---|
| S116 | Moyenne | **Âge, grossesse, allaitement lisibles par tout utilisateur interne** : le champ envoyé à la caisse n'avait pas de groupe. Un comptable ou un employé sans caisse lisait par RPC qui est enceinte ou allaite, parmi les patients qui ont donné leur consentement (S24 contourné). | Corrigé : lisible par les utilisateurs de la caisse seulement, comme l'historique des médicaments. |
| S117 | Haute | **Lien Telegram d'un autre** : Odoo 19 ne réserve pas un assistant à son auteur. N'importe quel pharmacien, de n'importe quelle pharmacie, lisait par RPC les liens encore valables des autres. Il y avait ceux qu'ils avaient demandés et ceux préparés pour eux par un manager. Il ouvrait le lien sur son téléphone et recevait leurs alertes, y compris celles d'un manager de toutes les pharmacies. Il pouvait aussi réécrire un lien montré à la personne. | Corrigé : chacun ne lit que les liens qu'il a demandés ; l'assistant est écrit par le serveur seulement. |
| S118 | Moyenne | **Lien préparé pour les alertes d'une autre pharmacie** : depuis le lot 34, le chat est celui du compte et reçoit les alertes de toutes ses lignes. Un manager de Phnom Penh préparait le lien d'une pharmacienne aussi destinataire à Siem Reap, l'ouvrait sur son propre téléphone et recevait les alertes de Siem Reap, qu'il ne gère pas. La personne n'était avertie qu'après coup. | Corrigé : un manager ne prépare le lien que d'une personne dont il gère toutes les lignes de destinataire ; sinon elle le fait depuis ses préférences. |
| S119 | Moyenne | **Stock mis de côté sans plafond** : « prête » acceptait n'importe quelle quantité. Un caissier mettait de côté un milliard d'unités d'un lot. Le lot disparaissait de toutes les caisses de la pharmacie, du risque de péremption, de l'équilibrage et du déstockage, et la couverture devenait négative. | Corrigé : plafonné au stock du lot dans la pharmacie, moins ce qui est déjà mis de côté pour d'autres commandes. Une ligne sans lot ne met rien de côté. |
| S120 | Faible | **Commande prête supprimée** par un manager : son stock mis de côté restait pour toujours. Le lot était retiré des caisses sans commande à retrouver. | Corrigé : libéré à la suppression. |
| S121 | Faible | **Grossesse raccourcie à la caisse** : un caissier remplaçait le terme connu par aujourd'hui. La tâche l'effaçait le lendemain, et le médicament contre-indiqué passait ensuite sans accord ni écart. | Corrigé : un terme encore à venir ne se change que sur la fiche, comme une date de naissance connue ; l'allaitement ne se raccourcit pas à la caisse. |
| S122 | Faible | **Accord d'un non-pharmacien** : quand le serveur ne vérifie pas les codes (réglage « non »), la caisse nommait n'importe quel employé, même le caissier lui-même ou un employé d'une autre pharmacie. Cela valait accord pour un médicament contre-indiqué. | Corrigé : il faut un pharmacien de la pharmacie (ou de sa société mère), comme pour les délivrances et les remises. |
| S123 | Faible | **Consentement retiré** : âge, grossesse et allaitement restaient sur la fiche, alors que les allergies devaient être effacées d'abord. | Corrigé : même règle, le consentement ne se retire qu'une fois ces données effacées. |
| S124 | Faible | **/stop sans effet sur un chat saisi à la main** avant le lot 34 : ce chat recevait toujours les alertes, et seul l'administrateur pouvait l'effacer (champ réservé). | Corrigé : /stop arrête aussi ce chat. |

Vérifié sans faille :
- **Accord pour un contre-indiqué** :
  - jeton signé dans sa propre portée, lié à la vente (uuid) et à la liste des médicaments approuvés ;
  - jeton jamais pris de la saisie, approbateur et liste figés une fois la vente payée ;
  - l'approbateur ne vérifie pas la vente.
- **Contrôles confirmés** d'une ligne payée : figés.
- **Réponses de la caisse** :
  - enregistrées seulement avec le consentement, auteur noté dans l'historique de la fiche ;
  - date de naissance connue jamais remplacée, dates bornées.
- **Stock mis de côté** :
  - jamais écrit par un utilisateur, lu dans ses sociétés seulement ;
  - remplacé, pas ajouté, à une nouvelle préparation ;
  - libéré à la vente et à l'annulation ;
  - une vente qui en prend est signalée et la commande avertie.
- **Lien Telegram** :
  - code de 24 octets aléatoires, gardé haché, valable 15 minutes, à usage unique ;
  - chats privés seulement, codes faux comptés comme les messages des patients (30 par heure) ;
  - un patient qui écrit « /start » n'est jamais lié au personnel ;
  - compte archivé jamais lié ;
  - chat jamais lu ni saisi à la main ;
  - destinataire revu à chaque envoi (S93).
- **Patient ajouté après coup** à une vente payée (S114 le permet pour facturer) : les contrôles du conseil ne sont
  pas refaits. Un caissier qui n'en met pas obtient le même résultat. Les contrôles servent à la vente faite au
  patient présent.

## Risques résiduels (à trancher)

| # | Gravité | Risque | Proposition |
|---|---|---|---|
| R18 | Faible | **Réponses de la caisse crues** (D149) : quand la fiche ne la connaît pas, le caissier enregistre la date de naissance que donne le patient, ou une grossesse ou un allaitement. Une date de naissance fausse (un enfant déclaré adulte) fait ensuite passer sans écart les médicaments à âge minimum, à chaque vente. Le changement est noté dans l'historique de la fiche avec son auteur. | Garder (c'est la réponse du patient au comptoir, tracée). Autre choix : la réponse de la caisse vaut pour la vente, et elle n'est gardée sur la fiche qu'une fois confirmée par un pharmacien. |
| R19 | Faible | **Lot entier mis de côté** : plafonnée au stock (S119), une vraie commande prête peut encore mettre de côté tout un lot qui va périmer. Il sort du risque de péremption et du déstockage tant que la commande est prête. Elle est relancée après N jours, puis proposée à l'annulation après M jours (D100). | Garder (commande visible, relancée, montant demandé au patient). Autre choix : la réserve d'une commande pour laquelle l'annulation est proposée ne se déduit plus du risque ni du déstockage. |
