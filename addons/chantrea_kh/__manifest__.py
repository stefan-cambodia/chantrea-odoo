{
    "name": "Chantrea – Socle Cambodge",
    "summary": "Socle commun des bases Odoo au Cambodge : USD + KHR, langues, chiffres et dates khmers, "
               "libellés bilingues des documents, correctif KHQR",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Socle commun des bases Odoo au Cambodge. Documentation : README.md du module.",
    "version": "19.0.1.0.3",
    "category": "Hidden",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["account", "l10n_kh", "mail"],
    "data": [
        "data/res.country.state.csv",
        "data/parametres.xml",
        "data/langues.xml",
        "data/traductions.xml",
    ],
    # Dates khmères dans les navigateurs sans données khmères (Chrome sur ordinateur). Module Odoo : il est
    # exécuté au chargement, avant le démarrage des écrans (pas en tête du paquet : le chargeur n'y est pas encore).
    "assets": {
        "web.assets_backend": ["chantrea_kh/static/src/js/dates_khmeres.js"],
        "web.assets_frontend": ["chantrea_kh/static/src/js/dates_khmeres.js"],
        "point_of_sale._assets_pos": ["chantrea_kh/static/src/js/dates_khmeres.js"],
    },
    "post_init_hook": "post_init_hook",
    # Complète les traductions du code d'Odoo/OCA (voir traductions_odoo.py).
    "post_load": "completer_traductions_du_code",
    "installable": True,
}
