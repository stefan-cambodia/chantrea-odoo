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
- `traductions_odoo.py`, `models/traductions_odoo.py` : traductions des textes d'Odoo et de l'OCA qui manquent
  (Odoo n'a que 1 à 6 % de ses textes en khmer), sans toucher à leurs fichiers. Un module maison les fournit dans
  `i18n_clients/<langue>*.po` (format des .po d'Odoo) : textes du code (Python, JavaScript) complétés par
  `post_load`, textes de la base importés à l'installation du module, après chaque rechargement des traductions
  d'un module d'Odoo et après le plan comptable. Une traduction d'Odoo fausse est remplacée par la nôtre.
  Fournisseurs : `chantrea_portail` (espace client) et `chantrea_pharmacie` (écrans du personnel).
- `static/src/js/dates_khmeres.js` : Chrome sur ordinateur n'a pas les données de date khmères ; les écrans en
  khmer affichaient les mois « M12 » (ou en anglais). Dans ce cas seulement, `Intl.DateTimeFormat` et
  `Date.toLocale…String` sont enveloppés : noms khmers des mois et des jours (ceux de `outils_km.py`), ordre
  jour-mois-année, AM/PM. Back-office, site/portail et caisse ; tests Node `tests/dates_khmeres.test.mjs`.

## Configuration

Aucune. Les modules `chantrea_kh_facture` (factures, taux officiel) et `chantrea_caisse` (caisse en
dollars et en riels, KHQR) en dépendent.
