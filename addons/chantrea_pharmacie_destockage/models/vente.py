"""Ventes en déstockage (lot 32, D142) : la caisse applique d'office la remise validée au lot vendu ; le serveur la
revérifie à la synchronisation, relie la ligne à la remise (péremption évitée, D145) et signale l'écart (vente à
vérifier) : remise sans déstockage validé pour ce lot, ou plus forte que celle validée."""
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError

from odoo.addons.chantrea_pharmacie_destockage.models.destockage import TOLERANCE_PRIX
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart

RETARD_TOLERE = timedelta(minutes=15)  # comme une vente reçue en retard sans pharmacien (audit du lot 31, S86)


class ChantreaVenteEcart(models.Model):
    _inherit = "chantrea.vente.ecart"

    cause = fields.Selection(selection_add=[("destockage", "Short-expiry discount")],
                             ondelete={"destockage": "set default"})


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    chantrea_destockage_remise = fields.Float(
        string="Short-expiry discount (%)", digits=(5, 2), readonly=True,
        help="Part of the discount applied by the till because the lot is on a short-expiry discount.")
    chantrea_destockage_peremption = fields.Date(string="Expiry date (short expiry)", readonly=True,
                                                 help="Expiry date of the lot, printed on the receipt.")
    # Posé par le serveur seulement, après contrôle (jamais pris de la caisse).
    chantrea_destockage_id = fields.Many2one("chantrea.destockage", string="Short-expiry discount", readonly=True,
                                             index="btree_not_null", ondelete="set null", copy=False)
    chantrea_destockage_montant = fields.Monetary(
        string="Short-expiry discount given", compute="_compute_chantrea_destockage_montant", store=True,
        currency_field="currency_id")

    @api.depends("chantrea_destockage_id", "chantrea_destockage_remise", "price_unit", "qty", "discount")
    def _compute_chantrea_destockage_montant(self):
        for ligne in self:
            remise = min(ligne.chantrea_destockage_remise, ligne.discount) if ligne.chantrea_destockage_id else 0.0
            ligne.chantrea_destockage_montant = ligne.price_unit * ligne.qty * remise / 100.0

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_destockage_remise", "chantrea_destockage_peremption"]

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su and any(vals.get("chantrea_destockage_id") for vals in vals_list):
            raise AccessError(self.env._("The short-expiry discount of a sale line is checked by the server."))
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su and "chantrea_destockage_id" in vals:
            raise AccessError(self.env._("The short-expiry discount of a sale line is checked by the server."))
        return super().write(vals)

    # ------------------------------------------------------------------
    # Contrôle
    # ------------------------------------------------------------------
    def _chantrea_destockage_valide(self):
        """Remise de déstockage validée pour le lot de la ligne, dans la pharmacie et à la date de la vente."""
        self.ensure_one()
        commande = self.order_id.sudo()
        if self.qty <= 0:
            return self.env["chantrea.destockage"]
        noms = {nom for nom in self.sudo().pack_lot_ids.mapped("lot_name") if nom}
        if len(noms) != 1:
            # La caisse met un lot par ligne en déstockage : une ligne de plusieurs lots couvrait toute sa quantité
            # par la remise d'un seul (audit du lot 33).
            return self.env["chantrea.destockage"]
        return self.env["chantrea.destockage"]._chantrea_valide_pour(
            commande.config_id.chantrea_pharmacie_id, self.product_id, list(noms), commande.date_order)

    def _chantrea_remise_validee(self, destockage):
        """Remise (%) qui mène du prix de la ligne au prix réduit validé ; 0 si le prix de la ligne est déjà plus bas
        (tarif d'un client pro : le prix le plus bas des deux, D142)."""
        if not destockage or self.price_unit <= 0:
            return 0.0
        return max(0.0, (1 - destockage.prix_reduit / self.price_unit) * 100.0)

    def _chantrea_remise_soumise_accord(self):
        """La remise validée du déstockage ne demande pas l'accord d'un pharmacien ; une remise en plus, si (D61)."""
        remise = super()._chantrea_remise_soumise_accord()
        if not self.chantrea_destockage_remise:
            return remise
        validee = self._chantrea_remise_validee(self._chantrea_destockage_valide())
        return max(0.0, round(remise - validee, 2)) if remise > validee + 0.01 else 0.0


class PosOrder(models.Model):
    _inherit = "pos.order"

    # Dépendances de chantrea_pharmacie_pos reprises (le décorateur de la redéfinition remplace le sien), plus le lot
    # vendu et la remise de déstockage.
    @api.depends("lines.discount", "lines.qty", "lines.price_unit", "amount_total",
                 "lines.pack_lot_ids.lot_name", "lines.chantrea_destockage_remise")
    def _compute_chantrea_remises(self):
        return super()._compute_chantrea_remises()

    def _chantrea_lier_destockage(self):
        """Relie chaque ligne vendue en déstockage à la remise validée qui la couvre (statistiques, D145)."""
        for ligne in self.sudo().lines.filtered(lambda l: l.chantrea_destockage_remise > 0 and l.qty > 0):
            destockage = ligne._chantrea_destockage_valide()
            if destockage and ligne.chantrea_destockage_id != destockage:
                ligne.chantrea_destockage_id = destockage

    def _chantrea_controler(self):
        for commande in self:
            commande._chantrea_lier_destockage()
        return super()._chantrea_controler()

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        for ligne in self.lines.filtered(lambda l: l.chantrea_destockage_remise > 0 and l.qty > 0):
            nom = ligne.product_id.display_name
            lots = ", ".join(n for n in ligne.pack_lot_ids.mapped("lot_name") if n) or "?"
            destockage = ligne._chantrea_destockage_valide()
            if not destockage:
                ajouter_ecart(anomalies, "destockage", self.env._(
                    "%(product)s: short-expiry discount on lot %(lot)s, which had no validated short-expiry discount "
                    "in this pharmacy when sold.", product=nom, lot=lots))
                continue
            reception = self.create_date or fields.Datetime.now()
            if destockage.fin and destockage.fin < reception and self.date_order < reception - RETARD_TOLERE:
                # Vente datée d'avant la fin de la remise mais reçue après (caisse restée hors ligne, ou date de la
                # vente reculée pour profiter d'une remise arrêtée ; audit du lot 33).
                ajouter_ecart(anomalies, "destockage", self.env._(
                    "%(product)s: short-expiry discount of lot %(lot)s ended before the sale reached the server "
                    "(sale dated %(date)s): check that it was sold offline.", product=nom, lot=lots,
                    date=fields.Datetime.to_string(self.date_order)))
            paye = ligne.price_unit * (1 - min(ligne.discount, ligne.chantrea_destockage_remise) / 100.0)
            if paye < destockage.prix_reduit - TOLERANCE_PRIX:
                ajouter_ecart(anomalies, "destockage", self.env._(
                    "%(product)s: short-expiry discount larger than validated on lot %(lot)s (%(paid)s instead of "
                    "%(price)s, %(reference)s).", product=nom, lot=lots, paid=round(paye, 2),
                    price=destockage.prix_reduit, reference=destockage.name))
        return anomalies
