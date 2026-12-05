{
    "name": "Chantrea – Déclarations fiscales cambodgiennes",
    "summary": "T7001 mensuelle (TVA, acompte) et WT003 pour la société et ses branches, en riels au taux GDT, "
               "livres des achats et des ventes en Excel",
    "version": "19.0.1.0.0",
    "category": "Accounting/Localizations",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_kh_facture", "l10n_kh"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "report/declaration.xml",
        "views/declaration_views.xml",
        "views/res_config_settings_views.xml",
    ],
    "installable": True,
}
