"""Cinquième audit de sécurité (lot 33, D147) : S25 (fidélité, audit du lot 16) rejouée contre le code récent. Une
attaque par test, jouée avec les droits de l'attaquant (appel direct des méthodes publiques, comme par RPC)."""
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Fidelite(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.thermometre = cls.env["product.template"].create({
            "name": "Thermometer (audit)", "list_price": 2.50, "available_in_pos": True,
            "taxes_id": [(5, 0, 0)]}).product_variant_id
        cls.programme = cls.env["loyalty.program"].create({
            "name": "Pharmacy points (audit)", "program_type": "loyalty", "trigger": "auto", "applies_on": "both",
            "pos_ok": True, "sale_ok": False,
            "rule_ids": [(5, 0, 0), (0, 0, {"reward_point_mode": "money", "reward_point_amount": 10})],
            "reward_ids": [(5, 0, 0), (0, 0, {"reward_type": "discount", "discount": 10, "discount_mode": "percent",
                                              "discount_applicability": "order", "required_points": 1000})]})
        cls.patient = cls.env["res.partner"].create({"name": "Patient (audit fidélité)"})
        cls.ami = cls.env["res.partner"].create({"name": "Ami du caissier (audit)"})
        cls.carte_ami = cls.env["loyalty.card"].create({"program_id": cls.programme.id, "partner_id": cls.ami.id,
                                                       "points": 0})

    def confirmer(self, vente, carte, points):
        """Appel de la caisse après la synchronisation (pos_loyalty), fait ici par RPC par le caissier."""
        return vente.with_env(self.en_tant_que(self.caissier_pp)).confirm_coupon_programs({str(carte.id): {
            "points": points, "program_id": self.programme.id, "coupon_id": carte.id, "barcode": carte.code,
            "partner_id": carte.partner_id.id}})

    def test_s110_points_de_fidelite_envoyes_par_la_caisse(self):
        """pos_loyalty ajoute à une carte les points que la caisse annonce : un caissier créditait 100 000 points à
        la carte d'un ami (puis des récompenses gratuites) sur une vente de médicaments, plusieurs fois sur la même
        vente, ou les points de la vente d'un autre client. Le serveur plafonne aux points que la vente rapporte
        (hors médicaments et déstockage, D70), sur la carte du client de la vente."""
        medicaments = self.commande([self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], 10)],
                                    partner_id=self.ami.id)
        self.confirmer(medicaments, self.carte_ami, 100_000)
        self.assertEqual(self.carte_ami.points, 0, "une vente de médicaments ne rapporte rien")
        valeurs = {"uuid": "audit-thermometre", "product_id": self.thermometre.id, "qty": 2, "price_unit": 2.5,
                   "price_subtotal": 5.0, "price_subtotal_incl": 5.0, "tax_ids": []}
        vente = self.commande([(valeurs, None)], partner_id=self.ami.id)
        self.confirmer(vente, self.carte_ami, 100_000)
        self.assertEqual(self.carte_ami.points, 50, "5 $ de produits hors médicaments × 10 points")
        self.confirmer(vente, self.carte_ami, 50)
        self.assertEqual(self.carte_ami.points, 50, "une seule fois par vente")
        # Vente au patient : ses points ne vont pas sur la carte de l'ami.
        autre = self.commande([(dict(valeurs, uuid="audit-thermometre-2"), None)], partner_id=self.patient.id)
        self.confirmer(autre, self.carte_ami, 50)
        self.assertEqual(self.carte_ami.points, 50, "pas sur la carte d'un autre client")
