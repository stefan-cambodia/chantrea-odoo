{
    "name": "Chantrea – Socle Cambodge",
    "summary": "Socle commun des bases Odoo au Cambodge : USD + KHR, langues, chiffres et dates khmers, "
               "libellés bilingues des documents, correctif KHQR",
    "version": "19.0.1.0.0",
    "category": "Hidden",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["account", "l10n_kh", "mail"],
    "data": [
        "data/parametres.xml",
        "data/langues.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
