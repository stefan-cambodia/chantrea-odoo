{
    "name": "Chantrea – Registres des pharmacies",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Ordonnances, registre des stupéfiants, péremptions, transferts, réapprovisionnement, "
                   "réceptions, retours, destructions, rapports. "
                   "Documentation : README.md du module et docs/pharmacy/.",
    "summary": "Pharmacies : ordonnances et délivrances, journal des dérogations, registre des "
               "stupéfiants (PDF), alertes de péremption et quarantaine, transferts entre pharmacies, "
               "couverture du stock et réapprovisionnement, réceptions contrôlées, retours au fournisseur, "
               "procès-verbaux de destruction, comptages, rappels de lots, effets indésirables, rapports",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_pos", "stock_account"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "views/ordonnance_views.xml",
        "views/delivrance_views.xml",
        "views/registre_stupefiant_views.xml",
        "report/registre_stupefiants.xml",
        "views/peremption_views.xml",
        "views/res_config_settings_views.xml",
        "views/transfert_views.xml",
        "views/rapports_views.xml",
        "views/couverture_views.xml",
        "views/reception_views.xml",
        "views/destruction_views.xml",
        "report/destruction.xml",
        "data/mail_activity_type.xml",
        "report/inventaire.xml",
        "views/inventaire_views.xml",
        "report/rappel.xml",
        "views/rappel_views.xml",
        "report/effet_indesirable.xml",
        "views/effet_indesirable_views.xml",
        "views/ecarts_caisse_views.xml",
        "views/remises_retours_views.xml",
        "views/depot_banque_views.xml",
        "views/equilibrage_views.xml",
        "data/sequences.xml",
        "data/ir_cron.xml",
        "views/menus.xml",
    ],
    "installable": True,
}
