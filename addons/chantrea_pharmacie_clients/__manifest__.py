{
    "name": "Chantrea – Clients pros des pharmacies",
    "summary": "Pharmacies : clients pros (cliniques, ONG, entreprises), ventes à crédit au compte client avec "
               "plafond et accord du pharmacien, tarif du client à la caisse, facturation par vente ou mensuelle, "
               "relevé de compte et relances",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Clients pros des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_pos", "mail"],
    "data": [
        "report/releve.xml",
        "report/rapport_cloture.xml",
        "data/mail_template.xml",
        "data/ir_cron.xml",
        "views/res_partner_views.xml",
        "views/pos_order_views.xml",
        "views/product_pricelist_views.xml",
        "views/res_config_settings_views.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_clients/static/src/js/**/*",
            "chantrea_pharmacie_clients/static/src/xml/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_clients/static/tests/tours/**/*",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
}
