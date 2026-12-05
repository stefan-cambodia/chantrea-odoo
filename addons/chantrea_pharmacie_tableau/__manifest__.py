{
    "name": "Chantrea – Tableau de bord des pharmacies",
    "summary": "Pharmacies : tableau de bord du gérant (ventes, marge, panier moyen, démarque, écarts de caisse, "
               "stock, ruptures, péremptions, rappels) comparé à date égale, résumé hebdomadaire par courriel",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Tableau de bord des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_registres"],
    "data": [
        "security/ir.model.access.csv",
        "views/tableau_views.xml",
        "views/res_config_settings_views.xml",
        "views/courriel.xml",
        "data/ir_cron.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "chantrea_pharmacie_tableau/static/src/tableau/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_tableau/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
