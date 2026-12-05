{
    "name": "Chantrea – Commandes à distance des pharmacies",
    "summary": "Pharmacies : commandes et photos d'ordonnance envoyées par Telegram ou saisies par le personnel, "
               "préparation à la caisse, paiement KHQR vérifié par Bakong, retrait, livraison ou coursier",
    "description": "Commandes à distance des pharmacies (lot 19). Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_pos"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_sequence.xml",
        "data/produit.xml",
        "data/ir_cron.xml",
        "views/commande_views.xml",
        "views/zone_views.xml",
        "views/conversation_views.xml",
        "views/res_config_settings_views.xml",
        "wizard/message_views.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_distance/static/src/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_distance/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
