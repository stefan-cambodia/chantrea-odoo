from datetime import timedelta

from odoo import fields
from odoo.tests import HttpCase, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursEquipes(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        cls.caissier_pp.write({"lang": "en_US", "tz": "Asia/Phnom_Penh"})
        cls.vanna = cls.env["hr.employee"].create({
            "name": "Vanna (manager test)", "company_id": cls.mere.id, "user_id": cls.manager.id,
            "chantrea_code_validation": "246802"})
        cls.dara.chantrea_code_validation = "112233"
        cls.pointage_sokha.check_out = fields.Datetime.now() - timedelta(minutes=1)
        cls.pointage_dara.unlink()  # la caisse lui propose de pointer

    def test_pointage_et_accord_du_manager(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaEquipes", login=self.caissier_pp.login)
        self.env.invalidate_all()
        pointage = self.env["hr.attendance"].search([("employee_id", "=", self.dara.id)])
        self.assertEqual((pointage.in_mode, bool(pointage.check_out)), ("kiosk", False))
        vente = self.env["pos.order"].search([("config_id", "=", self.caisse.id)], order="id desc", limit=1)
        self.assertEqual(vente.lines.product_id, self.amoxicilline)
        self.assertEqual(vente.chantrea_sans_pharmacien_employe_id, self.vanna)
        self.assertEqual(vente.chantrea_sans_pharmacien_motif, "Emergency")
        self.assertTrue(vente.chantrea_sans_pharmacien_verifie, "code du manager vérifié par le serveur")
        self.assertIn("allowed by Vanna (manager test) (Emergency)", vente.chantrea_anomalie)

    def test_hors_ligne_pointage_refuse_et_accord_au_pin_de_la_caisse(self):
        """Réseau coupé : pas de pointage (renvoi à la borne) ; sans pharmacien, le manager approuve au PIN de la
        caisse, le serveur ne peut pas vérifier son code : la vente est gardée et signalée (D10, D104)."""
        # Le PIN de la caisse n'existe hors ligne que pour un employé chargé par la caisse : un manager employé de la
        # pharmacie (Sokha), pas celui de la société mère (Vanna), que la caisse ne charge pas.
        self.env.ref("chantrea_pharmacie.groupe_manager").user_ids = [(4, self.pharmacien_pp.id)]
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaEquipesHorsLigne", login=self.caissier_pp.login)
        self.env.invalidate_all()
        self.assertFalse(self.env["hr.attendance"].search([("employee_id", "=", self.dara.id)]))
        vente = self.env["pos.order"].search([("config_id", "=", self.caisse.id)], order="id desc", limit=1)
        self.assertEqual(vente.chantrea_sans_pharmacien_employe_id, self.sokha)
        self.assertEqual(vente.chantrea_sans_pharmacien_motif, "Emergency OFF")
        self.assertFalse(vente.chantrea_sans_pharmacien_verifie)
        self.assertIn("without the server checking", vente.chantrea_anomalie)
        self.assertTrue(vente.chantrea_a_verifier)

    def test_borne_de_pointage(self):
        """Borne d'une pharmacie : code de validation exigé même si la borne était réglée sans PIN (pas le PIN de la
        caisse, audit du lot 31), 5 codes faux bloquent 15 minutes."""
        societe = self.pp.company_id
        # Réglage écrit en SQL : la société d'une pharmacie le refuse (UserError), une base ancienne a pu l'avoir.
        self.env.cr.execute("UPDATE res_company SET attendance_kiosk_use_pin = FALSE WHERE id = %s", [societe.id])
        societe.invalidate_recordset(["attendance_kiosk_use_pin"])

        def pointer(pin):
            return self.make_jsonrpc_request("/hr_attendance/manual_selection", {
                "token": societe.attendance_kiosk_key, "employee_id": self.dara.id, "pin_code": pin})

        Pointage = self.env["hr.attendance"]
        for _essai in range(5):
            self.assertFalse(pointer("9999"))
        self.assertFalse(pointer("112233"), "bloqué 15 minutes, même avec le bon code")
        self.assertFalse(Pointage.search([("employee_id", "=", self.dara.id)]))
        self.dara.sudo().chantrea_pin_bloque_jusqu = fields.Datetime.now() - timedelta(seconds=1)
        self.assertFalse(pointer("2222"), "le PIN de la caisse ne pointe pas")
        self.assertTrue(pointer("112233"))
        self.assertTrue(Pointage.search([("employee_id", "=", self.dara.id), ("check_out", "=", False)]))
