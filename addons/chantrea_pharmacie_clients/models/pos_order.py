"""Ventes à crédit au compte client (D67), plafond et accord du pharmacien (D68)."""
from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie_pos.models.pos_order import PosOrder as PosOrderPharmacie
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_credit = fields.Float(
        string="On credit", compute="_compute_chantrea_credit", store=True, digits=(12, 2),
        help="Part of the sale paid on the customer account.")
    chantrea_credit_employe_id = fields.Many2one(
        "hr.employee", string="Credit approved by", readonly=True, copy=False, index="btree_not_null",
        help="Pharmacist who approved a credit sale above the customer's limit or with an invoice long overdue.")
    chantrea_credit_motif = fields.Char(string="Reason for the credit", readonly=True, copy=False)
    # Jeton signé par le serveur (D43) : reçu de la caisse, contrôlé, jamais conservé.
    chantrea_credit_jeton = fields.Char(string="Credit approval token", copy=False)
    chantrea_credit_plafond = fields.Char(string="Credit approved up to", readonly=True, copy=False,
                                          help="Amount on credit approved by the pharmacist (signed by the token).")
    chantrea_credit_verifie = fields.Boolean(
        string="Credit approval checked by the server", readonly=True, copy=False)

    @api.depends("payment_ids.amount", "payment_ids.payment_method_id")
    def _compute_chantrea_credit(self):
        for commande in self:
            commande.chantrea_credit = sum(commande.payment_ids.filtered(
                lambda p: p.payment_method_id._chantrea_est_credit()).mapped("amount"))

    # Accord de crédit : jeton propre (portée « credit »), lié au montant approuvé (audit du lot 16).
    _CHANTREA_ACCORDS = PosOrderPharmacie._CHANTREA_ACCORDS + [(
        "chantrea_credit_employe_id", "chantrea_credit_plafond", "chantrea_credit_jeton", "chantrea_credit_verifie",
        "credit")]

    @api.model
    def _process_order(self, order, existing_order):
        """Facturation d'une vente à crédit (D69) selon le réglage, même si la caisse (hors ligne, ancienne
        version) l'a envoyée autrement : par vente, facturée tout de suite ; mensuelle, regroupée le 1er."""
        session = self.env["pos.session"].browse(order.get("session_id"))
        if session.config_id.chantrea_pharmacie_id and order.get("state") == "paid":
            methodes = [commande[2].get("payment_method_id") for commande in order.get("payment_ids") or []
                        if len(commande) == 3 and isinstance(commande[2], dict)]
            if any(m._chantrea_est_credit() for m in self.env["pos.payment.method"].browse(m for m in methodes if m)):
                order["to_invoice"] = self._chantrea_facturer_credit(order, session)
        return super()._process_order(order, existing_order)

    @api.model
    def _chantrea_facturer_credit(self, order, session):
        """Vente à crédit facturée tout de suite (réglage « par vente ») ?"""
        return session.company_id.sudo().root_id.chantrea_credit_facturation == "vente"

    def _chantrea_motifs_credit(self):
        """Pourquoi cette vente à crédit demande l'accord d'un pharmacien (D68), en phrases."""
        self.ensure_one()
        client = self.partner_id.commercial_partner_id
        dette, retard = client._chantrea_situations(sauf_commandes=self).get(client, (0.0, 0))
        motifs = []
        if dette + self.chantrea_credit > client.chantrea_plafond_credit + 0.005:
            motifs.append(self.env._("Credit limit of %(limit)s exceeded: %(owed)s owed plus %(sale)s on this sale.",
                                     limit=client.chantrea_plafond_credit, owed=dette, sale=self.chantrea_credit))
        retard_max = self.company_id.sudo().root_id.chantrea_credit_retard_max
        if retard_max and retard > retard_max:
            motifs.append(self.env._("Invoice overdue by %s days.", retard))
        return motifs

    def _chantrea_utilisateurs_impliques(self):
        return super()._chantrea_utilisateurs_impliques() | self.sudo().chantrea_credit_employe_id.user_id

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        # Tarif pro appliqué à un autre client que celui qui l'a (D67, audit du lot 16).
        if self.pricelist_id.chantrea_tarif_pro and \
                self.pricelist_id != self.partner_id.commercial_partner_id.sudo().chantrea_tarif_id:
            ajouter_ecart(anomalies, "tarif", self.env._("Professional pricelist %(pricelist)s used for %(customer)s, who does not have it.",
                                        pricelist=self.pricelist_id.name,
                                        customer=self.partner_id.display_name or self.env._("a walk-in customer")))
        if self.chantrea_credit <= 0:
            return anomalies
        client = self.partner_id.commercial_partner_id
        if not (client.chantrea_client_pro and client.chantrea_plafond_credit > 0):
            ajouter_ecart(anomalies, "credit", self.env._("Sale on credit to %s, who is not allowed credit.",
                                        self.partner_id.display_name or "?"))
            return anomalies
        motifs = self._chantrea_motifs_credit()
        if motifs and not self.chantrea_credit_employe_id.chantrea_pharmacien:
            ajouter_ecart(anomalies, "credit", self.env._("Credit sale without a pharmacist's approval: %s", " ".join(motifs)))
        if (self.chantrea_credit_employe_id and self.company_id.chantrea_validation_serveur != "non"
                and not self.chantrea_credit_verifie):
            ajouter_ecart(anomalies, "credit", self.env._("Credit approved by %s without the server checking their validation code "
                                        "(offline, or no code).", self.chantrea_credit_employe_id.name))
        if self.chantrea_credit_employe_id:
            try:
                approuve = float(self.chantrea_credit_plafond or "")
            except ValueError:
                approuve = -1.0
            if self.chantrea_credit > approuve + 0.01:
                ajouter_ecart(anomalies, "credit", self.env._("%(amount)s on credit, more than what %(name)s approved (%(approved)s).",
                                            amount=self.chantrea_credit, name=self.chantrea_credit_employe_id.name,
                                            approved=self.chantrea_credit_plafond or "?"))
        return anomalies


class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    def _chantrea_est_credit(self):
        """Vente à crédit au client (D67) : le compte client ; un autre module peut en exclure un moyen (tiers payant,
        lot 17 : la créance est sur l'organisme, pas sur le client)."""
        self.ensure_one()
        return self.type == "pay_later"
