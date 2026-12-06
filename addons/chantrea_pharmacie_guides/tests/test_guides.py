"""Guides des pharmacies (D110) : chaque rôle n'ouvre que ses guides, dans sa langue ; lien dans la caisse."""
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase

from ..controllers.guides import GUIDES, LANGUES


@tagged("post_install", "-at_install", "chantrea")
class TestGuides(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        cls.env["res.lang"]._activate_lang("km_KH")

        def utilisateur(login, groupes, langue="en_US"):
            return new_test_user(cls.env, login=login, groups=groupes, lang=langue)

        cls.caissier = utilisateur("guide_caissier", "chantrea_pharmacie.groupe_assistant", "km_KH")
        cls.pharmacien = utilisateur("guide_pharmacien", "chantrea_pharmacie.groupe_pharmacien")
        cls.manager = utilisateur("guide_manager", "chantrea_pharmacie.groupe_manager")
        cls.administrateur = utilisateur("guide_admin", "base.group_system")
        cls.interne = utilisateur("guide_interne", "base.group_user")

    def ouvrir(self, utilisateur, chemin):
        self.authenticate(utilisateur.login, utilisateur.login)
        return self.url_open(chemin, allow_redirects=False)

    def test_pdf_presents(self):
        """Les 16 PDF (guide et fiche, quatre rôles, deux langues) sont dans le module."""
        from odoo.tools import file_path
        for role in GUIDES:
            for langue in LANGUES:
                for prefixe in ("", "fiche_"):
                    with self.subTest(fichier=f"{prefixe}{role}_{langue}.pdf"):
                        self.assertTrue(file_path(f"chantrea_pharmacie_guides/guides/{prefixe}{role}_{langue}.pdf"))

    def test_chaque_role_ses_guides(self):
        attendus = {
            self.caissier: {"caissier"},
            self.pharmacien: {"caissier", "pharmacien"},
            self.manager: {"caissier", "pharmacien", "manager"},
            self.administrateur: set(GUIDES),
            self.interne: set(),
        }
        for utilisateur, permis in attendus.items():
            for role in GUIDES:
                with self.subTest(utilisateur=utilisateur.login, role=role):
                    reponse = self.ouvrir(utilisateur, f"/chantrea_pharmacie/guide/{role}?langue=en")
                    if role in permis:
                        self.assertEqual(reponse.status_code, 200)
                        self.assertEqual(reponse.headers["Content-Type"], "application/pdf")
                        self.assertTrue(reponse.content.startswith(b"%PDF"))
                    else:
                        self.assertEqual(reponse.status_code, 403)

    def test_langue_de_l_utilisateur(self):
        reponse = self.ouvrir(self.caissier, "/chantrea_pharmacie/guide/caissier")
        self.assertIn("caissier_km.pdf", reponse.headers["Content-Disposition"])
        reponse = self.ouvrir(self.pharmacien, "/chantrea_pharmacie/guide/pharmacien")
        self.assertIn("pharmacien_en.pdf", reponse.headers["Content-Disposition"])
        reponse = self.ouvrir(self.caissier, "/chantrea_pharmacie/guide/caissier/fiche?langue=en")
        self.assertEqual(reponse.status_code, 200)
        self.assertIn("fiche_caissier_en.pdf", reponse.headers["Content-Disposition"])
        reponse = self.ouvrir(self.caissier, "/chantrea_pharmacie/guide/caissier?langue=xx")
        self.assertIn("caissier_km.pdf", reponse.headers["Content-Disposition"], "langue inconnue : celle de l'utilisateur")

    def test_role_inconnu_et_sans_connexion(self):
        self.assertEqual(self.ouvrir(self.administrateur, "/chantrea_pharmacie/guide/inconnu").status_code, 403)
        self.authenticate(None, None)
        reponse = self.url_open("/chantrea_pharmacie/guide/caissier", allow_redirects=False)
        self.assertIn(reponse.status_code, (302, 303))
        self.assertIn("/web/login", reponse.headers["Location"])

    def test_page_des_guides(self):
        reponse = self.ouvrir(self.pharmacien, "/chantrea_pharmacie/guides")
        self.assertEqual(reponse.status_code, 200)
        self.assertIn(b"chantrea-guide-caissier", reponse.content)
        self.assertIn(b"chantrea-guide-pharmacien", reponse.content)
        self.assertNotIn(b"chantrea-guide-manager", reponse.content)
        self.assertEqual(self.ouvrir(self.interne, "/chantrea_pharmacie/guides").status_code, 403)
        # Page dans la langue de l'utilisateur (libellés traduits, guide khmer en premier).
        reponse = self.ouvrir(self.caissier, "/chantrea_pharmacie/guides")
        self.assertIn('lang="km"'.encode(), reponse.content)
        self.assertLess(reponse.content.index(b"/caissier?langue=km"), reponse.content.index(b"/caissier?langue=en"))

    def test_menu_visible_par_role(self):
        menu = self.env.ref("chantrea_pharmacie_guides.menu_guides")
        for utilisateur, visible in ((self.caissier, True), (self.administrateur, True), (self.interne, False)):
            with self.subTest(utilisateur=utilisateur.login):
                menus = self.env["ir.ui.menu"].with_user(utilisateur)._visible_menu_ids()
                self.assertEqual(menu.id in menus, visible)


@tagged("post_install", "-at_install", "chantrea")
class TestGuideCaisse(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        cls.caissier_pp.write({"lang": "en_US", "tz": "Asia/Phnom_Penh"})

    def test_lien_dans_la_caisse(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaGuideCaisse", login=self.caissier_pp.login)
