"""Prise en charge d'une vente par un organisme (lot 17) : enregistrée à la réception de la vente (D85), créance sur
l'organisme à la clôture de la session (D86), puis bordereau, paiement ou refus (D87)."""
from odoo import api, fields, models
from odoo.exceptions import AccessError

ETATS = [("a_facturer", "To bill"), ("facture", "On a statement"), ("paye", "Paid"),
         ("refuse_patient", "Refused, charged to the patient"), ("refuse_perte", "Refused, written off")]


class ChantreaPriseEnCharge(models.Model):
    _name = "chantrea.prise.en.charge"
    _description = "Third-party claim"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"
    _rec_name = "order_id"

    order_id = fields.Many2one("pos.order", string="Sale", required=True, index=True, ondelete="restrict",
                               readonly=True)
    session_id = fields.Many2one(related="order_id.session_id", store=True, string="Session")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, index=True, readonly=True)
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    currency_id = fields.Many2one(related="company_id.currency_id", string="Currency")
    date = fields.Date(string="Date", required=True, index=True, readonly=True)
    tiers_id = fields.Many2one("chantrea.tiers.payant", string="Third-party payer", required=True, index=True,
                               readonly=True)
    adhesion_id = fields.Many2one("chantrea.adhesion", string="Card", index=True, readonly=True)
    numero = fields.Char(string="Card number", readonly=True)
    partner_id = fields.Many2one("res.partner", string="Patient", readonly=True, index=True)
    montant_vente = fields.Monetary(string="Sale total", readonly=True)
    base = fields.Monetary(string="Covered lines", readonly=True)
    taux = fields.Float(string="Coverage (%)", digits=(5, 2), readonly=True)
    montant_tiers = fields.Monetary(string="Third-party part", readonly=True)
    montant_attendu = fields.Monetary(string="Part covered", readonly=True,
                                      help="Recomputed by the server when the sale arrived.")
    a_verifier = fields.Boolean(string="To check", readonly=True, index=True,
                                help="The till charged more than the card covers, or the card was not valid.")
    ordonnances = fields.Char(string="Prescriptions", readonly=True)
    detail = fields.Text(string="Medicines", readonly=True)
    ligne_id = fields.Many2one("account.move.line", string="Receivable", readonly=True, index="btree_not_null",
                               help="Line of the closing entry of the session, on the customer account of the payer.")
    bordereau_id = fields.Many2one("chantrea.tiers.bordereau", string="Statement", readonly=True, index=True,
                                   ondelete="set null")
    refus_type = fields.Selection([("patient", "Charged to the patient"), ("perte", "Written off")],
                                  string="Refusal", readonly=True, copy=False)
    motif_refus = fields.Text(string="Reason for the refusal", readonly=True)
    refus_move_id = fields.Many2one("account.move", string="Refusal entry", readonly=True, copy=False)
    refuse_par_id = fields.Many2one("res.users", string="Refusal recorded by", readonly=True, copy=False)
    state = fields.Selection(ETATS, string="Status", compute="_compute_state", store=True, index=True, tracking=True)

    _commande_unique = models.Constraint("UNIQUE(order_id)", "A sale has one third-party claim.")

    def action_marquer_verifiee(self):
        """Un manager a vérifié la prise en charge signalée : elle peut aller sur un bordereau (T6)."""
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can clear a claim to check."))
        self.check_access("read")
        for prise in self.filtered("a_verifier"):
            prise.sudo().a_verifier = False
            prise.sudo().message_post(body=self.env._("Checked by %s: it can be billed.", self.env.user.name),
                                      author_id=self.env.user.partner_id.id)
        return True

    @api.depends("bordereau_id", "refus_type", "ligne_id.amount_residual", "ligne_id.reconciled")
    def _compute_state(self):
        for prise in self:
            if prise.refus_type:
                prise.state = f"refuse_{prise.refus_type}"
            elif prise.ligne_id and prise.ligne_id.reconciled:
                prise.state = "paye"
            elif prise.bordereau_id:
                prise.state = "facture"
            else:
                prise.state = "a_facturer"

    @api.model
    def _depuis_commande(self, commande, attendu):
        """Prise en charge d'une vente reçue (en sudo, à la synchronisation) ; « attendu » : calcul du serveur."""
        paiements = commande.payment_ids.filtered(lambda p: p.payment_method_id.chantrea_tiers_payant)
        adhesion = commande.chantrea_adhesion_id
        tiers = adhesion.tiers_id
        if not paiements or not tiers or self.sudo().search_count([("order_id", "=", commande.id)]):
            return self.browse()
        montant = sum(paiements.mapped("amount"))
        lignes = commande.lines.filtered(lambda l: l.qty)
        prise = self.sudo().create({
            "order_id": commande.id, "pharmacie_id": commande.config_id.chantrea_pharmacie_id.id,
            "date": attendu.get("jour") or fields.Date.context_today(commande, commande.date_order),
            "tiers_id": tiers.id,
            "adhesion_id": adhesion.id, "numero": adhesion.numero, "partner_id": commande.partner_id.id,
            "montant_vente": commande.amount_total, "base": attendu.get("base", 0.0), "taux": tiers.taux,
            "montant_tiers": montant, "montant_attendu": attendu.get("montant", 0.0),
            "a_verifier": montant > attendu.get("montant", 0.0) + 0.009 or bool(attendu.get("alertes")),
            "ordonnances": ", ".join(filter(None, lignes.chantrea_delivrance_id.mapped("numero_ordonnance"))) or False,
            "detail": "\n".join(f"{l.product_id.display_name} × {l.qty:g} : {l.price_subtotal_incl:.2f}" for l in lignes),
        })
        return prise
