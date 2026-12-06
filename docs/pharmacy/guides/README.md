# Guides utilisateur des pharmacies (lot 22)

Sources des guides par rôle (D108 à D111) : un guide complet et une fiche d'une page par rôle, en anglais (`en/`)
et en khmer (`km/`), avec la feuille de style commune `guides.css`. Les PDF sont servis dans Odoo par le module
`chantrea_pharmacie_guides` (menu *Pharmacies › Guides*, lien dans le menu ☰ de la caisse).

| Fichier | Contenu |
|---|---|
| `caissier.html` | ouverture de la caisse, vente, ordonnances, sans pharmacien, paiement en dollars et riels, clôture, hors ligne, aide |
| `pharmacien.html` | connexion, journée, caisse, tableau de bord, ventes à vérifier, patients, réceptions, couverture, péremptions, rappels, destructions, stupéfiants, comptages, distance, banque, planning |
| `manager.html` | tableau de bord, analyses, caisse, achats, risque de péremption, équipes, vente sans pharmacien, tiers payant, clients pros, taux et déclarations |
| `administrateur.html` | ouverture d'une pharmacie, fiche, licences, employés et codes, utilisateurs, médicaments, stock d'ouverture, caisses, réglages, langues, sécurité |
| `fiche_<rôle>.html` | l'essentiel sur une page A4, à poser près de la caisse ou du bureau |

## Refaire les PDF

Sur la démo locale (`.env.pharmacie`, https://localhost:8444) :

```bash
CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures            # captures des 4 rôles (en et km), puis PDF
CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures caissier   # un rôle
GUIDES_LANGUES=km CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh --captures   # une langue
CHANTREA_ENV=.env.pharmacie scripts/guides_pharmacie.sh                       # PDF seuls
```

- Captures : `scripts/lib/captures_guides.py` (Playwright et Chrome du poste, outil de rédaction seulement) se
  connecte avec les comptes de démo (code de double authentification lu dans Mailpit), dans la langue du guide, et
  écrit `captures/<langue>/<nom>.jpg` (non commités). Il ouvre et ferme des caisses, fait des ventes de
  démonstration (RX-2041) et un pointage : à lancer sur la démo seulement.
- PDF : `wkhtmltopdf` de l'image Odoo (polices Noto, khmer compris), A4, 96 dpi (à 110 dpi, QtWebKit perd l'espace
  avant un mot en gras), numéro de page sauf sur les fiches. Sortie : `addons/chantrea_pharmacie_guides/guides/`.

## Écrire

- Un `<h2 class="chapitre">` par chapitre (nouvelle page), étapes en `<ol class="etapes">`, boutons en
  `<span class="bouton">`, chemins de menu en `<em>` ou `<span class="menu">`, encadrés `.attention` (règles qui
  bloquent) et `.astuce`, captures en `<figure>` (`class="petite"` pour une fenêtre seule).
- Les libellés cités sont ceux de l'écran **dans la langue du guide**. En khmer, les écrans d'Odoo sont traduits par
  `chantrea_pharmacie/i18n_clients/km.po` (lot 22) : citer la traduction de ce fichier (« ម៉ាស៊ីនគិតលុយ » pour la caisse,
  *Till* / *Register*), pas l'anglais.
- Le khmer est écrit par Claude : à faire relire par un locuteur natif avant la remise au client (D108).
- Après un changement de l'interface : refaire les captures du rôle, relire le texte, refaire les PDF, commiter
  sources et PDF ensemble.
