{
    "name": "Chantrea – Tiers payant des pharmacies",
    "summary": "Pharmacies : organismes de tiers payant (assureurs, employeurs, ONG), adhésions des patients, part du "
               "tiers à la caisse, créance sur l'organisme, bordereau mensuel, refus repris sur le patient ou en perte",
    "description": "Tiers payant des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_clients"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_sequence.xml",
        "data/ir_cron.xml",
        "report/bordereau.xml",
        "data/mail_template.xml",
        "views/organisme_views.xml",
        "views/adhesion_views.xml",
        "views/prise_en_charge_views.xml",
        "views/bordereau_views.xml",
        "views/res_config_settings_views.xml",
        "wizard/refus_views.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_tiers_payant/static/src/js/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_tiers_payant/static/tests/tours/**/*",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
}
