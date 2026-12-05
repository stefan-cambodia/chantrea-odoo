"""Un assureur, une carte de patient et des ventes en tiers payant à Phnom Penh (lot 17)."""
from datetime import timedelta

from odoo import fields

from odoo.addons.chantrea_pharmacie_clients.tests.common import ClientsCase


class TiersCase(ClientsCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.assureur = cls.env["res.partner"].create({"name": "Angkor Insurance (test)", "is_company": True,
                                                      "email": "claims@insurance.test"})
        cls.tiers = cls.env["chantrea.tiers.payant"].create({
            "name": "Angkor Insurance (test)", "partner_id": cls.assureur.id, "taux": 80.0, "delai_paiement": 30})
        cls.patient = cls.env["res.partner"].create({"name": "Sok Dara (adherent test)"})
        cls.carte = cls.env["chantrea.adhesion"].create({
            "partner_id": cls.patient.id, "tiers_id": cls.tiers.id, "numero": "AI-0001",
            "date_debut": fields.Date.today() - timedelta(days=30), "date_fin": fields.Date.today() + timedelta(days=300)})
        cls.methode_tiers = cls.caisse.payment_method_ids.filtered("chantrea_tiers_payant")
        cls.thermometre = cls.env["product.product"].create({
            "name": "Thermometer (test)", "list_price": 2.0, "available_in_pos": True, "taxes_id": [(5, 0, 0)]})

    def vente_tiers(self, part, quantite=20, carte=None, patient=None, **champs):
        """Paracétamol (0,05 $) : « part » payée par le tiers, le reste en espèces."""
        lignes = [self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite)]
        total = self.paracetamol.list_price * quantite
        paiements = [[0, 0, {"payment_method_id": self.methode_tiers.id, "amount": part,
                             "name": fields.Datetime.now()}]]
        if total - part > 0:
            paiements.append([0, 0, {"payment_method_id": self.especes.id, "amount": round(total - part, 2),
                                     "name": fields.Datetime.now()}])
        return self.commande(lignes, partner_id=(patient or self.patient).id, payment_ids=paiements,
                             chantrea_carte=(carte or self.carte).id, **champs)

    def cloturer(self):
        session = self.session
        session.post_closing_cash_details(session.get_closing_control_data()["default_cash_details"]["amount"])
        resultat = session.close_session_from_ui()
        self.assertTrue(resultat.get("successful"), resultat)
        return session
