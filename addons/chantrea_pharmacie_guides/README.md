# chantrea_pharmacie_guides — guides utilisateur des pharmacies (lot 22)

Guides en PDF pour chaque rôle, en khmer et en anglais, avec les écrans de l'interface dans la langue du guide
(D108 à D111). Dépend de `chantrea_pharmacie_pos`. Menu *Pharmacies › Guides* et lien *Cashier guide* dans le
menu ☰ de la caisse.

## Guides

| Rôle | Guide complet | Fiche d'une page |
|---|---|---|
| Caissier (*Assistant / Cashier*) | ouverture, vente, ordonnances, sans pharmacien, paiement en dollars et riels, clôture, hors ligne | les gestes de la journée et les règles qui bloquent |
| Pharmacien | accords à la caisse, tableau de bord, ventes à vérifier, patients, réceptions, couverture, péremptions, rappels, destructions, stupéfiants, comptages, commandes à distance, dépôts en banque, planning | la journée et la semaine du pharmacien |
| Manager des pharmacies | tableau de bord, analyses, caisse, achats, risque de péremption, équipes, vente sans pharmacien, tiers payant, clients pros, taux et déclarations | ce que seul le manager fait |
| Administrateur | ouverture d'une pharmacie, licences, employés et codes, utilisateurs et droits, médicaments, stock d'ouverture, caisses, réglages, langues, sécurité | la liste d'ouverture d'une pharmacie |

## Accès (D110)

- *Pharmacies › Guides* ouvre une page qui liste les guides **des rôles de l'utilisateur** : assistant → caissier ;
  pharmacien → caissier et pharmacien ; manager → tous sauf administrateur ; administrateur (*Settings*) → tous.
  La langue de l'utilisateur vient en premier (khmer si l'utilisateur est en khmer, anglais sinon), l'autre est
  proposée à côté.
- `/chantrea_pharmacie/guide/<rôle>[/fiche][?langue=km|en]` sert le PDF après avoir vérifié le rôle (403 sinon).
  Les PDF sont dans `guides/` et non dans `static/`, qu'Odoo sert sans connexion.
- Caisse : *Cashier guide* dans le menu ☰ (caché hors ligne) ouvre le guide du caissier dans un nouvel onglet.

## Fabrication (D109)

Sources HTML et feuille de style : `docs/pharmacy/guides/` (`en/`, `km/`). Les PDF sont commités ; on les refait
quand l'interface ou le texte change, sur la démo locale (`.env.pharmacie`) :

```bash
CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures   # captures (Playwright du poste) puis PDF
CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh               # PDF seuls (wkhtmltopdf de l'image Odoo)
```

Les captures (non commitées, `docs/pharmacy/guides/captures/`) sont prises par `scripts/lib/captures_guides.py`
avec les comptes de démo, dans la langue du guide. Le khmer est écrit par Claude : à faire relire par un
locuteur natif avant la remise au client (`docs/RELECTURE_KM.md`).

## Tests

`tests/test_guides.py` : les 16 PDF présents ; chaque rôle ouvre ses guides et pas les autres (403), sans
connexion → page de connexion ; langue de l'utilisateur ; page des guides ; menu visible par rôle ; tour de
caisse qui trouve le lien dans le menu ☰.

## Traductions

`i18n/fr.po`, `i18n/km.po`.
