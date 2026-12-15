"""Clients pros (D67) : ventes à crédit au compte client, plafond, dette et retards (D68)."""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

TYPES_PRO = [
    ("clinique", "Clinic"),
    ("ong", "NGO"),
    ("entreprise", "Company"),
    ("pharmacie", "Pharmacy"),
    ("autre", "Other"),
]
PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
CHAMPS_MANAGER = ("chantrea_client_pro", "chantrea_plafond_credit", "chantrea_tarif_id")


class ResPartner(models.Model):
    _inherit = "res.partner"

    chantrea_client_pro = fields.Selection(
        TYPES_PRO, string="Professional customer", tracking=True,
        help="Clinics, NGOs, companies and other pharmacies: their own pricelist at the till and, with a credit "
             "limit, credit sales on the customer account. Set by a pharmacies manager.")
    chantrea_plafond_credit = fields.Float(
        string="Credit limit", digits=(12, 2), tracking=True,
        help="In the currency of the pharmacies. 0: no credit sales. Above it, or with an invoice long overdue, a "
             "credit sale needs a pharmacist's approval.")
    chantrea_tarif_id = fields.Many2one(
        "product.pricelist", string="Professional pricelist", tracking=True,
        domain="[('chantrea_tarif_pro', '=', True)]",
        help="Applied at the till of every pharmacy when this customer is chosen (the same in all branches).")
    chantrea_credit_autorise = fields.Boolean(
        string="Credit allowed", compute="_compute_chantrea_credit",
        help="Professional customer with a credit limit (on the company of a contact).")
    # Dette et retard : réservés aux pharmaciens ; la caisse demande seulement si un crédit passe (R8, lot 16).
    chantrea_dette = fields.Float(
        string="Amount owed", compute="_compute_chantrea_credit", digits=(12, 2), groups=PHARMACIENS,
        help="Unpaid balance of the customer account in every pharmacy, plus the credit sales of sessions not yet "
             "closed.")
    chantrea_retard_jours = fields.Integer(
        string="Days overdue", compute="_compute_chantrea_credit", groups=PHARMACIENS,
        help="Days since the due date of the oldest unpaid invoice (0: none overdue).")
    # Crédit encore disponible, pour la caisse hors ligne seulement, jamais affiché (lot 37, D158 : R8 affaibli, accepté).
    chantrea_credit_pos = fields.Json(
        string="Credit available (till)", compute="_compute_chantrea_credit", groups="point_of_sale.group_pos_user",
        help="Kept by the till for an outage: credit still available and invoice overdue, never shown.")

    def _chantrea_situations(self, sauf_commandes=None):
        """{partenaire commercial: (dette, jours de retard)} des clients pros autorisés au crédit."""
        situations = {}
        aujourdhui = fields.Date.context_today(self)
        for client in self.commercial_partner_id.filtered(
                lambda p: p.chantrea_client_pro and p.chantrea_plafond_credit > 0):
            lignes = self.env["account.move.line"].sudo().search([
                ("partner_id", "child_of", client.id), ("account_id.account_type", "=", "asset_receivable"),
                ("parent_state", "=", "posted"), ("reconciled", "=", False)])
            dette = sum(lignes.mapped("amount_residual"))
            # Ventes à crédit pas encore comptabilisées : session ouverte, vente non facturée.
            paiements = self.env["pos.payment"].sudo().search([
                ("pos_order_id.partner_id", "child_of", client.id),
                ("payment_method_id.split_transactions", "=", True), ("payment_method_id.journal_id", "=", False),
                ("session_id.state", "!=", "closed"), ("pos_order_id.account_move", "=", False),
                ("pos_order_id.state", "in", ("paid", "done"))])
            if sauf_commandes:
                paiements = paiements.filtered(lambda p: p.pos_order_id not in sauf_commandes)
            dette += sum(paiements.mapped("amount"))
            # Retard : échéance la plus ancienne d'une facture pas entièrement payée.
            echeances = [l.date_maturity for l in lignes
                         if l.move_id.move_type == "out_invoice" and l.amount_residual > 0 and l.date_maturity]
            plus_ancienne = min(echeances, default=None)
            retard = (aujourdhui - plus_ancienne).days if plus_ancienne and plus_ancienne < aujourdhui else 0
            if paiements.filtered("pos_order_id.chantrea_reglement"):
                # Règlement de dette d'une session ouverte (lot 30, D136) : les factures ne sont lettrées qu'à la
                # clôture ; le retard (accord du pharmacien, relances) tient déjà compte de ce qui est réglé.
                retard = max((ligne["retard"] for ligne in client._chantrea_dettes(sauf_commandes)["lignes"]),
                             default=0)
            situations[client] = (round(dette, 2), retard)
        return situations

    @api.depends_context("uid")
    @api.depends("chantrea_client_pro", "chantrea_plafond_credit", "parent_id", "is_company")
    def _compute_chantrea_credit(self):
        situations = self._chantrea_situations()
        retard_max = self.env.company.sudo().root_id.chantrea_credit_retard_max
        for partenaire in self:
            client = partenaire.commercial_partner_id
            dette, retard = situations.get(client, (0.0, 0))
            partenaire.chantrea_credit_autorise = client in situations
            partenaire.chantrea_dette = dette
            partenaire.chantrea_retard_jours = retard
            partenaire.chantrea_credit_pos = client._chantrea_credit_pour_caisse(dette, retard, retard_max) \
                if client in situations else False

    def _chantrea_credit_pour_caisse(self, dette, retard, retard_max):
        """Ce que la caisse garde pour une coupure (D158) : client, crédit encore disponible, facture en retard."""
        self.ensure_one()
        return {"client": self.id, "disponible": round(self.sudo().chantrea_plafond_credit - dette, 2),
                "retard": bool(retard_max and retard > retard_max)}

    def chantrea_situation_credit(self, credit=0.0):
        """Pour la caisse (D68), au moment de la vente : le crédit « credit » passe-t-il ? Motifs de l'accord
        d'un pharmacien (« plafond », « retard »). Les montants (plafond, dette, retard) ne sont rendus qu'à un
        pharmacien : la dette d'un client pro n'est pas l'affaire du caissier (R8, audit du lot 16)."""
        self.ensure_one()
        client = self.commercial_partner_id.sudo()
        dette, retard = client._chantrea_situations().get(client, (0.0, 0))
        credit = float(credit or 0.0)
        retard_max = self.env.company.sudo().root_id.chantrea_credit_retard_max
        motifs = []
        if dette + credit > client.chantrea_plafond_credit + 0.005:
            motifs.append({"type": "plafond"})
        if retard_max and retard > retard_max:
            motifs.append({"type": "retard"})
        resultat = {"autorise": bool(client.chantrea_client_pro and client.chantrea_plafond_credit > 0),
                    "motifs": motifs}
        if self.env.su or self.env.user.has_group(PHARMACIENS):
            resultat.update(plafond=client.chantrea_plafond_credit, dette=dette, retard=retard)
            for motif in motifs:
                motif.update(plafond=client.chantrea_plafond_credit, dette=dette, credit=credit, retard=retard)
        return resultat

    def _chantrea_verifier_manager(self, vals):
        if any(champ in vals for champ in CHAMPS_MANAGER) and not (
                self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can set a professional customer or its credit "
                                         "limit."))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._chantrea_verifier_manager(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._chantrea_verifier_manager(vals)
        # Niveau de relance : tenu par la tâche planifiée (3 : plus de relance, 0 : tout renvoyer) (audit du lot 16).
        refuser_champs_serveur(self, vals, ("chantrea_relance_niveau", "chantrea_relance_date"))
        return super().write(vals)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + [
            "chantrea_client_pro", "chantrea_tarif_id", "chantrea_plafond_credit", "chantrea_credit_autorise",
            "chantrea_credit_pos"]
