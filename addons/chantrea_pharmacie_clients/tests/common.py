"""Pharmacie de Phnom Penh, sa caisse et une clinique cliente pro (D67)."""
from odoo import fields
from odoo.tests import new_test_user

from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


class ClientsCase(VenteCaisseCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.clinique = cls.env["res.partner"].create({
            "name": "Clinique Sokha (test)", "is_company": True, "chantrea_client_pro": "clinique",
            "chantrea_plafond_credit": 10.0})
        cls.compte_client = cls.caisse.payment_method_ids.filtered(lambda m: m._chantrea_est_credit())
        # Taux USD/KHR du jour : exigé pour confirmer une facture (chantrea_kh_facture).
        khr = cls.env.ref("base.KHR")
        cls.env["res.currency.rate"].create({"currency_id": khr.id, "name": fields.Date.today(), "rate": 4100,
                                             "company_id": cls.pp.company_id.root_id.id, "chantrea_source": "gdt"})
        cls.gestionnaire_contacts = new_test_user(cls.env, login="contacts_test",
                                                  groups="base.group_user,base.group_partner_manager")

    def vente_a_credit(self, client, quantite=10, **champs):
        lignes = [self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite)]
        total = self.paracetamol.list_price * quantite
        return self.commande(lignes, partner_id=client.id, payment_ids=[[0, 0, {
            "payment_method_id": self.compte_client.id, "amount": total, "name": fields.Datetime.now()}]], **champs)
