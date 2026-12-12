"""Quatrième audit de sécurité (lot 31, D132) : « Transfer instead » sur une demande de prix (lot 26, D124)."""
from odoo.tests import new_test_user, tagged

from .test_equilibrage import TestTransfertPlutotQuAchat


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Transfert(TestTransfertPlutotQuAchat):
    # Les tests du lot 26 ne sont pas rejoués ici.
    test_pharmacien_demande_le_manager_valide = test_manager_valide_aussitot = None
    test_pas_de_transfert_sans_pharmacie_reliee = None

    def test_s99_meme_surplus_demande_deux_fois(self):
        """Deux demandes de prix (ou deux lignes du même produit) réclamaient le même surplus de Siem Reap tant que
        la première proposition n'était pas validée : Siem Reap promettait deux fois ses 200 comprimés."""
        self.pp.approvisionnee_par_ids = self.sr
        self.stock(self.sr, 200)
        deux_lignes = [(self.medicament, 150, 0.5, None), (self.medicament, 150, 0.5, None)]
        premiere = self.commande(self.grossiste_a, deux_lignes, utilisateur=self.pharmacien_pp)
        premiere.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_transferer()
        self.assertEqual(sum(premiere.sudo().chantrea_equilibrage_ids.ligne_ids.mapped("quantite")), 200)
        seconde = self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)], utilisateur=self.pharmacien_pp)
        self.assertFalse(seconde.order_line.chantrea_transfert_quantite, "déjà promis à la première demande")

    def test_s99_manager_d_une_seule_pharmacie(self):
        """Un manager de Phnom Penh seulement, qui demande un transfert depuis Siem Reap : la validation aussitôt
        échouait (AccessError) et annulait la demande. Elle attend maintenant un manager des deux pharmacies."""
        manager_pp = new_test_user(self.env, login="manager_pp_achats31", groups="chantrea_pharmacie.groupe_manager",
                                   company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])
        self.pp.approvisionnee_par_ids = self.sr
        self.stock(self.sr, 200)
        commande = self.commande(self.grossiste_a, [(self.medicament, 100, 0.5, None)], utilisateur=manager_pp)
        action = commande.with_env(self.en_tant_que(manager_pp)).action_chantrea_transferer()
        self.assertEqual(action["tag"], "soft_reload")
        self.assertEqual(commande.sudo().chantrea_equilibrage_ids.state, "proposee")
