"""Seconde langue des documents et du ticket : chaque libellé des gabarits est traduit."""
import re
from pathlib import Path

from odoo.tests import TransactionCase, tagged

from odoo.addons.chantrea_kh.libelles_documents import LIBELLES, langue_seconde, traduire

ADDONS = Path(__file__).resolve().parents[2]
GABARITS = [
    "chantrea_kh_facture/report/libelles.xml",
    "chantrea_kh_facture/report/facture_kh.xml",
    "chantrea_kh_facture/report/devis_kh.xml",
    "chantrea_parc/report/rapport_intervention.xml",
    "chantrea_caisse/static/src/xml/caisse.xml",
    "chantrea_pharmacie_pos/static/src/xml/ticket.xml",
]
# tr('Texte') ou tr('Texte', 'clé') dans les rapports, chantreaTr('Texte') dans le ticket.
APPEL = re.compile(r"""(?:\btr|chantreaTr)\('((?:[^'\\]|\\.)*)'(?:,\s*'([^']*)')?\)""")


@tagged("post_install", "-at_install", "chantrea")
class TestLibellesDocuments(TransactionCase):

    def test_langue_seconde(self):
        for code, attendu in (("fr_FR", "fr"), ("ru_RU", "ru"), ("zh_CN", "zh"), ("en_US", "en"),
                              ("km_KH", "en"), (False, "en"), (None, "en"), ("", "en")):
            self.assertEqual(langue_seconde(code), attendu, code)

    def test_tous_les_libelles_sont_traduits(self):
        cles = set()
        for gabarit in GABARITS:
            for texte, cle in APPEL.findall((ADDONS / gabarit).read_text(encoding="utf-8")):
                cles.add(cle or texte.replace("\\'", "'"))
        self.assertGreater(len(cles), 60)
        cles.discard("English text")  # exemple du commentaire de libelles.xml
        manquants = sorted(c for c in cles if c not in LIBELLES or set(LIBELLES[c]) != {"fr", "ru", "zh"})
        self.assertFalse(manquants, f"libellés sans traduction française, russe et chinoise : {manquants}")

    def test_texte_inconnu_reste_en_anglais(self):
        self.assertEqual(traduire("Sub-total", "fr"), "Sous-total")
        self.assertEqual(traduire("Sub-total", "en"), "Sub-total")
        self.assertEqual(traduire("Inconnu", "ru"), "Inconnu")
