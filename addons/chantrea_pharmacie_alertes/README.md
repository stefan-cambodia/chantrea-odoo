# chantrea_pharmacie_alertes — alertes poussées des pharmacies (lot 23, D116 à D118)

Prévenir les responsables sans qu'ils ouvrent Odoo.

## Destinataires (D116)

*Pharmacies › Alerts › Recipients* : pour chaque pharmacie, qui reçoit quoi — par courriel, et sur Telegram si le
numéro de chat de la personne avec le bot des commandes à distance (lot 19) est renseigné ; résumé quotidien et/ou
alertes immédiates. **Rien n'est envoyé à qui n'est pas listé.** Les messages partent dans la langue de chaque
destinataire. Réservé aux managers pour l'écriture ; le pharmacien lit.

Seul un pharmacien ou un manager actif qui a la pharmacie s'inscrit, et chaque destinataire est revu à chaque envoi :
un employé archivé, parti de la pharmacie ou qui n'est plus pharmacien ne reçoit plus rien (audit du lot 31). Une
pharmacie en échec n'empêche pas les autres ; les messages Telegram partent après l'enregistrement seulement (jamais
deux fois pour le même passage).

## Résumé quotidien (D117)

Une fois par jour et par pharmacie, à partir de l'heure réglée (8 h, fuseau de la société mère ; *Settings › Pharmacies
› Alerts*). Même contenu que les points d'attention du tableau de bord (lots périmés, rappels, ruptures, comptages à
approuver, stupéfiants pas comptés, écarts de caisse de la veille, caisse ouverte sans pharmacien…) plus les commandes
à distance pas encore remises. Sans rien à signaler : « Nothing to report today. » plutôt que le silence. La tâche
tourne toutes les 15 minutes : après une panne, le résumé part dès le retour. Il est construit avec les droits et
dans la langue de chaque destinataire : un pharmacien n'y voit pas les points réservés aux managers (audit du
lot 33, S111).

## Alertes immédiates (D118)

| Événement | Déclencheur |
|---|---|
| Délivrance sur dérogation | vente de caisse enregistrée |
| Stupéfiant ou psychotrope délivré | idem |
| Rappel de lot lancé | `chantrea.rappel.action_lancer` |
| Vente à vérifier après la synchronisation | `chantrea_a_verifier` (caisse restée hors ligne, code non vérifié…) |
| Médicaments vendus sans pharmacien pointé (lot 21) | **une alerte par période sans pharmacien**, pas une par vente : la période relevée (`chantrea.equipe.periode`) qui couvre la vente, ouverte tout de suite si le relevé (toutes les 15 minutes) n'est pas encore passé ; une vente reçue en retard hors de toute période compte pour sa journée. La vente n'a sa propre alerte « à vérifier » que si elle a un autre écart |
| Code de validation bloqué (audit du lot 31, R12) | 5 codes faux à la caisse ou à la borne bloquent l'employé 15 minutes : une alerte (nom, heure) par blocage, pour la pharmacie de l'employé ; un collègue qui bloque exprès le pharmacien se voit |

Une alerte par événement et par vente, une par période pour les ventes sans pharmacien (une caisse qui rejoue sa file ne prévient pas deux fois). Une tâche chaque
minute envoie tout ce qui attend, **groupé** : si rien n'est parti depuis la fenêtre réglée (5 minutes), tout part
aussitôt ; sinon cela attend la fin de la fenêtre. **Le message ne contient ni nom de patient ni détail de santé**
(numéro de vente ou de rappel seulement) : le détail reste dans Odoo, derrière les droits.

## Limites

- Le numéro de chat Telegram est saisi par un manager (le bot ne sait pas encore lier un compte Odoo).
- Pas de confirmation de lecture ni de relance si personne ne réagit.
- Échec d'envoi Telegram : journalisé, pas de nouvel essai.

## Démo

`CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --alertes` : le manager reçoit tout pour les deux
pharmacies, Sokha (pharmacien responsable) pour Phnom Penh ; alertes des trois derniers jours de l'historique (déjà
marquées envoyées), rappels actifs envoyés groupés dans la minute, résumé quotidien envoyé tout de suite (Mailpit de la
démo).

## Tests

`scripts/tests.sh --profil pharmacie --rapide` (`tests/test_alertes.py`).
