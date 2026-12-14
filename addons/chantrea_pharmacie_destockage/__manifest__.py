{
    "name": "Chantrea – Déstockage des lots bientôt périmés",
    "summary": "Pharmacies : remise proposée chaque nuit sur les lots qui périmeront avant d'être vendus et qu'aucun "
               "transfert ne sauve (médicaments libres, conseil et parapharmacie), validée par un manager, appliquée "
               "d'office par la caisse sur ce lot, pastilles « prix réduit », arrêt et quarantaine à 30 jours, "
               "péremption évitée au tableau de bord",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Déstockage des lots bientôt périmés. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_prix"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_sequence.xml",
        "report/pastilles.xml",
        "views/destockage_views.xml",
        "views/referentiels_views.xml",
        "views/res_config_settings_views.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_destockage/static/src/js/**/*",
            "chantrea_pharmacie_destockage/static/src/xml/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_destockage/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
