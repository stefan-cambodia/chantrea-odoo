"""Licences du Ministère de la Santé : état, licence en vigueur, rappel de renouvellement."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import ValidationError
from odoo.tests import tagged

from .common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestLicence(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.aujourd_hui = fields.Date.context_today(cls.env["chantrea.pharmacie.licence"])
        cls.type_pharmacie = cls.env.ref("chantrea_pharmacie.type_licence_pharmacie")
        cls.mere.chantrea_alerte_licence_jours = 60
        cls.pharmacien = cls.env["hr.employee"].create({
            "name": "Pharmacien PP (test)", "company_id": cls.pp.company_id.id,
            "chantrea_pharmacien": True, "user_id": cls.pharmacien_pp.id})
        cls.pp.pharmacien_responsable_id = cls.pharmacien

    def licence(self, jours, pharmacie=None, **valeurs):
        return self.env["chantrea.pharmacie.licence"].create({
            "pharmacie_id": (pharmacie or self.pp).id, "type_id": self.type_pharmacie.id,
            "numero": f"MoH-{jours}", "date_emission": self.aujourd_hui - timedelta(days=300),
            "date_expiration": self.aujourd_hui + timedelta(days=jours), **valeurs})

    def activites(self, licence):
        return self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie.licence"), ("res_id", "=", licence.id)])

    def test_etats(self):
        self.assertEqual(self.licence(200).etat, "valide")
        self.assertEqual(self.licence(30).etat, "a_renouveler")
        self.assertEqual(self.licence(-1).etat, "expiree")
        self.assertEqual(self.sr.etat_licence, "absente")

    def test_recherche_par_etat(self):
        a_renouveler = self.licence(30)
        self.licence(200, pharmacie=self.sr)
        trouvees = self.env["chantrea.pharmacie.licence"].search([("etat", "=", "a_renouveler")])
        self.assertIn(a_renouveler, trouvees)
        self.assertEqual(len(trouvees.filtered(lambda licence: licence.pharmacie_id == self.sr)), 0)

    def test_licence_en_vigueur(self):
        ancienne = self.licence(-10)
        nouvelle = self.licence(330)
        self.licence(500, date_emission=self.aujourd_hui + timedelta(days=5))  # pas encore délivrée
        self.assertEqual(self.pp.licence_id, nouvelle)
        self.assertEqual(self.pp.etat_licence, "valide")
        self.assertNotEqual(self.pp.licence_id, ancienne)

    def test_dates_coherentes(self):
        with self.assertRaises(ValidationError):
            self.licence(10, date_emission=self.aujourd_hui + timedelta(days=20))

    def test_rappel_une_seule_fois_par_date(self):
        licence = self.licence(45)
        Licence = self.env["chantrea.pharmacie.licence"]
        Licence._cron_rappel_renouvellement()
        activite = self.activites(licence)
        self.assertEqual(len(activite), 1)
        self.assertEqual(activite.user_id, self.pharmacien_pp, "pour le pharmacien responsable")
        self.assertEqual(activite.date_deadline, licence.date_expiration)
        Licence._cron_rappel_renouvellement()
        self.assertEqual(len(self.activites(licence)), 1, "pas de second rappel pour la même date")
        # Renouvelée mais à nouveau proche de l'expiration (date corrigée) : nouveau rappel.
        licence.date_expiration = self.aujourd_hui + timedelta(days=20)
        Licence._cron_rappel_renouvellement()
        self.assertEqual(len(self.activites(licence)), 2)

    def test_pas_de_rappel_si_valide_ou_remplacee(self):
        valide = self.licence(200)
        remplacee = self.licence(10)
        remplacee.date_emission = self.aujourd_hui - timedelta(days=400)
        self.licence(365)  # renouvellement déjà enregistré
        self.env["chantrea.pharmacie.licence"]._cron_rappel_renouvellement()
        self.assertFalse(self.activites(valide))
        self.assertFalse(self.activites(remplacee))

    def test_rappel_au_manager_sans_pharmacien_responsable(self):
        licence = self.licence(10, pharmacie=self.sr)
        self.env["chantrea.pharmacie.licence"]._cron_rappel_renouvellement()
        destinataire = self.activites(licence).user_id
        self.assertTrue(destinataire.has_group("chantrea_pharmacie.groupe_manager"))
        self.assertIn(self.sr.company_id, destinataire.company_ids)

    def test_licences_cloisonnees(self):
        self.licence(100, pharmacie=self.sr)
        env_pp = self.en_tant_que(self.pharmacien_pp)
        self.assertFalse(env_pp["chantrea.pharmacie.licence"].search([("pharmacie_id", "=", self.sr.id)]))
