"""Sécurité de la caisse : failles trouvées au second audit (lot 16, docs/pharmacy/AUDIT_SECURITE.md)."""
from odoo.exceptions import AccessError
from odoo.tests import new_test_user, tagged

from .common import ClientsCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditCaisse(ClientsCase):

    def test_comptage_de_la_session_ecrit_par_la_caisse(self):
        """S23 : le caissier n'efface pas un écart de caisse et ne change pas le responsable."""
        session = self.session.with_user(self.caissier_pp)
        for champs in ({"chantrea_ecart_signale": False, "chantrea_ecart_valeur": 0},
                       {"chantrea_responsable_id": self.sokha.id}, {"chantrea_fond_khr": 999999}):
            with self.assertRaises(AccessError):
                session.write(champs)

    def test_medicaments_recents_d_une_autre_pharmacie(self):
        """S24 : l'historique des médicaments d'un patient ne se lit que dans ses propres pharmacies."""
        patient = self.env["res.partner"].create({"name": "Patient (test)"})
        self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 4)], partner_id=patient.id)
        self.assertTrue(patient.with_user(self.caissier_pp).chantrea_medicaments_recents)
        caissier_sr = new_test_user(self.env, login="caissier_sr_audit", groups="chantrea_pharmacie.groupe_assistant",
                                    company_id=self.sr.company_id.id, company_ids=[(6, 0, self.sr.company_id.ids)])
        patient.invalidate_recordset()
        self.assertFalse(patient.with_user(caissier_sr).chantrea_medicaments_recents)
        employe = new_test_user(self.env, login="employe_audit", groups="base.group_user")
        with self.assertRaises(AccessError):
            patient.with_user(employe).read(["chantrea_medicaments_recents"])

    def test_tarif_pro_applique_a_un_patient(self):
        """S26 : un tarif pro utilisé pour un client qui ne l'a pas est signalé."""
        tarif = self.env["product.pricelist"].create({"name": "Clinic prices (test)", "chantrea_tarif_pro": True})
        patient = self.env["res.partner"].create({"name": "Walk-in (test)"})
        commande = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 4)],
                                 partner_id=patient.id, pricelist_id=tarif.id)
        self.assertIn("Professional pricelist", commande.chantrea_anomalie or "")

    def test_relances_et_releve(self):
        """S27 : le niveau de relance est tenu par la tâche planifiée ; le relevé n'est pas pour un caissier."""
        with self.assertRaises(AccessError):
            self.clinique.with_user(self.pharmacien_pp).write({"chantrea_relance_niveau": 3})
        rapport = self.env.ref("chantrea_pharmacie_clients.action_rapport_releve")
        self.assertIn(self.env.ref("chantrea_pharmacie.groupe_pharmacien"), rapport.group_ids)

    def test_r9_responsable_confirme_par_son_code(self):
        """R9 : le responsable d'un écart se confirme par son code, vérifié par le serveur ; le caissier ne l'écrit pas."""
        session = self.session.with_user(self.caissier_pp)
        self.dara.sudo().chantrea_code_validation = "424242"
        self.assertEqual(session.chantrea_confirmer_cloture(self.dara.id, "000000"), {"ok": False, "erreur": "code"})
        self.assertFalse(self.session.chantrea_responsable_verifie)
        employe_sr = self.env["hr.employee"].create({"name": "Employé SR", "company_id": self.sr.company_id.id,
                                                     "chantrea_code_validation": "555555"})
        with self.assertRaises(AccessError):
            session.chantrea_confirmer_cloture(employe_sr.id, "555555")
        self.assertEqual(session.chantrea_confirmer_cloture(self.dara.id, "424242"), {"ok": True})
        self.assertEqual((self.session.chantrea_responsable_id, self.session.chantrea_responsable_verifie),
                         (self.dara, True))
        self.session.employee_id = self.sokha
        session.chantrea_enregistrer_comptage(0, 0)
        self.assertEqual(self.session.chantrea_responsable_id, self.dara, "le responsable confirmé n'est pas remplacé")
        with self.assertRaises(AccessError):
            session.write({"chantrea_responsable_verifie": False})
