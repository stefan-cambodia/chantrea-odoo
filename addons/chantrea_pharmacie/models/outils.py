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


def refuser_champs_serveur(enregistrements, valeurs, champs):
    """Refuse, hors du serveur (sudo), d'écrire des champs que seules les actions contrôlées écrivent :
    état, numéro, validateur, accord, montants calculés… Dans Odoo, ``readonly`` ne protège que l'écran :
    un appel direct (RPC) peut écrire n'importe quel champ que ses droits laissent modifier (audit du lot 16).
    Les actions écrivent ces champs en sudo, après leurs propres contrôles."""
    if enregistrements.env.su:
        return
    interdits = sorted(set(champs) & set(valeurs))
    if interdits:
        from odoo.exceptions import AccessError
        raise AccessError(enregistrements.env._(
            "%(model)s: these fields are set by the application, not by hand: %(fields)s.",
            model=enregistrements._description,
            fields=", ".join(enregistrements._fields[nom].string for nom in interdits)))


def verifier_pharmacie_accessible(enregistrements, valeurs, champ="pharmacie_id"):
    """Odoo ne revérifie pas les règles d'accès après une écriture : sans ce contrôle, un enregistrement
    pourrait être « déplacé » vers une pharmacie que l'utilisateur n'a pas (audit du lot 16)."""
    if enregistrements.env.su or not valeurs.get(champ):
        return
    enregistrements.env["chantrea.pharmacie"].browse(valeurs[champ]).check_access("read")
