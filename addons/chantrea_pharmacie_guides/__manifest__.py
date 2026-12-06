{
    "name": "Chantrea – Guides des pharmacies",
    "summary": "Pharmacies : guides utilisateur par rôle (caissier, pharmacien, manager, administrateur) en khmer et "
               "en anglais, avec une fiche d'une page par rôle ; menu Guides et lien dans la caisse",
    "description": "Guides utilisateur (lot 22, D108 à D111). Documentation : README.md du module et docs/pharmacy/guides/.",
    "version": "19.0.1.0.0",
    "category": "Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_pos"],
    "data": [
        "views/guides_templates.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_guides/static/src/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_guides/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
