{
    "name": "Chantrea – Socle Cambodge",
    "summary": "Socle commun des bases Odoo au Cambodge : USD + KHR, langues, chiffres et dates khmers, "
               "libellés bilingues des documents, correctif KHQR",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Socle commun des bases Odoo au Cambodge. Documentation : README.md du module.",
    "version": "19.0.1.0.1",
    "category": "Hidden",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["account", "l10n_kh", "mail"],
    "data": [
        "data/res.country.state.csv",
        "data/parametres.xml",
        "data/langues.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
