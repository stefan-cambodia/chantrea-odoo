"""Traductions des textes d'Odoo et de l'OCA qui manquent (khmer surtout), sans toucher à leurs fichiers.

Odoo 19 et l'OCA n'ont presque pas de traduction khmère (1 à 6 % selon les modules). Un module maison
peut fournir les textes qu'il fait voir à ses utilisateurs dans ``i18n_clients/<langue>*.po`` (même
format que les .po d'Odoo : commentaire « module: <module d'origine> », références, commentaires
« odoo-python » / « odoo-javascript ») :

- textes écrits dans le code Python ou JavaScript (boutons de la caisse, recherche, messagerie…) : ils ne
  passent pas par la base, Odoo les lit dans le dossier i18n du module qui les contient ; ce fichier
  complète cette lecture (branché par « post_load », point d'extension prévu par Odoo) ;
- textes stockés en base (menus, vues, champs, courriels) : importés par
  ``models/traductions_odoo.py``.

Tous les dossiers ``chantrea_*/i18n_clients`` présents sont lus pour les textes du code (la lecture est
commune à toutes les bases du serveur) ; en base, seulement ceux des modules installés. Une traduction
d'Odoo existante est remplacée par la nôtre (c'est le but quand elle est fausse). En cas de problème, le
complément est ignoré et le texte reste celui d'Odoo : il ne peut pas bloquer Odoo.
"""
import logging
from pathlib import Path

import polib

import odoo.addons
from odoo.tools.translate import CodeTranslations

_logger = logging.getLogger(__name__)

DOSSIER = "i18n_clients"


def proprietaire(fichier):
    """Module maison qui fournit le fichier (…/chantrea_portail/i18n_clients/km.po → chantrea_portail)."""
    return Path(fichier).parent.parent.name


def fichiers_clients(langue, modules=None):
    """Fichiers d'une langue (« km_KH » → km.po, km_pays.po…), triés par module puis par nom.

    ``modules`` : modules propriétaires à retenir (tous par défaut).
    """
    base = (langue or "").split("_")[0]
    if not base:
        return []
    trouves = {}
    for chemin in odoo.addons.__path__:
        for dossier in sorted(Path(chemin).glob(f"chantrea_*/{DOSSIER}")):
            module = dossier.parent.name
            if module in trouves or (modules is not None and module not in modules):
                continue  # un module présent dans deux chemins : le premier, comme Odoo
            trouves[module] = sorted(f for f in dossier.glob("*.po") if f.stem == base or f.stem.startswith(base + "_"))
    return [fichier for module in sorted(trouves) for fichier in trouves[module]]


_references = {}  # {fichier : {module : {xmlid, …}}}, lu une fois par processus.


def references_par_module(fichier):
    """Enregistrements (pages, champs, menus…) traduits par un fichier, par module d'origine."""
    cle = str(fichier)
    if cle not in _references:
        index = {}
        for entree in polib.pofile(cle):
            for reference, _ligne in entree.occurrences:
                if reference.startswith("model"):
                    xmlid = reference.rsplit(":", 1)[-1]
                    index.setdefault(xmlid.split(".", 1)[0], set()).add(xmlid)
        _references[cle] = index
    return _references[cle]


def modules_du_code(entree):
    """Modules dont le code contient le texte, lus dans ses références (« code:addons/<module>/… ») : une entrée
    peut aussi traduire des champs ou des vues d'autres modules (« #. module: base, point_of_sale »)."""
    return list(dict.fromkeys(reference.split("/")[1] for reference, _ligne in entree.occurrences
                              if reference.startswith("code:addons/")))


# {langue de base ("km", "fr") : {module d'origine : {texte : ligne}}}, lu une fois par processus.
_complements = {}


def _lignes_de_code(langue):
    base = (langue or "").split("_")[0]
    if base not in _complements:
        par_module = {}
        for fichier in fichiers_clients(base):
            for entree in polib.pofile(str(fichier)):
                if entree.obsolete or not entree.msgstr:
                    continue
                modules = modules_du_code(entree)
                if not modules:
                    continue
                ligne = {
                    "type": "code", "src": entree.msgid, "value": entree.msgstr,
                    "comments": "\n".join(c for c in entree.comment.split("\n") if not c.startswith("module")),
                }
                for module in modules:
                    # Même texte dans deux fichiers : le premier (ordre des modules) l'emporte ; un test vérifie
                    # qu'ils ne se contredisent pas.
                    par_module.setdefault(module, {}).setdefault(entree.msgid, ligne)
        _complements[base] = par_module
    return _complements[base]


def completer_traductions_du_code():
    """post_load : ajoute nos traductions à celles qu'Odoo lit dans chaque module."""
    if getattr(CodeTranslations._get_code_translations, "chantrea", False):
        return
    lecture_d_origine = CodeTranslations._get_code_translations

    def _get_code_translations(module_name, lang, filter_func):
        traductions = lecture_d_origine(module_name, lang, filter_func)
        try:
            for ligne in _lignes_de_code(lang).get(module_name, {}).values():
                if filter_func(ligne):
                    traductions[ligne["src"]] = ligne["value"]
        except Exception:
            _logger.exception("Complément de traduction ignoré (%s, %s)", module_name, lang)
        return traductions

    _get_code_translations.chantrea = True
    CodeTranslations._get_code_translations = staticmethod(_get_code_translations)
