"""Sixième audit de sécurité (lot 36, D153) : lien du bot Telegram des pharmacies (lot 34, D152)."""
from odoo.exceptions import AccessError
from odoo.tests import new_test_user, tagged

from .test_lien_telegram import LienTelegramCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot36Alertes(LienTelegramCase):

    def test_s117_lien_lu_par_son_auteur_seulement(self):
        """Odoo 19 ne réserve pas un assistant à son auteur : n'importe quel pharmacien, de n'importe quelle
        pharmacie, lisait les liens encore valables des autres (préparés par eux ou par un manager), les ouvrait
        sur son téléphone et recevait leurs alertes. Chacun ne lit que les liens qu'il a demandés."""
        self.lien(self.pharmacien_pp)
        curieux = new_test_user(self.env, login="pharmacien_curieux_36", groups="chantrea_pharmacie.groupe_pharmacien",
                                company_id=self.sr.company_id.id, company_ids=[(6, 0, self.sr.company_id.ids)])
        Lien = self.env["chantrea.telegram.lien"].with_user(curieux)
        self.assertFalse(Lien.search([]))
        lien = self.env["chantrea.telegram.lien"].search([("user_id", "=", self.pharmacien_pp.id)], limit=1)
        with self.assertRaises(AccessError):
            lien.with_user(curieux).read(["lien"])
        # Ni écrit (un lien vers un autre bot montré à la personne) ni créé à la main.
        with self.assertRaises(AccessError):
            lien.with_user(self.pharmacien_pp).write({"lien": "https://t.me/autre_bot?start=x"})
        with self.assertRaises(AccessError):
            Lien.create({"user_id": self.pharmacien_pp.id, "lien": "https://example.com"})
        # La personne relit le sien.
        self.assertTrue(lien.with_user(self.pharmacien_pp).read(["lien"])[0]["lien"])

    def test_s118_lien_prepare_pour_les_alertes_d_une_autre_pharmacie(self):
        """Le chat est celui du compte : un manager de Phnom Penh qui préparait le lien d'une pharmacienne aussi
        destinataire à Siem Reap l'ouvrait sur son propre téléphone et recevait les alertes de Siem Reap, qu'il ne
        gère pas. Il ne prépare le lien que d'une personne dont il gère toutes les lignes de destinataire."""
        deux = new_test_user(self.env, login="pharmacienne_deux_36", groups="chantrea_pharmacie.groupe_pharmacien",
                             company_id=self.pp.company_id.id,
                             company_ids=[(6, 0, (self.pp.company_id | self.sr.company_id).ids)])
        Destinataire = self.env["chantrea.alerte.destinataire"]
        ligne_pp = Destinataire.create({"pharmacie_id": self.pp.id, "user_id": deux.id})
        Destinataire.create({"pharmacie_id": self.sr.id, "user_id": deux.id})
        manager_pp = new_test_user(self.env, login="manager_pp_36", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        with self.assertRaises(AccessError):
            ligne_pp.with_user(manager_pp).action_lier_telegram()
        manager_deux = new_test_user(
            self.env, login="manager_deux_36", groups="chantrea_pharmacie.groupe_manager",
            company_id=self.pp.company_id.id, company_ids=[(6, 0, (self.pp.company_id | self.sr.company_id).ids)])
        self.assertEqual(ligne_pp.with_user(manager_deux).action_lier_telegram()["res_model"], "chantrea.telegram.lien")
        # Celle qui n'est destinataire qu'à Phnom Penh : le manager de Phnom Penh prépare toujours son lien.
        self.destinataire.with_user(manager_pp).action_lier_telegram()

    def test_s124_stop_arrete_un_chat_saisi_a_la_main(self):
        """/stop ne déliait que les comptes liés par le bot : un chat saisi à la main avant le lot 34 recevait
        toujours les alertes, et seul l'administrateur pouvait l'effacer (champ réservé)."""
        self.destinataire.telegram_chat_id = "31337"
        self.ecrire("/stop", chat=31337)
        self.assertFalse(self.destinataire.sudo().telegram_chat_id)
        self.assertFalse(self.destinataire.telegram_lie)
        self.assertIn("Unlinked", self.envoyes[-1][1])
