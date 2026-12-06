{
    "name": "Chantrea – Équipes et pharmacien présent",
    "summary": "Pharmacies : pointage (borne et caisse), médicaments réservés à la présence d'un pharmacien pointé, "
               "planning des équipes, périodes sans pharmacien, relevé mensuel des heures pour la paie",
    "description": "Équipes des pharmacies (lot 21). Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Human Resources/Attendances",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_tableau", "hr_attendance"],
    "data": [
        "security/groupes.xml",
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/ir_cron.xml",
        "views/creneau_views.xml",
        "views/periode_views.xml",
        "views/hr_attendance_views.xml",
        "wizard/recopie_views.xml",
        "wizard/couverture_views.xml",
        "wizard/releve_views.xml",
        "report/releve.xml",
        "views/menus.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "chantrea_pharmacie_equipes/static/src/**/*",
        ],
        "web.assets_tests": [
            "chantrea_pharmacie_equipes/static/tests/tours/**/*",
        ],
    },
    "installable": True,
}
