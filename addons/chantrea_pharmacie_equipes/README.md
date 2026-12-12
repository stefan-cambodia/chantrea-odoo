# chantrea_pharmacie_equipes — équipes et pharmacien présent (lot 21)

Qui travaille quand dans chaque pharmacie, qui est là, et les médicaments qui demandent un pharmacien
bloqués à la caisse quand aucun n'est pointé. Dépend de `chantrea_pharmacie_tableau` et du module
**Présences** d'Odoo (`hr_attendance`, Community ; dépendance acceptée au lot 21). Le module *Planning*
d'Odoo est Enterprise : le planning est fait ici. Menu *Pharmacies › Staff*.

## Pointage (D103)

Deux façons de pointer, qui créent les pointages natifs d'Odoo (`hr.attendance`) :

- **borne de pointage** d'Odoo (*Staff › Attendance kiosk*, une tablette dans la pharmacie) : le **code de
  validation** de l'employé est toujours demandé dans une pharmacie (pas le PIN de la caisse, dont chaque caisse
  reçoit l'empreinte : audit du lot 31) ; 5 codes faux bloquent l'employé 15 minutes. Le badge seul et le bouton de
  pointage d'Odoo (barre du haut) sont refusés aux employés d'une pharmacie ; seuls les pointages de la borne et de
  la caisse font un « présent » (un pointage saisi ou corrigé à la main ne compte pas) ;
- **à la caisse** : bouton *Attendance* (dans *Actions*) ou proposition à la connexion d'un employé pas
  pointé ; code de validation de l'employé vérifié par le serveur (5 codes faux : 15 minutes de blocage). Hors
  ligne, pointer à la borne.

Un employé est *pointé* dans la pharmacie de sa société s'il a une arrivée sans départ commencée depuis moins
de 16 heures (un départ oublié ne le garde pas présent indéfiniment) ; l'arrivée suivante ferme l'ancien
pointage (mode *technical*, à corriger par un manager). Les managers des pharmacies corrigent les pointages
(*Staff › Attendances*, groupe *Attendances / Manage all attendances* donné par le module).

## Pharmacien présent (D104)

Médicaments *Pharmacist advice*, *Prescription only* et *Narcotic / psychotropic* : vendus seulement si un pharmacien de la
pharmacie est pointé. La caisse relit les présents au chargement, toutes les 5 minutes et avant d'ajouter un
tel médicament ; un bouton rouge *No pharmacist* s'affiche tant qu'aucun n'est pointé.

Sans pharmacien, un **manager des pharmacies** peut autoriser la vente : motif et son code de validation,
vérifié par le serveur (jeton lié à la vente). Un accord par vente. Le serveur reçoit la liste des managers
avec les présents (ils sont souvent rattachés à la société mère, donc absents des employés de la caisse).

À la réception de la vente, le serveur refait le contrôle à l'heure de la vente (celle de la caisse si elle est
dans la session, sinon l'heure de réception) : toute vente de ces médicaments sans pharmacien pointé est
**signalée** (*To check*, rappel au pharmacien responsable), avec le nom du manager et son motif, ou « sans
vérification du code » si le jeton manque ou ne correspond pas.

## Planning (D105)

*Staff › Shifts* (calendrier, liste) : un créneau = une pharmacie, un employé de cette pharmacie, un jour, de
… à … (heure locale de la pharmacie). Pas deux créneaux en même temps pour un employé.

- *Copy a week* (managers) : recopie une semaine sur une autre ; un créneau qui chevaucherait est sauté.
- *Pharmacist coverage* : heures d'ouverture (horaires de la fiche pharmacie, *Opening hours*) d'une semaine
  sans pharmacien prévu.
- Chaque jeudi, la tâche *Pharmacies: next week's opening hours without a pharmacist* envoie ces trous de la
  semaine suivante aux managers (activité sur la pharmacie).

Droits : managers créent et modifient ; tout le personnel lit le planning de sa pharmacie.

## Périodes sans pharmacien (D106)

Toutes les 15 minutes, la tâche *Pharmacies: tills open without a pharmacist* ouvre une période pour chaque
pharmacie dont une caisse est ouverte sans pharmacien pointé, et la ferme quand un pharmacien pointe ou que
la dernière caisse ferme. À l'ouverture d'une période : activité aux managers. *Staff › Periods without a
pharmacist* (pharmaciens et managers) ; le manager y écrit son explication, les dates restent celles du
serveur. Tableau de bord : « Open without a pharmacist checked in » (rouge) et le nombre de périodes des 7
derniers jours.

## Relevé des heures (D107)

*Staff › Hours statement* (managers) : pour un mois et une pharmacie, par employé, jours travaillés, heures
pointées, heures prévues, heures supplémentaires (calcul d'Odoo, réglages *Attendances*), retards (arrivée
plus de 10 minutes après le début du créneau) et minutes de retard, créneaux non travaillés, pointages sans
départ. *Print (PDF)* : une page par employé, khmer et anglais, détail jour par jour, à signer par l'employé
et le manager ; *Excel* : le tableau. Pas de calcul de paie (module *Payroll* d'Odoo : Enterprise).

## Démo, tests

- Démo : `CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --equipes` (horaires, planning du
  mois dernier et des deux semaines, pointages, Sokha pointé à Phnom Penh, personne à Siem Reap ; employé
  *Manager (DEMO)*, code 555555).
- Tests : `tests/test_equipes.py` (pointage, borne, accord, vente signalée, planning, couverture, périodes,
  relevé, droits), tour de caisse `ChantreaEquipes` (pointage à la caisse, accord du manager, vente),
  `node --test addons/chantrea_pharmacie_equipes/tests/` (règle de la caisse).
