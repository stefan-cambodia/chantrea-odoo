"""Quatrième audit de sécurité (lot 31, D132) : équipes et pharmacien présent (lot 21). Une attaque par test, jouée
avec les droits de l'attaquant (appel direct, route de la borne, vente fabriquée envoyée à sync_from_ui)."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase, VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Equipes(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.vanna = cls.env["hr.employee"].create({
            "name": "Vanna (manager test)", "company_id": cls.mere.id, "user_id": cls.manager.id,
            "chantrea_code_validation": "246802"})
        cls.dara.chantrea_code_validation = "112233"

    def vente_amoxicilline(self, **champs):
        delivrance = self.delivrance()
        return self.commande([self.ligne(self.amoxicilline, self.lots[(self.amoxicilline, "LOIN")], 1,
                                         delivrance["uuid"])], [delivrance], employee_id=self.dara.id, **champs)

    def test_s84_borne_au_code_de_validation(self):
        """Le PIN tapé à la borne est celui de la caisse, dont chaque caisse reçoit l'empreinte SHA-1 (retrouvée en
        moins d'une seconde) : un caissier pointait le pharmacien. La borne d'une pharmacie demande le code de
        validation."""
        self.assertEqual(self.sokha._chantrea_essai_pin("1111"), "faux", "le PIN de la caisse ne pointe plus")
        self.assertEqual(self.sokha._chantrea_essai_pin("135790"), "ok")

    def test_s85_pointage_saisi_a_la_main_ne_fait_pas_un_present(self):
        """Un manager (droits de pointage d'Odoo) créait un pointage du pharmacien, ou en avançait l'arrivée : les
        médicaments se vendaient sans écart. Seuls les pointages de la borne et de la caisse font un présent."""
        self.pointage_sokha.check_out = fields.Datetime.now() - timedelta(minutes=5)
        Pointage = self.env["hr.attendance"].with_env(self.en_tant_que(self.manager))
        with self.assertRaises(AccessError):
            Pointage.create({"employee_id": self.sokha.id, "check_in": fields.Datetime.now() - timedelta(minutes=1),
                             "in_mode": "kiosk", "chantrea_controle": True})
        faux = Pointage.create({"employee_id": self.sokha.id, "in_mode": "kiosk",
                                "check_in": fields.Datetime.now() - timedelta(minutes=1)})
        self.assertFalse(faux.chantrea_controle)
        self.assertFalse(self.env["hr.employee"]._chantrea_pharmacien_present(self.pp))
        self.assertIn("without a pharmacist", self.vente_amoxicilline().chantrea_anomalie)
        # Un vrai pointage corrigé à la main (arrivée avancée) ne compte plus.
        faux.sudo().unlink()
        vrai = self.env["hr.attendance"].sudo().create({"employee_id": self.sokha.id, "in_mode": "kiosk",
                                                        "check_in": fields.Datetime.now() - timedelta(minutes=1)})
        self.assertTrue(vrai.chantrea_controle)
        vrai.with_env(self.en_tant_que(self.manager)).check_in = fields.Datetime.now() - timedelta(hours=3)
        self.assertFalse(vrai.chantrea_controle)

    def test_s86_vente_antidatee_a_un_moment_ou_un_pharmacien_etait_la(self):
        """Pharmacien parti, la caisse envoyait une vente datée de sa présence (sans le contexte de la caisse) :
        aucun écart. Reçue plus de 15 minutes après, sans pharmacien, elle est à confirmer."""
        self.pointage_sokha.write({"check_in": fields.Datetime.now() - timedelta(hours=3),
                                   "check_out": fields.Datetime.now() - timedelta(minutes=30)})
        self.pointage_sokha.sudo().chantrea_controle = True
        self.session.start_at = fields.Datetime.now() - timedelta(hours=4)
        commande = self.vente_amoxicilline(date_order=fields.Datetime.to_string(
            fields.Datetime.now() - timedelta(hours=1)))
        self.assertIn("pharmacien", commande.chantrea_ecart_ids.mapped("cause"))
        self.assertIn("backdated", commande.chantrea_anomalie)

    def test_s87_depart_oublie_sans_heures(self):
        """Un départ oublié, fermé à l'arrivée suivante, créditait jusqu'à 16 heures de plus au relevé."""
        self.pointage_sokha.check_in = fields.Datetime.now() - timedelta(hours=20)
        Employe = self.env["hr.employee"].with_env(self.en_tant_que(self.caissier_pp))
        self.assertTrue(Employe.chantrea_pointer_caisse(self.sokha.id, "135790", self.caisse.id, "arrivee")["ok"])
        self.assertEqual(self.pointage_sokha.check_out, self.pointage_sokha.check_in)
        self.assertEqual(self.pointage_sokha.worked_hours, 0)

    def test_s88_creneau_deplace_vers_une_autre_pharmacie(self):
        """Un manager de Phnom Penh seulement déplaçait un créneau vers Siem Reap (couverture et relevé faussés)."""
        manager_pp = new_test_user(self.env, login="manager_pp_equipes", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        creneau = self.env["chantrea.equipe.creneau"].with_env(self.en_tant_que(manager_pp)).create({
            "pharmacie_id": self.pp.id, "employee_id": self.dara.id, "date": fields.Date.today() + timedelta(days=7),
            "heure_debut": 8, "heure_fin": 12})
        with self.assertRaises(AccessError):
            creneau.pharmacie_id = self.sr
        with self.assertRaises(AccessError):
            creneau.create({"pharmacie_id": self.sr.id, "employee_id": self.dara.id, "date": fields.Date.today(),
                            "heure_debut": 8, "heure_fin": 12})

    def test_s89_manager_de_la_vente_un_vrai_manager(self):
        """La caisse nommait n'importe quel employé « manager qui a autorisé » : il ne pouvait plus vérifier la
        vente (D120). Seul un manager des pharmacies qui a la pharmacie est gardé."""
        self.pointage_sokha.check_out = fields.Datetime.now() - timedelta(minutes=1)
        commande = self.vente_amoxicilline(chantrea_sans_pharmacien_manager=self.sokha.id)
        self.assertFalse(commande.chantrea_sans_pharmacien_employe_id)
        commande = self.vente_amoxicilline(chantrea_sans_pharmacien_manager=self.vanna.id)
        self.assertEqual(commande.chantrea_sans_pharmacien_employe_id, self.vanna)

    def test_s90_releve_des_heures_calcule_seulement(self):
        """Les lignes du relevé s'écrivaient à la main avant l'impression (heures faussées pour la paie)."""
        releve = self.env["chantrea.equipe.releve"].with_env(self.en_tant_que(self.manager)).create(
            {"pharmacie_id": self.pp.id, "mois": fields.Date.today().replace(day=1)})
        releve.action_calculer()
        ligne = releve.ligne_ids.filtered(lambda l: l.employee_id == self.sokha)
        with self.assertRaises(AccessError):
            ligne.heures = 300
        with self.assertRaises(AccessError):
            releve.write({"ligne_ids": [(0, 0, {"employee_id": self.dara.id, "heures": 300})]})
        heures = ligne.heures
        releve.action_excel()  # recalculé avant l'export
        self.assertEqual(releve.ligne_ids.filtered(lambda l: l.employee_id == self.sokha).heures, heures)


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Borne(CaissePharmacieCase, HttpCase):
    """Routes de pointage d'Odoo, appelées comme par la borne ou le navigateur."""

    def test_s91_badge_et_bouton_de_pointage_refuses_dans_une_pharmacie(self):
        """Le badge seul (route publique de la borne) pointait sans code ; le bouton de pointage d'Odoo pointait de
        n'importe où."""
        self.dara.barcode = "BADGE-DARA"
        cle = self.pp.company_id.sudo().attendance_kiosk_key
        avant = self.env["hr.attendance"].search_count([("employee_id", "=", self.dara.id)])
        reponse = self.make_jsonrpc_request("/hr_attendance/attendance_barcode_scanned",
                                            {"token": cle, "barcode": "BADGE-DARA"})
        self.assertEqual(reponse, {})
        self.assertEqual(self.env["hr.attendance"].search_count([("employee_id", "=", self.dara.id)]), avant)
        self.authenticate(self.caissier_pp.login, self.caissier_pp.login)
        with self.assertRaises(Exception):
            self.make_jsonrpc_request("/hr_attendance/systray_check_in_out", {})
        self.assertEqual(self.env["hr.attendance"].search_count([("employee_id", "=", self.dara.id)]), avant)
        # La borne : code de validation, pas le PIN de la caisse.
        self.dara.sudo().chantrea_code_validation = "112233"
        self.assertEqual(self.make_jsonrpc_request("/hr_attendance/manual_selection", {
            "token": cle, "employee_id": self.dara.id, "pin_code": "2222"}), {})
        self.assertTrue(self.make_jsonrpc_request("/hr_attendance/manual_selection", {
            "token": cle, "employee_id": self.dara.id, "pin_code": "112233"}))
