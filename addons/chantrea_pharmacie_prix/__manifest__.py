{
    "name": "Chantrea – Prix de vente des pharmacies",
    "summary": "Pharmacies : prix de vente calculés d'après le coût d'achat et le coefficient de la classe, arrondis, "
               "nouveaux prix proposés quand le coût change et validés par un manager, historique, étiquettes de "
               "rayon bilingues en dollars et en riels",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Prix de vente des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_achats", "chantrea_pharmacie_tableau"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_cron.xml",
        "report/etiquettes.xml",
        "views/prix_views.xml",
        "views/product_views.xml",
        "views/referentiels_views.xml",
        "views/res_config_settings_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
}
