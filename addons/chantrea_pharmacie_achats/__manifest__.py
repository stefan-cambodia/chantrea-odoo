{
    "name": "Chantrea – Achats des pharmacies",
    "summary": "Pharmacies : achats groupés répartis entre pharmacies, comparaison des prix fournisseurs, "
               "alerte de marge, commandes confirmées par un manager, suivi des avoirs fournisseur",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Achats des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Supply Chain/Purchase",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_registres", "purchase_stock"],
    "data": [
        "security/groupes.xml",
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_sequence.xml",
        "data/ir_cron.xml",
        "views/purchase_order_views.xml",
        "views/prix_fournisseur_views.xml",
        "views/achat_groupe_views.xml",
        "views/avoir_views.xml",
        "views/res_config_settings_views.xml",
        "views/menus.xml",
        "wizard/confirmation_prix_views.xml",
    ],
    "installable": True,
}
