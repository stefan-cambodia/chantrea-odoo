"""Contrôle de la fidélité à la réception d'une vente (D70, audit du lot 16).

La caisse calcule seule les remises de fidélité (pos_loyalty) : le serveur vérifie qu'une remise ne dépasse pas
la part de la vente qui n'est pas en médicaments, et qu'un médicament n'est pas offert. Il ne refuse pas la
vente (D10) : il la signale au pharmacien responsable, comme les autres écarts.
"""
import logging

from odoo import fields, models
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart

from .carte import POINTS_DE_LA_VENTE

_logger = logging.getLogger(__name__)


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


class PosOrderPoints(models.Model):
    """Points de fidélité plafonnés par le serveur (audit du lot 33, S110).

    pos_loyalty ajoute aux cartes les points que la caisse annonce après la synchronisation
    (``confirm_coupon_programs``, appelé par RPC) : un caissier créditait n'importe quel nombre de points à n'importe
    quelle carte, sur n'importe quelle vente, autant de fois qu'il voulait. Les points ajoutés sont plafonnés à ce
    que les règles du programme donnent sur les lignes de la vente qui comptent (hors médicaments et hors déstockage,
    D70), une seule fois par vente ; les points retirés, à ce que coûtent les récompenses de la vente et à ce que
    rendent ses lignes retournées. Une carte de fidélité ne reçoit (ou ne perd) des points que d'une vente à son
    titulaire."""
    _inherit = "pos.order"

    chantrea_points_confirmes = fields.Boolean(string="Loyalty points credited", readonly=True, copy=False)

    def _chantrea_points_max(self, programme):
        """(points gagnés, points rendus) au plus par les règles du programme sur cette vente."""
        self.ensure_one()
        gagnes = rendus = 0.0
        lignes = self.lines.filtered(lambda l: not l.is_reward_line and not (
            l._fields.get("chantrea_destockage_remise") and l.chantrea_destockage_remise > 0))
        for regle in programme.sudo().rule_ids:
            valides = lignes.filtered(lambda l: l.product_id in regle.valid_product_ids)
            for signe, choisies in ((1, valides.filtered(lambda l: l.qty > 0)), (-1, valides.filtered(lambda l: l.qty < 0))):
                if regle.reward_point_mode == "order":
                    points = regle.reward_point_amount if choisies else 0.0
                elif regle.reward_point_mode == "money":
                    points = regle.reward_point_amount * abs(sum(choisies.mapped("price_subtotal_incl")))
                else:  # unit
                    points = regle.reward_point_amount * abs(sum(choisies.mapped("qty")))
                if signe > 0:
                    gagnes += points
                else:
                    rendus += points
        rendus += sum(self.lines.filtered(lambda l: l.is_reward_line and l.reward_id.program_id == programme)
                      .mapped("points_cost"))
        return gagnes, rendus

    def confirm_coupon_programs(self, coupon_data):
        self.ensure_one()
        deja = self.chantrea_points_confirmes
        cartes = self.env["loyalty.card"].sudo()
        restes = {}
        for cle, valeurs in coupon_data.items():
            points = valeurs.get("points") or 0.0
            if not points:
                continue
            programme = self.env["loyalty.program"].sudo().browse(valeurs.get("program_id")).exists()
            if not programme and int(cle) > 0:
                programme = cartes.browse(int(cle)).exists().program_id
            if not programme:
                valeurs["points"] = 0.0
                continue
            if programme.program_type == "loyalty":
                # Carte de fidélité : celle du client de la vente seulement (pas celle d'un ami du caissier).
                carte = cartes.browse(int(cle)).exists() if int(cle) > 0 else cartes
                titulaire = carte.partner_id.id if carte else valeurs.get("partner_id", self.partner_id.id)
                if titulaire != self.partner_id.id:
                    _logger.warning("Vente %s : %s point(s) refusé(s) sur la carte d'un autre client.", self.name,
                                    points)
                    valeurs["points"] = 0.0
                    continue
            if programme.id not in restes:
                gagnes, rendus = (0.0, 0.0) if deja else self._chantrea_points_max(programme)
                restes[programme.id] = [gagnes, rendus]
            reste = restes[programme.id]
            if points > 0:
                accordes = min(points, reste[0])
                reste[0] -= accordes
            else:
                accordes = -min(-points, reste[1])
                reste[1] += accordes
            if abs(accordes - points) > 0.01:
                _logger.warning("Vente %s : %s point(s) annoncé(s) par la caisse pour %s, %s accordé(s).",
                                self.name, points, programme.name, accordes)
            valeurs["points"] = accordes
        self.sudo().chantrea_points_confirmes = True
        jeton = POINTS_DE_LA_VENTE.set(True)  # points plafonnés ci-dessus : la caisse écrit cartes et historique
        try:
            return super().confirm_coupon_programs(coupon_data)
        finally:
            POINTS_DE_LA_VENTE.reset(jeton)
