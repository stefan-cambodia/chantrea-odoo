{
    "name": "Chantrea – Pharmacies",
    "summary": "Pharmacies au Cambodge : une branche et un entrepôt par pharmacie, licences, "
               "médicaments, lots et péremption (FEFO), liaison avec les caisses, droits d'accès",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": [
        "chantrea_kh",
        "stock",
        "product_expiry",
        "point_of_sale",
        "hr",
        "barcodes_gs1_nomenclature",
    ],
    "data": [
        "security/groupes.xml",
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/reglages.xml",
        "views/res_config_settings_views.xml",
        "views/pharmacie_views.xml",
        "views/hr_employee_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
    "application": True,
}
