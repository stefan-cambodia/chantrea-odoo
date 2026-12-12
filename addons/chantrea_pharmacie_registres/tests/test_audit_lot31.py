"""Quatrième audit de sécurité (lot 31, D132) : équilibrage du stock entre pharmacies (lot 26). Une attaque par test,
jouée avec les droits de l'attaquant (appel direct des méthodes publiques, comme par RPC)."""
from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests import new_test_user, tagged

from .test_equilibrage import EquilibrageCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot31Equilibrage(EquilibrageCase):

    def setUp(self):
        super().setUp()
        self.amoxicilline_a_equilibrer()
        self.recalculer()
        self.proposee = self.proposition()
        self.manager_pp = new_test_user(
            self.env, login="manager_pp_31", groups="chantrea_pharmacie.groupe_manager",
            company_id=self.pp.company_id.id, company_ids=[(6, 0, self.pp.company_id.ids)])

    def test_s71_societes_de_la_proposition_tenues_par_l_application(self):
        """Un manager de Phnom Penh seulement réécrivait la société de destination gardée sur la proposition, puis la
        validait : sortie du stock d'une pharmacie qu'il n'a pas (S20). Sociétés, valeur, chaîne du froid, gains et
        transferts ne s'écrivent plus à la main ; la validation lit les pharmacies elles-mêmes."""
        du_manager = self.proposee.with_env(self.en_tant_que(self.manager))
        for valeurs in ({"destination_company_id": self.pp.company_id.id}, {"chaine_froid": False},
                        {"valeur": 1.0}, {"achat_evite": 1000.0}, {"picking_ids": [(5, 0, 0)]}):
            with self.assertRaises(AccessError):
                du_manager.write(valeurs)
        # Même si la société gardée était faussée, le manager d'une seule pharmacie ne valide pas.
        self.proposee.sudo().destination_company_id = self.pp.company_id
        with self.assertRaises(AccessError):
            self.proposee.with_env(self.en_tant_que(self.manager_pp)).action_valider()
        self.assertEqual(self.proposee.state, "proposee")

    def test_s71_lignes_par_le_formulaire_seulement(self):
        """Lignes de la proposition : seule la quantité d'une ligne existante change (pas d'ajout ni de suppression)."""
        du_manager = self.proposee.with_env(self.en_tant_que(self.manager))
        for commande in ([(2, self.proposee.ligne_ids[0].id)], [(5, 0, 0)],
                         [(0, 0, {"motif": "surstock", "product_id": self.diazepam.id, "quantite": 5})]):
            with self.assertRaises(AccessError):
                du_manager.write({"ligne_ids": commande})

    def test_s72_transfert_rattache_a_la_main(self):
        """Un caissier rattachait un transfert à n'importe quelle proposition, puis l'annulait (proposition
        « annulée », un refus reproposé) ou le validait (proposition « reçue » avec ses gains)."""
        caissier = self.en_tant_que(self.caissier_pp)
        type_interne = self.pp.warehouse_id.int_type_id
        valeurs = {"picking_type_id": type_interne.id, "location_id": type_interne.default_location_src_id.id,
                   "location_dest_id": type_interne.default_location_dest_id.id,
                   "chantrea_equilibrage_id": self.proposee.id}
        with self.assertRaises(AccessError):
            self.env["stock.picking"].with_env(caissier).create(valeurs)
        valeurs.pop("chantrea_equilibrage_id")
        transfert = self.env["stock.picking"].with_env(caissier).create(valeurs)
        with self.assertRaises(AccessError):
            transfert.chantrea_equilibrage_id = self.proposee
        # Une proposition en attente n'a pas de transfert à suivre : rien ne change si l'un lui est rattaché.
        transfert.sudo().chantrea_equilibrage_id = self.proposee
        transfert.action_cancel()
        self.assertEqual(self.proposee.state, "proposee")

    def test_s73_retour_ou_copie_pas_compte_comme_recu(self):
        """Le lien vers la proposition était recopié : un retour de la réception comptait comme reçu."""
        du_manager = self.proposee.with_env(self.en_tant_que(self.manager))
        du_manager.action_valider()
        reception = self.proposee.picking_ids.filtered(lambda p: p.company_id == self.sr.company_id)
        self.assertFalse(reception.copy().chantrea_equilibrage_id)

    def test_s74_pharmacien_ne_voit_pas_les_chiffres_de_l_autre_pharmacie(self):
        """R6 : un pharmacien de Siem Reap lisait le stock, les ventes par jour et le coût de Phnom Penh sur les
        propositions entre les deux pharmacies."""
        pharmacien_sr = new_test_user(
            self.env, login="pharmacien_sr_31", groups="chantrea_pharmacie.groupe_pharmacien",
            company_id=self.sr.company_id.id, company_ids=[(6, 0, self.sr.company_id.ids)])
        env = self.en_tant_que(pharmacien_sr)
        self.assertFalse(env["chantrea.equilibrage.ligne"].search_read([], ["stock_source", "vendu_jour_source",
                                                                           "cout"]))
        with self.assertRaises(AccessError):
            self.proposee.ligne_ids.with_env(env).read(["stock_source"])

    def test_s75_recalcul_d_un_manager_de_certaines_pharmacies(self):
        """« Recompute » par un manager de Phnom Penh seulement supprimait les propositions vers Siem Reap sans les
        refaire."""
        self.Equilibrage.with_env(self.en_tant_que(self.manager_pp)).action_recalculer()
        self.assertTrue(self.proposee.exists(), "paire Phnom Penh → Siem Reap : pas à lui de la refaire")

    def test_s76_garde_de_la_source_et_stupefiants_a_la_validation(self):
        """Une ligne sans lot acceptait toute quantité (plus que l'excédent, sous la garde des 30 jours) ; la validation
        ne revérifiait ni la liaison des pharmacies ni les stupéfiants."""
        du_manager = self.proposee.with_env(self.en_tant_que(self.manager))
        ligne = du_manager.ligne_ids.filtered(lambda l: not l.lot_id)
        with self.assertRaises(UserError):
            ligne.quantite = 10 ** 6
        self.sr.approvisionnee_par_ids = False  # plus reliées depuis le calcul
        with self.assertRaises(UserError):
            du_manager.action_valider()
        self.sr.approvisionnee_par_ids = self.pp
        self.amoxicilline.product_tmpl_id.chantrea_delivrance = "stupefiant"  # classé stupéfiant depuis
        with self.assertRaises(UserError):
            du_manager.action_valider()

    def test_s77_echec_de_l_equilibrage_n_annule_pas_les_peremptions(self):
        """Le calcul de l'équilibrage tournait dans la tâche des péremptions : un échec annulait les alertes et la
        quarantaine de toutes les pharmacies."""
        Equilibrage = type(self.env["chantrea.equilibrage"])
        with patch.object(Equilibrage, "_chantrea_recalculer", side_effect=ValueError("panne")), \
                self.assertLogs("odoo.addons.chantrea_pharmacie_registres.models.peremption", "ERROR"):
            self.env["chantrea.pharmacie"]._cron_peremptions()
