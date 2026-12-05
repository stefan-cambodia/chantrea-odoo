"""Commandes à distance à la caisse (lot 19, D97 à D100)."""
from odoo import api, fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Lus par la caisse (pos.config est chargé en entier).
    chantrea_distance_regle = fields.Selection(related="company_id.root_id.chantrea_distance_regle")
    chantrea_frais_livraison_id = fields.Many2one(
        "product.product", string="Delivery fee product", compute="_compute_chantrea_frais_livraison_id")

    def _compute_chantrea_frais_livraison_id(self):
        produit = self.env.ref("chantrea_pharmacie_distance.produit_frais_livraison", raise_if_not_found=False)
        for config in self:
            config.chantrea_frais_livraison_id = produit


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_commande_distance_id = fields.Many2one("chantrea.commande.distance", string="Remote order",
                                                    readonly=True, index="btree_not_null")
    # Commande à distance rechargée à la caisse (identifiant) : le serveur en fait chantrea_commande_distance_id.
    chantrea_commande_distance = fields.Integer(string="Remote order (till)", copy=False)

    @api.model
    def _process_order(self, order, existing_order):
        numero = order.get("chantrea_commande_distance")
        commande = self.env["chantrea.commande.distance"].browse(int(numero)).exists() if numero else False
        session = self.env["pos.session"].browse(order.get("session_id") or [])
        # Seulement une commande prête de la pharmacie de cette caisse.
        order["chantrea_commande_distance_id"] = commande.id if (
            commande and commande.state in ("prete", "en_route")
            and commande.pharmacie_id == session.config_id.chantrea_pharmacie_id) else False
        return super()._process_order(order, existing_order)

    def _process_saved_order(self, draft):
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self.chantrea_commande_distance_id:
            self.chantrea_commande_distance_id.sudo()._depuis_vente(self)
        return resultat
