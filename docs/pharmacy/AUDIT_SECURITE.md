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
| R1 | **Élevée** | **PIN des pharmaciens.** Pour fonctionner hors ligne, Odoo (`pos_hr`) envoie à chaque caisse l'empreinte SHA-1 du PIN de chaque employé. Un PIN de 4 chiffres se retrouve en moins d'une seconde depuis le navigateur de la caisse : un caissier peut valider une ordonnance ou une dérogation au nom d'un pharmacien (et se connecter à la caisse sous son nom). Le serveur ne peut pas vérifier un PIN saisi hors ligne. | À décider (proposé D43) : quand la caisse est en ligne, vérifier le PIN du pharmacien **sur le serveur** avec un secret propre qui n'est jamais envoyé à la caisse ; hors ligne, accepter mais marquer la délivrance « non vérifiée » (signalée au pharmacien responsable). En attendant : PIN de 6 chiffres au moins, changés régulièrement ; contrôle des délivrances signalées. |
| R2 | Moyenne | **Données envoyées par la caisse** (prix, quantités, délivrances) : Odoo leur fait confiance (fonctionnement natif). Le serveur ne refuse jamais une vente payée (D10) mais signale les écarts : médicament sur ordonnance sans délivrance, validateur non pharmacien, lot inconnu ou périmé. | Accepté (D10). Suivre les ventes « To check ». |
| R3 | Faible | Un pharmacien peut corriger une délivrance sans trace de l'ancienne valeur. | Option : suivi des modifications (historique) sur les délivrances. |
| R4 | Faible | Les allergies des patients et l'historique de leurs délivrances sont lisibles par les caissiers de la pharmacie (alerte d'allergie à la caisse, D31) ; notes de santé et consentement restent réservés aux pharmaciens. | Accepté (D31). |

Hors périmètre, à vérifier au déploiement (`docs/DEPLOIEMENT.md`) : HTTPS, double authentification,
gestionnaire de bases fermé, sauvegardes chiffrées, mots de passe.
