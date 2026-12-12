"""Lot 21 : pointage (D103), pharmacien présent (D104), planning (D105), périodes sans pharmacien (D106), relevé des
heures (D107)."""
from datetime import date, datetime, timedelta
from unittest.mock import patch

from odoo import fields
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_equipes.models.hr_employee import jeton_sans_pharmacien
from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestEquipes(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.vanna = cls.env["hr.employee"].create({
            "name": "Vanna (manager test)", "company_id": cls.mere.id, "user_id": cls.manager.id,
            "chantrea_code_validation": "246802", "pin": "3333"})
        cls.dara.chantrea_code_validation = "112233"
        cls.pointage_dara.unlink()  # Dara pointe dans les tests

    def caissier(self):
        return self.env["hr.employee"].with_user(self.caissier_pp).with_context(
            allowed_company_ids=self.caissier_pp.company_ids.ids)

    def sans_pharmacien(self):
        self.pointage_sokha.check_out = fields.Datetime.now() - timedelta(minutes=1)

    # ------------------------------------------------------------------
    # D103 : pointage
    # ------------------------------------------------------------------
    def test_presents_et_pointage_a_la_caisse(self):
        Employe = self.caissier()
        presents = Employe.chantrea_presents(self.caisse.id)
        self.assertEqual(presents["pharmaciens"], self.sokha.ids)
        self.assertIn(self.dara.id, presents["pointables"])
        self.assertNotIn(self.vanna.id, presents["pointables"], "le manager n'est pas de la pharmacie")
        self.assertEqual(Employe.chantrea_pointer_caisse(self.dara.id, "000000", self.caisse.id, "arrivee"),
                         {"ok": False, "erreur": "code"})
        self.assertEqual(Employe.chantrea_pointer_caisse(self.dara.id, "112233", self.caisse.id, "arrivee"),
                         {"ok": True, "present": True})
        self.assertEqual(Employe.chantrea_pointer_caisse(self.dara.id, "112233", self.caisse.id, "arrivee"),
                         {"ok": False, "erreur": "deja", "present": True})
        pointage = self.env["hr.attendance"].search([("employee_id", "=", self.dara.id)])
        self.assertEqual((pointage.in_mode, pointage.chantrea_pharmacie_id), ("kiosk", self.pp))
        self.assertIn(self.dara.id, Employe.chantrea_presents(self.caisse.id)["employes"])
        self.assertEqual(Employe.chantrea_pointer_caisse(self.dara.id, "112233", self.caisse.id, "depart"),
                         {"ok": True, "present": False})
        self.assertTrue(pointage.check_out)
        with self.assertRaises(AccessError):
            Employe.chantrea_pointer_caisse(self.vanna.id, "246802", self.caisse.id, "arrivee")
        with self.assertRaises(AccessError):
            Employe.chantrea_pointer_caisse(self.dara.id, "112233", self.caisse.id, "pause")

    def test_depart_oublie(self):
        """Un pointage ouvert depuis plus de 16 heures ne compte plus ; l'arrivée suivante le ferme (« technical »)."""
        self.pointage_sokha.check_in = fields.Datetime.now() - timedelta(hours=20)
        self.assertFalse(self.env["hr.employee"]._chantrea_pharmacien_present(self.pp))
        self.assertTrue(self.caissier().chantrea_pointer_caisse(self.sokha.id, "135790", self.caisse.id,
                                                                "arrivee")["ok"])
        self.assertEqual(self.pointage_sokha.out_mode, "technical")
        self.assertTrue(self.env["hr.employee"]._chantrea_pharmacien_present(self.pp))

    def test_borne_pin_obligatoire_et_bloque(self):
        self.assertTrue(self.pp.company_id.attendance_kiosk_use_pin)
        with self.assertRaises(UserError):
            self.pp.company_id.attendance_kiosk_use_pin = False
        for _essai in range(4):
            self.assertEqual(self.dara._chantrea_essai_pin("9999"), "faux")
        self.assertEqual(self.dara._chantrea_essai_pin("9999"), "bloque")
        self.assertEqual(self.dara._chantrea_essai_pin("112233"), "bloque", "bloqué même avec le bon code")
        self.dara.sudo().chantrea_pin_bloque_jusqu = fields.Datetime.now() - timedelta(seconds=1)
        self.assertEqual(self.dara._chantrea_essai_pin("112233"), "ok", "code de validation (audit du lot 31)")

    # ------------------------------------------------------------------
    # D104 : pharmacien présent
    # ------------------------------------------------------------------
    def vente_amoxicilline(self, **champs):
        delivrance = self.delivrance()
        ligne = self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], delivrance_uuid=delivrance["uuid"])
        return self.commande([ligne], [delivrance], **champs)

    def test_vente_avec_pharmacien_present(self):
        commande = self.vente_amoxicilline()
        self.assertNotIn("without a pharmacist", commande.chantrea_anomalie or "")
        paracetamol = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")])])
        self.sans_pharmacien()
        self.assertFalse(paracetamol._chantrea_anomalies(), "médicament en vente libre : pas de pharmacien exigé")

    def test_vente_sans_pharmacien_signalee(self):
        self.sans_pharmacien()
        commande = self.vente_amoxicilline()
        self.assertIn("Sold without a pharmacist checked in: Amoxicillin", commande.chantrea_anomalie)
        self.assertTrue(commande.chantrea_a_verifier)

    def test_accord_du_manager(self):
        self.sans_pharmacien()
        Employe = self.caissier()
        self.assertEqual(Employe.chantrea_accord_sans_pharmacien(self.vanna.id, "000000", "u-1"),
                         {"ok": False, "erreur": "code"})
        with self.assertRaises(AccessError):
            Employe.chantrea_accord_sans_pharmacien(self.dara.id, "112233", "u-1")
        uuid_commande = "11111111-2222-3333-4444-555555555555"
        accord = Employe.chantrea_accord_sans_pharmacien(self.vanna.id, "246802", uuid_commande)
        self.assertTrue(accord["ok"])
        commande = self.vente_amoxicilline(
            uuid_commande=uuid_commande, chantrea_sans_pharmacien_manager=self.vanna.id,
            chantrea_sans_pharmacien_motif="Urgence", chantrea_sans_pharmacien_jeton=accord["jeton"])
        self.assertTrue(commande.chantrea_sans_pharmacien_verifie)
        self.assertFalse(commande.chantrea_sans_pharmacien_jeton, "jeton jamais conservé")
        self.assertIn("allowed by Vanna (manager test) (Urgence)", commande.chantrea_anomalie)

    def test_accord_sans_jeton_valide(self):
        """Jeton d'une autre vente ou « vérifié » envoyé par la caisse : l'accord n'est pas vérifié."""
        self.sans_pharmacien()
        autre = jeton_sans_pharmacien(self.env, "une-autre-vente", self.vanna.id)
        commande = self.vente_amoxicilline(
            chantrea_sans_pharmacien_manager=self.vanna.id, chantrea_sans_pharmacien_jeton=autre,
            chantrea_sans_pharmacien_verifie=True)
        self.assertFalse(commande.chantrea_sans_pharmacien_verifie)
        self.assertIn("without the server checking", commande.chantrea_anomalie)
        commande.write({"chantrea_sans_pharmacien_verifie": True})
        self.assertFalse(commande.chantrea_sans_pharmacien_verifie)

    def test_heure_de_la_vente(self):
        """Une vente datée d'avant l'ouverture de la session est jugée à sa réception."""
        self.sans_pharmacien()
        commande = self.vente_amoxicilline(date_order=fields.Datetime.to_string(
            fields.Datetime.now() - timedelta(hours=2)))
        self.assertIn("without a pharmacist", commande.chantrea_anomalie)

    # ------------------------------------------------------------------
    # D105 : planning
    # ------------------------------------------------------------------
    def horaires(self):
        """Ouvert du lundi au samedi, 8 h - 20 h (heure de Phnom Penh)."""
        self.pp.horaires_id = self.env["resource.calendar"].create({
            "name": "PP (test)", "tz": "Asia/Phnom_Penh", "company_id": self.pp.company_id.id,
            "attendance_ids": [(5, 0, 0)] + [(0, 0, {"name": f"J{j}", "dayofweek": str(j), "hour_from": 8,
                                                      "hour_to": 20, "day_period": "morning"}) for j in range(6)]})

    def test_creneaux_et_couverture(self):
        self.horaires()
        lundi = date(2027, 1, 4)
        Creneau = self.env["chantrea.equipe.creneau"].with_user(self.manager).with_context(
            allowed_company_ids=self.manager.company_ids.ids)
        creneau = Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.sokha.id, "date": lundi,
                                  "heure_debut": 8.0, "heure_fin": 14.0})
        self.assertEqual(creneau.debut, datetime(2027, 1, 4, 1, 0), "8 h à Phnom Penh = 1 h UTC")
        self.assertEqual(creneau.duree, 6.0)
        with self.assertRaises(ValidationError):
            Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.sokha.id, "date": lundi,
                            "heure_debut": 13.0, "heure_fin": 15.0})
        with self.assertRaises(ValidationError):
            Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.vanna.id, "date": lundi})
        with self.assertRaises(ValidationError):
            Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": lundi,
                            "heure_debut": 18.0, "heure_fin": 17.0})
        Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": lundi,
                        "heure_debut": 14.0, "heure_fin": 20.0})
        trous = self.pp._chantrea_trous(lundi, lundi)
        self.assertEqual(trous, [(datetime(2027, 1, 4, 14, 0), datetime(2027, 1, 4, 20, 0))],
                         "Dara n'est pas pharmacien")
        couverture = self.env["chantrea.equipe.couverture"].with_user(self.manager).create(
            {"pharmacie_id": self.pp.id, "semaine": lundi + timedelta(days=2)})
        self.assertIn("14:00", couverture.resultat)

        # Recopie de la semaine : créneaux copiés, chevauchement sauté.
        Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.sokha.id, "date": lundi + timedelta(days=7),
                        "heure_debut": 9.0, "heure_fin": 10.0})
        recopie = self.env["chantrea.equipe.recopie"].with_user(self.manager).with_context(
            allowed_company_ids=self.manager.company_ids.ids).create(
            {"pharmacie_id": self.pp.id, "source": lundi + timedelta(days=3), "cible": lundi + timedelta(days=7)})
        action = recopie.action_recopier()
        self.assertIn("1 shift(s) copied", action["params"]["message"])
        self.assertEqual(Creneau.search_count([("date", "=", lundi + timedelta(days=7))]), 2)
        with self.assertRaises(UserError):
            recopie.with_user(self.pharmacien_pp).action_recopier()

    def test_creneaux_droits(self):
        Creneau = self.env["chantrea.equipe.creneau"]
        creneau = Creneau.create({"pharmacie_id": self.pp.id, "employee_id": self.sokha.id, "date": date(2027, 1, 4)})
        self.assertTrue(creneau.with_user(self.caissier_pp).read(["display_name"]))
        with self.assertRaises(AccessError):
            creneau.with_user(self.pharmacien_pp).write({"heure_fin": 18.0})
        autre = self.env["hr.employee"].create({"name": "Employé SR (test)", "company_id": self.sr.company_id.id})
        creneau_sr = Creneau.create({"pharmacie_id": self.sr.id, "employee_id": autre.id, "date": date(2027, 1, 4)})
        self.assertFalse(Creneau.with_user(self.caissier_pp).search([("id", "=", creneau_sr.id)]))

    def test_alerte_couverture_du_jeudi(self):
        self.horaires()
        self.env["chantrea.pharmacie"]._cron_chantrea_couverture()
        activites = self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
            ("summary", "=", "Opening hours without a pharmacist next week")])
        self.assertIn(self.manager, activites.user_id, "aucun pharmacien prévu la semaine prochaine")

    # ------------------------------------------------------------------
    # D106 : périodes sans pharmacien
    # ------------------------------------------------------------------
    def test_periodes_sans_pharmacien(self):
        Periode = self.env["chantrea.equipe.periode"]
        Periode._cron_releve()
        self.assertFalse(Periode.search([("pharmacie_id", "=", self.pp.id)]), "Sokha est pointé")
        self.sans_pharmacien()
        Periode._cron_releve()
        periode = Periode.search([("pharmacie_id", "=", self.pp.id)])
        self.assertTrue(periode.en_cours)
        self.assertTrue(self.env["mail.activity"].search([
            ("res_model", "=", "chantrea.pharmacie"), ("res_id", "=", self.pp.id),
            ("summary", "=", "Pharmacy open without a pharmacist"), ("user_id", "=", self.manager.id)]))
        Periode._cron_releve()
        self.assertEqual(len(Periode.search([("pharmacie_id", "=", self.pp.id)])), 1, "une seule période ouverte")
        donnees = self.env["chantrea.pharmacie"].with_env(self.en_tant_que(self.manager)).tableau_de_bord()
        self.assertIn("Open without a pharmacist checked in", [p["texte"] for p in donnees["attention"]])
        self.env["hr.attendance"].create({"employee_id": self.sokha.id, "check_in": fields.Datetime.now()})
        Periode._cron_releve()
        self.assertFalse(periode.en_cours)
        # Le manager explique ; les dates restent celles du serveur.
        en_manager = periode.with_user(self.manager).with_context(allowed_company_ids=self.manager.company_ids.ids)
        en_manager.note = "Pharmacien malade"
        with self.assertRaises(AccessError):
            en_manager.fin = False
        with self.assertRaises(AccessError):
            periode.with_user(self.pharmacien_pp).note = "?"

    # ------------------------------------------------------------------
    # D107 : relevé des heures
    # ------------------------------------------------------------------
    def test_releve_des_heures(self):
        mois = date(2026, 11, 1)
        self.env["chantrea.equipe.creneau"].create([
            {"pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": date(2026, 11, 2), "heure_debut": 8.0,
             "heure_fin": 12.0},
            {"pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": date(2026, 11, 3), "heure_debut": 8.0,
             "heure_fin": 12.0},
            {"pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": date(2026, 11, 4), "heure_debut": 8.0,
             "heure_fin": 12.0},
        ])
        Pointage = self.env["hr.attendance"]
        # Heures UTC : 8 h à Phnom Penh = 1 h UTC.
        Pointage.create({"employee_id": self.dara.id, "check_in": datetime(2026, 11, 2, 1, 5),
                         "check_out": datetime(2026, 11, 2, 5, 0)})  # 5 minutes : pas un retard
        Pointage.create({"employee_id": self.dara.id, "check_in": datetime(2026, 11, 3, 1, 30),
                         "check_out": datetime(2026, 11, 3, 5, 0)})  # 30 minutes de retard
        releve = self.env["chantrea.equipe.releve"].with_user(self.manager).with_context(
            allowed_company_ids=self.manager.company_ids.ids).create({"pharmacie_id": self.pp.id, "mois": mois})
        releve.action_calculer()
        ligne = releve.ligne_ids.filtered(lambda l: l.employee_id == self.dara)
        self.assertEqual((ligne.jours, ligne.heures_prevues, ligne.retards, ligne.minutes_retard, ligne.absences),
                         (2, 12.0, 1, 30, 1))
        self.assertAlmostEqual(ligne.heures, 3.92 + 3.5, places=1)
        self.assertTrue(releve._fichier_excel().startswith(b"PK"))
        details = releve._detail(self.dara)
        self.assertEqual([d["arrivee"] for d in details], ["08:05", "08:30", ""])
        pdf, _type = self.env["ir.actions.report"]._render_qweb_pdf(
            "chantrea_pharmacie_equipes.action_rapport_releve", releve.ids)
        self.assertTrue(pdf)
        with self.assertRaises(AccessError):
            releve.with_user(self.pharmacien_pp).action_calculer()
