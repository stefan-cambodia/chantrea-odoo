"""Tour de caisse des commandes à distance (lot 19), dans Chrome (image de test)."""
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import CaissePharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestToursDistance(CaissePharmacieCase, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("auth_totp.policy", "optional")
        new_test_user(cls.env, login="tour_distance", groups="chantrea_pharmacie.groupe_assistant",
                      company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)],
                      lang="en_US", tz="Asia/Phnom_Penh")
        # KHQR configuré avant l'ouverture de la session ; « vérifié par Bakong » = vérification du serveur.
        cls.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        cls.pp.action_configurer_khqr()
        methode = cls.pp.chantrea_khqr_methode_ids.filtered(lambda m: not m.chantrea_khqr_riels)
        Commande = cls.env["chantrea.commande.distance"]
        cls.nouvelle = Commande.create({
            "pharmacie_id": cls.pp.id, "demande": "Paracetamol for my child",
            "partner_id": cls.env["res.partner"].create({"name": "Sophea (tour)", "phone": "011 222 333"}).id})
        cls.payee = Commande.create({
            "pharmacie_id": cls.pp.id,
            "partner_id": cls.env["res.partner"].create({"name": "Chan (tour)", "phone": "011 222 444"}).id})
        cls.payee.action_preparer()
        cls.payee.chantrea_caisse_prete([{"product_id": cls.paracetamol.id, "qty": 10, "price_unit": 0.05,
                                          "lot": cls.lots[(cls.paracetamol, "LOIN")].name}], cls.caisse.id)
        md5 = cls.payee.khqr_md5
        cls.assertTrue(cls, md5)
        cls.env["chantrea.khqr.verification"].create({
            "md5": md5, "hash": "h-tour", "montant": 0.5, "devise_id": cls.env.ref("base.USD").id,
            "methode_id": methode.id})
        cls.payee.write({"paye": True, "paiement_verifie": True})

    def test_preparer_puis_remettre(self):
        self.start_tour(f"/pos/ui/{self.caisse.id}", "ChantreaDistance", login="tour_distance")
        self.env.invalidate_all()  # écrit par le navigateur
        self.assertEqual(self.nouvelle.state, "prete")
        self.assertEqual(self.nouvelle.ligne_ids.product_id, self.paracetamol)
        self.assertEqual(self.nouvelle.ligne_ids.quantite, 10)
        self.assertTrue(self.nouvelle.ligne_ids.lot_nom, "lot FEFO choisi à la préparation")
        self.assertEqual(self.payee.state, "remise")
        vente = self.payee.pos_order_id
        self.assertEqual(vente.state, "paid")
        self.assertEqual(vente.lines.pack_lot_ids.lot_name, self.lots[(self.paracetamol, "LOIN")].name)
        self.assertEqual(vente.payment_ids.chantrea_khqr_etat, "bakong")
