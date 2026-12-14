{
    "name": "Chantrea – Relevés bancaires KHQR des pharmacies",
    "summary": "Pharmacies : relevé CSV de la banque importé par un manager, chaque paiement KHQR des caisses "
               "retrouvé sur le relevé (référence Bakong, sinon montant et heure), paiements absents du relevé et "
               "encaissements sans paiement de caisse signalés",
    # Odoo lit le README comme du reStructuredText : description courte à la place.
    "description": "Relevés bancaires KHQR des pharmacies. Documentation : README.md du module et docs/pharmacy/.",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Chantrea Systems",
    "license": "LGPL-3",
    "depends": ["chantrea_pharmacie_tableau"],
    "data": [
        "security/ir.model.access.csv",
        "security/regles.xml",
        "data/formats.xml",
        "data/ir_sequence.xml",
        "views/releve_views.xml",
        "views/format_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
}
