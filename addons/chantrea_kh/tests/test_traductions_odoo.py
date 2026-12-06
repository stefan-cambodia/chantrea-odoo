"""Nos traductions des textes d'Odoo et de l'OCA (i18n_clients/*.po de chaque module maison).

Chaque traduction garde les variables et les balises du texte d'origine (une variable oubliée casserait
la page, le bouton ou le courriel), est écrite dans la langue du fichier, et deux fichiers ne traduisent
pas le même texte de deux façons. Les textes du code sont complétés, ceux de la base importés.
"""
import re
from collections import Counter

import polib
from lxml import etree

from odoo.tests import TransactionCase, tagged
from odoo.tools.translate import code_translations

from ..traductions_odoo import fichiers_clients, modules_du_code, proprietaire

VARIABLE = re.compile(r"%\([^)]+\)[sdf]|%[sdf]|\{\{.*?\}\}|\{[a-zA-Z_][a-zA-Z0-9_.]*\}", re.S)
BALISE = re.compile(r"<[^>]+>")
INFOBULLE = re.compile(r'\b(title|aria-label|alt|placeholder|data-tooltip|label|value_label)="[^"]*"')
ECRITURES = {
    "km_KH": re.compile(r"[ក-៿]"),
    "zh_CN": re.compile(r"[\u4e00-\u9fff]"),
    "ru_RU": re.compile(r"[а-яА-ЯёЁ]"),
}


@tagged("post_install", "-at_install", "chantrea")
class TestTraductionsOdoo(TransactionCase):

    @staticmethod
    def balises(texte):
        return Counter(INFOBULLE.sub(r'\1=""', balise) for balise in BALISE.findall(texte))

    def test_variables_balises_et_langue(self):
        nombre = 0
        for langue in ("km_KH", "fr_FR", "zh_CN", "ru_RU"):
            for fichier in fichiers_clients(langue):
                for entree in polib.pofile(str(fichier)):
                    nombre += 1
                    ou = f"{proprietaire(fichier)}/{fichier.name} : {entree.msgid[:60]!r}"
                    self.assertTrue(entree.msgstr, f"{ou} : traduction vide")
                    self.assertTrue(entree.comment.startswith("module: "), f"{ou} : commentaire « module: » absent")
                    self.assertTrue(entree.occurrences, f"{ou} : aucune référence")
                    self.assertEqual(Counter(VARIABLE.findall(entree.msgid)), Counter(VARIABLE.findall(entree.msgstr)),
                                     f"{ou} : variables différentes")
                    if any(reference.startswith("model") for reference, _ligne in entree.occurrences):
                        # Mêmes balises ; seul le texte des infobulles (title, aria-label…) est traduit.
                        self.assertEqual(self.balises(entree.msgid), self.balises(entree.msgstr),
                                         f"{ou} : balises différentes")
                        if BALISE.search(entree.msgstr):
                            etree.fromstring(f"<racine>{entree.msgstr}</racine>".replace("&nbsp;", " "))
                    ecriture = ECRITURES.get(langue)
                    if ecriture and not any("mail.template" in r for r, _l in entree.occurrences):
                        self.assertTrue(ecriture.search(entree.msgstr), f"{ou} : traduction pas dans la langue")
        self.assertGreater(nombre, 0)

    def test_fichiers_sans_contradiction(self):
        """Un même texte traduit deux fois (deux fichiers, ou deux entrées d'un fichier) : la même traduction
        pour le même code (module) et pour le même enregistrement (champ, vue, menu)."""
        for langue in ("km_KH", "fr_FR", "zh_CN", "ru_RU"):
            vus = {}
            for fichier in fichiers_clients(langue):
                for entree in polib.pofile(str(fichier)):
                    cibles = modules_du_code(entree) + [r for r, _l in entree.occurrences if r.startswith("model")]
                    for cible in cibles:
                        cle = (cible, entree.msgctxt, entree.msgid)
                        if cle in vus and vus[cle][1] != entree.msgstr:
                            self.fail(f"{langue} {cible} {entree.msgid[:60]!r} : « {vus[cle][1]} » ({vus[cle][0]}) "
                                      f"≠ « {entree.msgstr} » ({proprietaire(fichier)})")
                        vus.setdefault(cle, (proprietaire(fichier), entree.msgstr))

    def test_code_et_base_completes(self):
        """Chaque texte du code est servi traduit ; chaque texte de la base d'un module installé est importé."""
        installes = set(self.env["ir.module.module"].search([("state", "=", "installed")]).mapped("name"))
        web = {}

        def javascript(module):
            if module not in web:
                web[module] = {m["id"]: m["string"] for m in
                               code_translations.get_web_translations(module, "km_KH")["messages"]}
            return web[module]

        for fichier in fichiers_clients("km_KH"):
            if proprietaire(fichier) not in installes:
                continue
            for entree in polib.pofile(str(fichier)):
                for reference, _ligne in entree.occurrences:
                    if reference.startswith("model:"):
                        # « model:ir.ui.menu,name:point_of_sale.menu_point_root » : valeur en khmer en base.
                        modele_champ, xmlid = reference[len("model:"):].rsplit(":", 1)
                        modele, champ = modele_champ.split(",")
                        enregistrement = self.env.ref(xmlid, raise_if_not_found=False)
                        if enregistrement is None or enregistrement._name != modele or champ not in enregistrement:
                            continue  # module d'origine absent de la base
                        valeur = enregistrement.with_context(lang="km_KH")[champ]
                        if enregistrement.with_context(lang="en_US")[champ] == entree.msgid:
                            self.assertEqual(valeur, entree.msgstr, f"{reference} : {entree.msgid[:60]!r}")
                    elif reference.startswith("code:addons/"):
                        # Une entrée peut mêler code Python et JavaScript de modules différents : le chemin dit
                        # lequel (…/models/x.py : Python ; …/static/src/x.js ou .xml : JavaScript).
                        module = reference.split("/")[1]
                        if reference.split(":")[1].endswith(".py"):
                            servi = code_translations.get_python_translations(module, "km_KH").get(entree.msgid)
                        else:
                            servi = javascript(module).get(entree.msgid)
                        self.assertEqual(servi, entree.msgstr, f"{reference} : {entree.msgid[:60]!r}")
