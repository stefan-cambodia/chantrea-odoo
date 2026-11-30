"""Outils communs aux modules pharmacie."""


def nommer_dans_les_langues(enregistrements, champ, libelle):
    """Écrit un champ traduisible dans chaque langue installée, l'anglais d'abord (texte source) :
    un moyen de paiement créé par un francophone ne s'affiche plus « Espèces » chez un anglophone.
    ``libelle(env)`` renvoie le texte dans la langue de ``env`` (``lambda env: env._("…")``, pour que
    l'extraction des traductions trouve le texte)."""
    if not enregistrements:
        return
    langues = [code for code, _nom in enregistrements.env["res.lang"].get_installed()]
    for code in ["en_US"] + [code for code in langues if code != "en_US"]:
        dans_la_langue = enregistrements.with_context(lang=code)
        dans_la_langue.write({champ: libelle(dans_la_langue.env)})
