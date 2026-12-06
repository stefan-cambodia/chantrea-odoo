{
    "name": "Chantrea – Caisse de pharmacie",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Caisse des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "summary": "Caisse de pharmacie : ordonnances validées par le PIN d'un pharmacien, dérogations, "
               "lots FEFO et péremption, taux des riels par pharmacie, ticket khmer/anglais",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie", "chantrea_caisse", "pos_hr"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "views/res_config_settings_views.xml",
        "views/chantrea_pharmacie_views.xml",
        "views/res_partner_views.xml",
        "views/hr_employee_views.xml",
        "views/pos_order_views.xml",
        "data/ir_cron.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_pos/static/src/js/**/*",
            "chantrea_pharmacie_pos/static/src/xml/**/*",
            "chantrea_pharmacie_pos/static/src/scss/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_pos/static/tests/tours/**/*",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
}
