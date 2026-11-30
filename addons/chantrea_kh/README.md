# chantrea_kh — socle Cambodge

Socle commun à toutes les bases Odoo installées par Chantrea Systems au Cambodge (sa propre base et
celles de ses clients, dont les pharmacies). Il ne contient **rien de propre à Chantrea Systems** :
nom, logo, groupes et réglages de la société sont dans `chantrea_base`.

## Ce que fait le module

- Installation : riel actif sans décimales ; société principale en dollars, même si le plan comptable
  cambodgien (`l10n_kh`) impose le riel (`models/account_chart_template.py`, `hooks.py`) ; listes de
  prix créées en riels passées en dollars ; journal des ventes « INV » ; langues khmer, anglais,
  français, chinois simplifié et russe.
- Les 25 provinces du Cambodge (codes ISO 3166-2:KH, `data/res.country.state.csv`), absentes d'Odoo 19.
- Dates `jj/mm/aaaa` en anglais (`data/langues.xml`, réappliqué à chaque mise à jour).
- `outils_km.py` : chiffres, dates et heures en khmer, disponibles dans tous les rapports sous le nom `km`.
- `libelles_documents.py` : seconde langue des documents et du ticket de caisse (khmer + langue du client).
- `models/res_partner_bank.py` : QR codes KHQR conformes au SDK de la Banque nationale du Cambodge.
- `models/mail_alias_domain.py` : les courriels partent de `EMAIL_FROM` (`.env`).
- `data/parametres.xml` : le moteur PDF passe par l'adresse interne du réseau Docker.

## Configuration

Aucune. Les modules `chantrea_kh_facture` (factures, taux officiel) et `chantrea_caisse` (caisse en
dollars et en riels, KHQR) en dépendent.
