# chantrea_kh_caminv — facture électronique CamInv (lot 18)

Raccordement à **CamInv**, la plateforme de facture électronique du Cambodge (exploitée par la GDDE, ministère de
l'Économie et des Finances ; Prakas 075 du 22/01/2025). Module cambodgien générique, dépend de
`chantrea_kh_facture` ; aucune dépendance nouvelle (`requests`, `lxml`). **Inactif tant que la société n'a pas ses
identifiants** : rien n'est envoyé.

## Qui est concerné (au 05/12/2026)

- Obligatoire pour les factures aux ministères et institutions publiques (B2G), ministère de la Santé compris depuis
  novembre 2025 : une pharmacie qui facture un hôpital public.
- Volontaire entre entreprises (B2B) ; les ventes aux patients (B2C, tickets de caisse) ne sont pas concernées.

Le module envoie donc les **factures et avoirs clients dont le client a un numéro de TVA**, jamais les tickets de
caisse (D94).

## Mise en service

1. La société s'inscrit sur CamInv (CamDigiKey) et demande à la GDDE un accès pour son propre système (connexion
   directe) ou passe par un fournisseur agréé : la GDDE remet un *client ID* et un *client secret*, et l'adresse de
   l'API (test, puis production).
2. *Invoicing › Configuration › Settings › CamInv* (administrateur) : environnement, adresse de l'API (proposée :
   `https://api-sandbox.e-invoice.gov.kh` / `https://api.e-invoice.gov.kh`, **à confirmer par la GDDE**), identifiants.
3. **Connect to CamInv** : Odoo déclare son adresse de retour (`/chantrea_caminv/retour`) puis ouvre le portail
   CamInv, où la société autorise Odoo ; au retour, Odoo garde les jetons et l'identifiant de membre (KHUID…).
   Une valeur aléatoire à usage unique (15 min) empêche un retour forgé.

## Fonctionnement

- À la validation, une facture concernée passe **To send** ; toutes les 15 minutes, une tâche planifiée envoie les
  factures en attente (par lots de 20) puis relève les statuts (`/document/poll`, pas de webhook : le serveur n'a pas
  d'adresse publique). Bouton **Send to CamInv** pour envoyer tout de suite.
- Accepté : numéro de document CamInv, lien de vérification, XML en pièce jointe ; le **QR code du lien** est imprimé
  sous les totaux de la facture khmère. Refusé : message de CamInv sur la facture (bandeau, filtre
  *CamInv: to send or refused*), à corriger puis renvoyer.
- Statuts CamInv suivis : VALID, DELIVERED, ACKNOWLEDGED, IN_PROCESS, UNDER_QUERY, CONDITIONALLY_ACCEPTED,
  ACCEPTED, REJECTED, PAID (bouton **CamInv status**).
- Une facture envoyée ne se remet pas en brouillon : CamInv interdit de modifier ou supprimer ; on fait un **avoir**
  (CreditNote qui référence la facture et son numéro CamInv).
- Jeton d'accès de 15 minutes renouvelé seul ; **Disconnect** oublie les jetons.

## Format (UBL 2.1)

`models/ubl.py`, d'après la documentation de la GDDE (`developer.e-invoice.gov.kh`, miroir public
`doc-caminv.netlify.app`) : `Invoice` (388 facture de TVA, 380 facture commerciale) ou `CreditNote`, devise de la
facture avec `TaxExchangeRate` vers le riel au taux fixé sur la facture, parties (identifiant de membre, numéro de
TVA), TVA par taux (catégorie `S` ou `Z`, schéma `VAT`), totaux, lignes. Ordre des éléments du schéma UBL 2.1.

## Limites et points à confirmer avec la GDDE

- Jamais essayé contre le vrai CamInv (pas d'identifiants) : tests contre un faux serveur qui suit la documentation.
  Le premier essai se fera sur l'environnement de test avec les identifiants du client.
- Adresses de l'API, codes de catégorie de taxe (la documentation se contredit), contenu exact du QR, acheteur non
  membre de CamInv : à confirmer.
- Factures reçues des fournisseurs par CamInv : non importées (relevé limité aux documents envoyés).

## Tests

`tests/test_caminv.py` : inactif sans connexion, connexion et état anti-falsification, facture UBL (champs, ordre,
taux), jeton renouvelé, avoir qui référence la facture, refus puis renvoi, statuts relevés, pas de retour en
brouillon, QR sur la facture imprimée, déconnexion. `tests/test_audit_lot20.py` : une attaque par test (F1 à F7 :
champs d'envoi écrits par le serveur, facture envoyée jamais en brouillon, factures concernées seulement, facture
impossible à convertir qui n'arrête pas l'envoi, identifiant encodé, identifiant du client réservé à la
facturation, adresse en https).
