"""Vente payée figée (audit du lot 33, S100-S101) : Odoo donne aux utilisateurs de la caisse tous les droits sur
les paiements, les lignes et leurs lots. Après les contrôles de la synchronisation, un caissier pouvait, par un
appel direct, baisser ou supprimer un paiement en espèces (argent gardé sans écart à la clôture), réduire un
règlement de dette, changer la remise, le prix, la quantité ou le lot d'une ligne payée. Ce qui fait le montant,
l'argent ou le lot d'une vente qui n'est plus un brouillon ne change plus que par la caisse (synchronisation) ou le
serveur ; les écritures techniques d'Odoo (clôture : coût, écritures comptables) restent permises."""
from odoo import api, models
from odoo.exceptions import AccessError

from .chantrea_delivrance import SYNCHRONISATION_CAISSE


def _par_le_serveur(env):
    return env.su or SYNCHRONISATION_CAISSE.get()


def _refuser_si_payee(env, commandes):
    if not _par_le_serveur(env) and commandes.sudo().filtered(lambda c: c.state != "draft"):
        raise AccessError(env._("A paid sale is kept as the till sent it: make a refund instead."))


class PosPayment(models.Model):
    _inherit = "pos.payment"

    # L'empreinte et l'état KHQR sont déjà réservés au serveur par chantrea_caisse (valeur de la caisse ignorée).
    _CHANTREA_CHAMPS_FIGES = ("amount", "payment_method_id", "pos_order_id", "is_change", "payment_date",
                              "currency_id", "chantrea_especes_usd", "chantrea_montant_khr")

    @api.model_create_multi
    def create(self, vals_list):
        _refuser_si_payee(self.env, self.env["pos.order"].browse(
            [vals["pos_order_id"] for vals in vals_list if vals.get("pos_order_id")]))
        return super().create(vals_list)

    def write(self, vals):
        if set(vals) & set(self._CHANTREA_CHAMPS_FIGES):
            _refuser_si_payee(self.env, self.sudo().pos_order_id)
            if vals.get("pos_order_id"):
                _refuser_si_payee(self.env, self.env["pos.order"].browse(vals["pos_order_id"]))
        return super().write(vals)

    def unlink(self):
        _refuser_si_payee(self.env, self.sudo().pos_order_id)
        return super().unlink()


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    _CHANTREA_CHAMPS_FIGES = ("order_id", "product_id", "qty", "price_unit", "discount", "price_subtotal",
                              "price_subtotal_incl", "tax_ids", "pack_lot_ids", "refunded_orderline_id",
                              "chantrea_delivrance_id", "chantrea_alertes", "chantrea_controles")

    @api.model_create_multi
    def create(self, vals_list):
        _refuser_si_payee(self.env, self.env["pos.order"].browse(
            [vals["order_id"] for vals in vals_list if vals.get("order_id")]))
        return super().create(vals_list)

    def write(self, vals):
        figes = set(self._CHANTREA_CHAMPS_FIGES) | {
            nom for nom in vals if nom.startswith("chantrea_destockage")}  # remise de déstockage (lot 32)
        if set(vals) & figes:
            _refuser_si_payee(self.env, self.sudo().order_id)
            if vals.get("order_id"):
                _refuser_si_payee(self.env, self.env["pos.order"].browse(vals["order_id"]))
        return super().write(vals)

    def unlink(self):
        _refuser_si_payee(self.env, self.sudo().order_id)
        return super().unlink()


class PosPackOperationLot(models.Model):
    _inherit = "pos.pack.operation.lot"

    @api.model_create_multi
    def create(self, vals_list):
        lignes = self.env["pos.order.line"].sudo().browse(
            [vals["pos_order_line_id"] for vals in vals_list if vals.get("pos_order_line_id")])
        _refuser_si_payee(self.env, lignes.order_id)
        return super().create(vals_list)

    def write(self, vals):
        if {"lot_name", "pos_order_line_id"} & set(vals):
            _refuser_si_payee(self.env, self.sudo().pos_order_line_id.order_id)
        return super().write(vals)

    def unlink(self):
        _refuser_si_payee(self.env, self.sudo().pos_order_line_id.order_id)
        return super().unlink()
