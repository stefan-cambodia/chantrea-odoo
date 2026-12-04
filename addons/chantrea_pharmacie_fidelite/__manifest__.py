{
    "name": "Chantrea – Fidélité des pharmacies",
    "summary": "Pharmacies : programmes de fidélité natifs (loyalty, pos_loyalty) hors médicaments — pas de points "
               "ni de remise sur les médicaments, pas de récompense en médicament, clients pros exclus",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Fidélité des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_clients", "pos_loyalty"],
    "data": [
        "views/loyalty_views.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_fidelite/static/src/js/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_fidelite/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
