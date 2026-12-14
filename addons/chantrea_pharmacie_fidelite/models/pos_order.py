"""Contrôle de la fidélité à la réception d'une vente (D70, audit du lot 16).

La caisse calcule seule les remises de fidélité (pos_loyalty) : le serveur vérifie qu'une remise ne dépasse pas
la part de la vente qui n'est pas en médicaments, et qu'un médicament n'est pas offert. Il ne refuse pas la
vente (D10) : il la signale au pharmacien responsable, comme les autres écarts.
"""
from odoo import models
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        recompenses = self.lines.filtered("is_reward_line")
        if not recompenses:
            return anomalies
        medicament = self.lines.filtered(lambda l: l.product_id.product_tmpl_id.chantrea_medicament)
        offerts = (recompenses & medicament).filtered(lambda l: l.qty > 0)
        if offerts:
            ajouter_ecart(anomalies, "fidelite", self.env._("Medicine given as a loyalty reward: %s.",
                                        ", ".join(offerts.product_id.mapped("display_name"))))
        remise = -sum(recompenses.filtered(lambda l: l.price_subtotal_incl < 0).mapped("price_subtotal_incl"))
        # Lignes vendues en déstockage (lot 32) : pas de remise de fidélité non plus (champ absent sans le module).
        destockage = self.lines.filtered(lambda l: l._fields.get("chantrea_destockage_remise")
                                         and l.chantrea_destockage_remise > 0)
        hors_medicaments = sum((self.lines - recompenses - medicament - destockage).filtered(lambda l: l.qty > 0)
                               .mapped("price_subtotal_incl"))
        if remise > hors_medicaments + 0.01:
            ajouter_ecart(anomalies, "fidelite", self.env._(
                "Loyalty discount of %(discount)s on %(other)s of products that are not medicines: medicines or "
                "short-expiry products were discounted.", discount=round(remise, 2), other=round(hors_medicaments, 2)))
        return anomalies
