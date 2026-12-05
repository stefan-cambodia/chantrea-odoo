{
    "name": "Chantrea Systems – Caisse en dollars et en riels",
    "summary": "Point de vente en USD qui accepte les riels, rendu de monnaie en $ et ៛, KHQR",
    "version": "19.0.1.0.2",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_kh", "chantrea_kh_facture", "point_of_sale", "l10n_kh"],
    "data": [
        "security/ir.model.access.csv",
        "views/pos_config_views.xml",
        "views/pos_payment_method_views.xml",
        "views/pos_order_views.xml",
        "views/pos_session_views.xml",
        "report/rapport_cloture.xml",
        "views/pos_payment_views.xml",
        "data/ir_cron.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_caisse/static/src/js/**/*",
            "chantrea_caisse/static/src/xml/**/*",
            "chantrea_caisse/static/src/scss/**/*",
        ],
    },
    "installable": True,
}
