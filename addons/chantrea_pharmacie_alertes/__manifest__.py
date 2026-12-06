{
    "name": "Chantrea – Alertes des pharmacies",
    "summary": "Pharmacies : résumé quotidien et alertes immédiates (dérogation, stupéfiant, rappel de lot, "
               "anomalie de synchronisation) par courriel et Telegram aux responsables",
    "description": "Alertes poussées des pharmacies (lot 23). Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_tableau", "chantrea_pharmacie_equipes", "chantrea_pharmacie_distance"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "views/destinataire_views.xml",
        "views/alerte_views.xml",
        "views/res_config_settings_views.xml",
        "views/menus.xml",
        "data/ir_cron.xml",
    ],
    "installable": True,
}
