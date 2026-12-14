"""Cinquième audit de sécurité (lot 33, D147) : constats des lots 23 à 32 rejoués contre le code récent."""
from unittest.mock import patch

from odoo.tests import new_test_user, tagged

from odoo.addons.chantrea_pharmacie_alertes.tests.test_alertes import AlertesCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Alertes(AlertesCase):

    def test_s111_resume_avec_les_droits_du_destinataire(self):
        """Le résumé quotidien était construit avec l'utilisateur de la tâche planifiée : les points réservés aux
        managers (prix et déstockage à valider) n'y suivaient pas le rôle du destinataire. Il est construit avec
        les droits de chacun, dans sa langue."""
        manager = new_test_user(self.env, login="manager_resume", groups="chantrea_pharmacie.groupe_manager",
                                email="manager.resume@example.com", company_id=self.pp.company_id.id,
                                company_ids=[(6, 0, self.pp.company_id.ids)])
        self.env["chantrea.alerte.destinataire"].create({"pharmacie_id": self.pp.id, "user_id": manager.id})
        self.pp.company_id.root_id.chantrea_alertes_resume_heure = 0.0
        Pharmacie = type(self.env["chantrea.pharmacie"])
        vus = []
        origine = Pharmacie._alertes_lignes_resume

        def lignes(pharmacie):
            vus.append((pharmacie.env.user, pharmacie.env.su, pharmacie.env.company))
            return origine(pharmacie)

        with patch.object(Pharmacie, "_alertes_lignes_resume", lignes):
            self.env["chantrea.pharmacie"]._cron_chantrea_resume_quotidien()
        self.assertCountEqual([u for u, _su, _s in vus], self.pharmacien_pp | manager)
        self.assertFalse(any(su for _u, su, _s in vus), "sans les droits du super-utilisateur")
        self.assertEqual({s for _u, _su, s in vus}, {self.pp.company_id})
