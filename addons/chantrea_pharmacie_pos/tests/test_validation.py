"""Code de validation des pharmaciens vérifié par le serveur (D43)."""
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import new_test_user, tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestValidationServeur(VenteCaisseCase):

    def verifier(self, code, utilisateur=None, employe=None, uuid="uuid-test"):
        env = self.en_tant_que(utilisateur or self.caissier_pp)
        return env["hr.employee"].chantrea_verifier_code((employe or self.sokha).id, code, uuid)

    def vente(self, delivrance):
        lot = self.lots[(self.amoxicilline, "LOIN")]
        return self.commande([self.ligne(self.amoxicilline, lot, 1, delivrance["uuid"])], [delivrance])

    def test_code_haché_jamais_lisible(self):
        self.assertTrue(self.sokha.chantrea_code_validation_defini)
        self.assertFalse(self.sokha.chantrea_code_validation, "jamais relu")
        self.assertNotIn("135790", self.sokha.sudo().chantrea_code_validation_hash)
        for utilisateur in (self.caissier_pp, self.pharmacien_pp):
            with self.assertRaises(AccessError):
                self.en_tant_que(utilisateur)["hr.employee"].browse(self.sokha.id).read(["chantrea_code_validation_hash"])
        with self.assertRaises(ValidationError):
            self.sokha.chantrea_code_validation = "1234"
        # Ni dans les données de la caisse.
        champs = self.env["hr.employee"]._load_pos_data_fields(self.caisse)
        self.assertFalse([c for c in champs if "hash" in c or c == "chantrea_code_validation"])

    def test_verification_et_blocage(self):
        resultat = self.verifier("135790")
        self.assertTrue(resultat["ok"])
        self.assertTrue(resultat["jeton"])
        for _essai in range(4):
            self.assertEqual(self.verifier("000000")["erreur"], "code")
        self.assertEqual(self.verifier("000000")["erreur"], "bloque", "5e code faux : bloqué")
        self.assertEqual(self.verifier("135790")["erreur"], "bloque", "même le bon code, pendant 15 minutes")

    def test_appel_reserve_a_la_caisse_de_la_pharmacie(self):
        autre = self.env["hr.employee"].create({"name": "Pharmacien SR", "company_id": self.sr.company_id.id,
                                                "chantrea_pharmacien": True, "chantrea_code_validation": "246802"})
        with self.assertRaises(AccessError):
            self.verifier("246802", employe=autre)
        with self.assertRaises(AccessError):
            self.verifier("135790", employe=self.dara)  # pas pharmacien
        sans_caisse = new_test_user(self.env, login="sans_caisse", groups="base.group_user",
                                    company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        with self.assertRaises(AccessError):
            self.verifier("135790", utilisateur=sans_caisse)

    def test_delivrance_verifiee_par_le_jeton(self):
        commande = self.vente(self.delivrance())
        self.assertTrue(commande.chantrea_delivrance_ids.validation_verifiee)
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)

    def test_delivrance_sans_jeton_ou_jeton_falsifie_signalee(self):
        for delivrance in (self.delivrance(verifiee=False),
                           {**self.delivrance(verifiee=False), "validation_verifiee": True},
                           {**self.delivrance(), "uuid": "autre-uuid"},  # jeton d'une autre délivrance
                           {**self.delivrance(verifiee=False), "jeton_validation": "0" * 64}):
            commande = self.vente(delivrance)
            self.assertFalse(commande.chantrea_delivrance_ids.validation_verifiee)
            self.assertTrue(commande.chantrea_a_verifier)
            self.assertIn("validation code", commande.chantrea_anomalie)
            self.assertFalse(commande.chantrea_delivrance_ids.jeton_validation, "jeton jamais conservé")

    def test_mode_pin_de_la_caisse(self):
        self.env.company.root_id.chantrea_validation_serveur = "non"
        commande = self.vente(self.delivrance(verifiee=False))
        self.assertFalse(commande.chantrea_a_verifier, commande.chantrea_anomalie)
