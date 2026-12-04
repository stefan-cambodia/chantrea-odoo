"""Ventes à crédit au compte client (D67), plafond et accord du pharmacien (D68)."""
from odoo import api, fields, models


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
    chantrea_credit_verifie = fields.Boolean(
        string="Credit approval checked by the server", readonly=True, copy=False)

    @api.depends("payment_ids.amount", "payment_ids.payment_method_id")
    def _compute_chantrea_credit(self):
        for commande in self:
            commande.chantrea_credit = sum(commande.payment_ids.filtered(
                lambda p: p.payment_method_id.type == "pay_later").mapped("amount"))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            jeton = vals.pop("chantrea_credit_jeton", None)
            vals["chantrea_credit_verifie"] = self._chantrea_accord_valide(
                jeton, vals.get("uuid"), vals.get("chantrea_credit_employe_id"))
        return super().create(vals_list)

    def write(self, vals):
        vals = dict(vals)
        jeton = vals.pop("chantrea_credit_jeton", None)
        vals.pop("chantrea_credit_verifie", None)
        if jeton is None:
            return super().write(vals)
        resultat = True
        for commande in self:
            employe = vals.get("chantrea_credit_employe_id", commande.chantrea_credit_employe_id.id)
            resultat &= super(PosOrder, commande).write(
                {**vals, "chantrea_credit_verifie": commande._chantrea_accord_valide(jeton, commande.uuid, employe)})
        return resultat

    @api.model
    def _process_order(self, order, existing_order):
        """Facturation d'une vente à crédit (D69) selon le réglage, même si la caisse (hors ligne, ancienne
        version) l'a envoyée autrement : par vente, facturée tout de suite ; mensuelle, regroupée le 1er."""
        session = self.env["pos.session"].browse(order.get("session_id"))
        if session.config_id.chantrea_pharmacie_id and order.get("state") == "paid":
            methodes = [commande[2].get("payment_method_id") for commande in order.get("payment_ids") or []
                        if len(commande) == 3 and isinstance(commande[2], dict)]
            if any(m.type == "pay_later" for m in self.env["pos.payment.method"].browse(m for m in methodes if m)):
                order["to_invoice"] = session.company_id.sudo().root_id.chantrea_credit_facturation == "vente"
        return super()._process_order(order, existing_order)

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

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        if self.chantrea_credit <= 0:
            return anomalies
        client = self.partner_id.commercial_partner_id
        if not (client.chantrea_client_pro and client.chantrea_plafond_credit > 0):
            anomalies.append(self.env._("Sale on credit to %s, who is not allowed credit.",
                                        self.partner_id.display_name or "?"))
            return anomalies
        motifs = self._chantrea_motifs_credit()
        if motifs and not self.chantrea_credit_employe_id.chantrea_pharmacien:
            anomalies.append(self.env._("Credit sale without a pharmacist's approval: %s", " ".join(motifs)))
        if (self.chantrea_credit_employe_id and self.company_id.chantrea_validation_serveur != "non"
                and not self.chantrea_credit_verifie):
            anomalies.append(self.env._("Credit approved by %s without the server checking their validation code "
                                        "(offline, or no code).", self.chantrea_credit_employe_id.name))
        return anomalies
