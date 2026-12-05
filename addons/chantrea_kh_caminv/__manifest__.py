{
    "name": "Chantrea – Facture électronique CamInv",
    "summary": "Factures et avoirs aux clients assujettis envoyés à CamInv (UBL 2.1), statuts relevés, QR de "
               "vérification sur la facture ; inactif tant que la société n'a pas ses identifiants",
    "version": "19.0.1.0.0",
    "category": "Accounting/Localizations",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_kh_facture"],
    "external_dependencies": {"python": ["requests"]},
    "data": [
        "data/ir_cron.xml",
        "views/res_config_settings_views.xml",
        "views/account_move_views.xml",
        "report/facture_kh.xml",
    ],
    "installable": True,
}
