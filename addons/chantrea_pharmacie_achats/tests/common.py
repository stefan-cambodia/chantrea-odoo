"""Médicaments, fournisseurs et commandes communs aux tests des achats (lot 15)."""
from odoo.addons.chantrea_pharmacie.tests.common import PharmacieCase


class AchatsCase(PharmacieCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.medicament = cls.env["product.template"].create({
            "name": "Amlodipine 5 mg (test)", "chantrea_medicament": True, "is_storable": True,
            "list_price": 1.0, "taxes_id": [(5, 0, 0)], "supplier_taxes_id": [(5, 0, 0)],
        }).product_variant_id
        cls.boite = cls.env["uom.uom"].create({
            "name": "Box of 30 (test)", "relative_factor": 30, "relative_uom_id": cls.medicament.uom_id.id})
        cls.grossiste_a = cls.env["res.partner"].create({"name": "Wholesaler A (test)", "is_company": True})
        cls.grossiste_b = cls.env["res.partner"].create({"name": "Wholesaler B (test)", "is_company": True})
        cls.mere.write({"chantrea_achat_marge_min": 0.0, "chantrea_achat_ecart_prix": 5.0})

    def commande(self, fournisseur, lignes, pharmacie=None, utilisateur=None):
        """Demande de prix dans une pharmacie : lignes (produit, quantité, prix, unité ou None)."""
        pharmacie = pharmacie or self.pp
        env = self.en_tant_que(utilisateur) if utilisateur else self.env
        commande = env["purchase.order"].with_company(pharmacie.company_id).create({
            "partner_id": fournisseur.id, "company_id": pharmacie.company_id.id,
            "picking_type_id": pharmacie.warehouse_id.in_type_id.id,
            "order_line": [(0, 0, {"product_id": produit.id, "product_qty": quantite, "price_unit": prix,
                                   "product_uom_id": (unite or produit.uom_id).id})
                           for produit, quantite, prix, unite in lignes],
        })
        # Le prix saisi, comme à l'écran (Odoo remplace sinon le prix donné à la création par le tarif).
        for ligne, (_produit, _quantite, prix, _unite) in zip(commande.order_line, lignes):
            ligne.write({"price_unit": prix, "technical_price_unit": prix})
        return commande

    def confirmer(self, commande, utilisateur=None):
        """Confirmation par un manager ; prix acceptés si l'assistant de marge s'ouvre."""
        commande = commande.with_env(self.en_tant_que(utilisateur or self.manager))
        action = commande.button_confirm()
        if isinstance(action, dict) and action.get("res_model") == "chantrea.confirmation.prix":
            assistant = commande.env["chantrea.confirmation.prix"].browse(action["res_id"])
            assistant.accepte = True
            assistant.action_confirmer()
        return commande
