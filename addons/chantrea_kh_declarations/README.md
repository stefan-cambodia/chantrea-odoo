# chantrea_kh_declarations — déclarations fiscales cambodgiennes (lot 18)

Module cambodgien générique (rien de propre aux pharmacies) : déclarations mensuelles **T7001** (TVA, acompte sur
l'impôt sur le bénéfice, autres taxes) et **WT003** (retenues à la source) de la société et de toutes ses branches,
livres des achats et des ventes en Excel. Dépend de `chantrea_kh_facture` et `l10n_kh` ; aucune dépendance nouvelle
(`xlsxwriter` est fourni avec Odoo). Installé par le profil pharmacie (`scripts/modules_pharmacie.txt`).

Menu *Invoicing › Reporting › Tax returns (Cambodia)*, réservé aux administrateurs de la facturation
(`account.group_account_manager` ; lecture : `account.group_account_readonly`).

## Calcul (D88, D89)

Odoo Community fournit les définitions des formulaires T7001 et WT003 de `l10n_kh` (`account.report`) mais pas leur
calcul. `models/formulaire.py` les évalue d'après les **écritures validées du mois** :

- cases « étiquettes de taxes » : somme des soldes des lignes portant l'étiquette (`T7 01 12`, `WT 003 R 01 B`…),
  signe inversé si la formule commence par « - » ;
- cases calculées : formules de `l10n_kh` (`if_above(KHR(0))` compris) ;
- cases saisies : autres taxes, acompte, crédit du mois précédent (champs de la déclaration).

Les cases ne sont pas recopiées : une mise à jour de `l10n_kh` s'applique d'elle-même.

- **Une déclaration pour la société** : la société mère et toutes ses branches ; annexe par société (onglet
  *Branches*, PDF).
- **Ventes classées selon l'acheteur** : client (ou sa société) avec numéro de TVA = assujetti, sinon non assujetti
  — patients, ventes de caisse sans client —, quelle que soit l'étiquette de la taxe utilisée.
- **Riels** : chaque écriture est convertie au taux du document s'il en a un (facture : `chantrea_taux_khr`), sinon
  au taux GDT de sa date ; arrondi au riel par écriture. Une date sans taux bloque le calcul (aucun taux inventé).
  Les factures fournisseur sont passées par Odoo au dernier jour du mois : taux de ce jour.
- Loupe d'une case : les lignes d'écriture qui la composent (même requête que le calcul).

## Acompte sur l'impôt sur le bénéfice (D90)

Proposé = taux des réglages (*Invoicing › Configuration › Settings › Taxes*, **1 % par défaut, à confirmer par le
comptable**) × chiffre d'affaires hors TVA du mois (comptes de produits). Modifiable avant validation ; le crédit
du mois précédent est repris de la déclaration validée du mois précédent (case « Credit Forward »).

## Validation

*Validate* (mois terminé seulement) recalcule sur les écritures du moment, fige la déclaration et pose la date de
verrouillage fiscale (`tax_lock_date`) de la société mère à la fin du mois — elle vaut pour les branches : Odoo
reporte alors une nouvelle facture avec taxes sur la période suivante. *Reset to draft* rouvre la déclaration ; si
c'est la dernière validée, le verrouillage revient à la fin de la déclaration validée précédente (Odoo Community n'a
pas d'écran pour reculer cette date).

Droits (audit du lot 20) : préparer, calculer, valider, imprimer, sortir les livres et ouvrir le détail d'une case
sont réservés aux administrateurs de la comptabilité qui ont la société **et toutes ses branches** ; la déclaration se
voit quand la société mère est cochée, et une ligne d'annexe seulement quand sa branche l'est aussi. État, chiffres et
validation ne s'écrivent que par les boutons ; les cases sont en lecture seule. Le taux USD/KHR d'une pièce validée
ne se modifie plus (`chantrea_kh_facture`).
PDF khmer / anglais (libellés khmers de `l10n_kh`), montants en riels.

## Livres des achats et des ventes (D91)

Bouton *Purchase and sales books* (T7001) : classeur Excel, feuilles *Purchases* et *Sales*, une ligne par écriture
et catégorie de la T7001 (factures une par une, ventes de caisse par session), hors taxe / TVA / total en dollars et
en riels avec le taux. Colonnes à ajuster au modèle que le client dépose en ligne (non publié).

## Limites

- Le crédit de TVA du mois précédent n'est pas reporté dans la T7001 : le formulaire de `l10n_kh` ne le prévoit
  pas (case « Credit forward » calculée seulement) ; à reporter par le comptable lors du dépôt.
- WT003 : seulement les retenues passées avec les taxes de retenue de `l10n_kh` (étiquettes « WT 003 »).
- Aucune règle fiscale propre (exonérations, taux) : les taxes des produits restent l'affaire du comptable
  (contrôle des taxes des médicaments : *Pharmacies › Configuration › Medicines tax check*, D93).

## Tests

`tests/test_declarations.py` : cases et riels (taux de la facture prioritaire), classement selon l'acheteur, annexe,
détail d'une case, acompte et crédit reporté, validation et verrouillage, unicité, taux manquant, WT003, livres
Excel, droits.
