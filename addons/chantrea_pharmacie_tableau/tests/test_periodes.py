"""Périodes et comparaisons à date égale (D73)."""
from datetime import date

from odoo.tests import TransactionCase, tagged

from odoo.addons.chantrea_pharmacie_tableau.models.periodes import bornes, mois_du_graphique


@tagged("post_install", "-at_install", "chantrea")
class TestPeriodes(TransactionCase):

    def test_mois_en_cours_a_date_egale(self):
        resultat = bornes("month", 0, date(2026, 12, 4))
        self.assertEqual(resultat["courante"], (date(2026, 12, 1), date(2026, 12, 5)))
        self.assertEqual(resultat["precedente"], (date(2026, 11, 1), date(2026, 11, 5)))
        self.assertEqual(resultat["an_dernier"], (date(2025, 12, 1), date(2025, 12, 5)))
        self.assertTrue(resultat["en_cours"])

    def test_mois_passe_complet_et_mois_courts(self):
        resultat = bornes("month", -1, date(2026, 3, 31))
        self.assertEqual(resultat["courante"], (date(2026, 2, 1), date(2026, 3, 1)))
        self.assertEqual(resultat["precedente"], (date(2026, 1, 1), date(2026, 1, 29)), "28 jours de février")
        self.assertFalse(resultat["en_cours"])
        # Le 31 mars : février (28 jours) ne déborde pas sur mars.
        self.assertEqual(bornes("month", 0, date(2026, 3, 31))["precedente"], (date(2026, 2, 1), date(2026, 3, 1)))

    def test_semaine_et_jour_meme_jour_de_la_semaine(self):
        jeudi = date(2026, 12, 3)
        semaine = bornes("week", 0, jeudi)
        self.assertEqual(semaine["courante"], (date(2026, 11, 30), date(2026, 12, 4)), "lundi → jeudi")
        self.assertEqual(semaine["precedente"], (date(2026, 11, 23), date(2026, 11, 27)))
        self.assertEqual(semaine["an_dernier"][0].weekday(), 0, "52 semaines plus tôt : un lundi")
        self.assertEqual(bornes("week", -1, jeudi)["courante"], (date(2026, 11, 23), date(2026, 11, 30)))
        jour = bornes("day", 0, jeudi)
        self.assertEqual(jour["precedente"], (date(2026, 11, 26), date(2026, 11, 27)))
        self.assertEqual(jour["an_dernier"][0].weekday(), jeudi.weekday())

    def test_annee_et_29_fevrier(self):
        resultat = bornes("year", 0, date(2028, 2, 29))
        self.assertIsNone(resultat["precedente"])
        self.assertEqual(resultat["an_dernier"], (date(2027, 1, 1), date(2027, 3, 1)))
        self.assertEqual(bornes("month", 0, date(2028, 2, 29))["an_dernier"], (date(2027, 2, 1), date(2027, 3, 1)))

    def test_pas_de_periode_future_ni_inconnue(self):
        self.assertEqual(bornes("month", 2, date(2026, 12, 4))["courante"][0], date(2026, 12, 1))
        with self.assertRaises(ValueError):
            bornes("quarter", 0, date(2026, 12, 4))

    def test_mois_du_graphique(self):
        mois = mois_du_graphique(date(2026, 12, 5))
        self.assertEqual((mois[0], mois[-1], len(mois)), (date(2025, 12, 1), date(2026, 12, 1), 13))
        self.assertEqual(mois_du_graphique(date(2027, 1, 1))[-1], date(2026, 12, 1), "fin exclue")
