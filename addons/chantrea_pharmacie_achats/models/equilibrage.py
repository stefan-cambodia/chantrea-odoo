"""Avant chaque achat (lot 26, D124) : sur une demande de prix d'une pharmacie, les médicaments qu'une pharmacie
reliée a en trop sont signalés ; « Transfer instead » les demande à cette pharmacie (proposition d'équilibrage,
validée par un manager) et les retire de la demande de prix."""
import math
from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import UserError


class ChantreaEquilibrage(models.Model):
    _inherit = "chantrea.equilibrage"

    purchase_order_id = fields.Many2one("purchase.order", string="Request for quotation", readonly=True,
                                        index="btree_not_null", ondelete="set null")

    def _chantrea_signaler_achat_refuse(self):
        super()._chantrea_signaler_achat_refuse()
        for proposition in self.filtered("purchase_order_id"):
            proposition.purchase_order_id.sudo().message_post(body=self.env._(
                "Transfer %(ref)s refused by %(user)s (%(reason)s): these medicines must be bought again.",
                ref=proposition.name, user=self.env.user.name, reason=proposition.motif_refus))


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    chantrea_transfert_possible = fields.Boolean(string="Available in another pharmacy",
                                                 compute="_compute_chantrea_transfert_possible")
    chantrea_equilibrage_ids = fields.One2many("chantrea.equilibrage", "purchase_order_id",
                                               string="Transfers instead", readonly=True)

    @api.depends("order_line.chantrea_transfert_quantite")
    def _compute_chantrea_transfert_possible(self):
        for commande in self:
            commande.chantrea_transfert_possible = any(q > 0 for q in commande.order_line.mapped(
                "chantrea_transfert_quantite"))

    def action_chantrea_transferer(self):
        """Une proposition par pharmacie source, avec ce qu'elle peut céder ; les lignes de la demande de prix sont
        réduites d'autant. Un manager qui le demande valide aussitôt (D125)."""
        self.ensure_one()
        if self.state not in ("draft", "sent") or not self.chantrea_pharmacie_id or self.chantrea_achat_groupe_id:
            raise UserError(self.env._("Only a request for quotation of one pharmacy can be replaced by a transfer."))
        self.check_access("write")
        lignes = self.order_line.filtered(lambda l: l.chantrea_transfert_quantite > 0)
        if not lignes:
            raise UserError(self.env._("No other pharmacy can send these medicines."))
        Equilibrage = self.env["chantrea.equilibrage"].sudo()
        destination = self.chantrea_pharmacie_id.sudo()
        situation = Equilibrage._chantrea_situation(destination | destination.approvisionnee_par_ids)
        par_source = defaultdict(list)
        demande = defaultdict(float)  # (source, produit) → déjà demandé par cette demande de prix (audit du lot 31)
        for ligne in lignes:
            produit = ligne.product_id
            source = ligne.chantrea_transfert_source_id.sudo()
            quantite = min(ligne.chantrea_transfert_quantite - demande[(source, produit)],
                           ligne.product_uom_id._compute_quantity(ligne.product_qty, produit.uom_id))
            quantite = math.floor(quantite + 1e-6)
            if quantite <= 0:
                continue
            demande[(source, produit)] += quantite
            par_source[source].append(Equilibrage._chantrea_ligne(
                "achat", source, destination, produit, quantite, situation))
            reste = ligne.product_qty - produit.uom_id._compute_quantity(quantite, ligne.product_uom_id)
            if reste > 1e-6:
                ligne.product_qty = reste
            else:
                ligne.unlink()
        propositions = Equilibrage.create([{
            "source_id": source.id, "destination_id": destination.id, "origine": "achat",
            "purchase_order_id": self.id, "ligne_ids": [(0, 0, valeurs) for valeurs in valeurs_lignes],
        } for source, valeurs_lignes in par_source.items()])
        self.message_post(body=self.env._(
            "Asked to another pharmacy instead of buying: %s. A pharmacies manager validates the transfer.",
            ", ".join(propositions.mapped("name"))))
        # Validées aussitôt par un manager des deux pharmacies ; sinon, elles attendent un tel manager (D125).
        a_valider = propositions.with_env(self.env).filtered("peut_decider")
        if a_valider:
            a_valider.action_valider()
        if a_valider != propositions:  # une proposition attend : l'utilisateur ne la voit pas forcément (R6)
            return {"type": "ir.actions.client", "tag": "soft_reload"}
        return {
            "type": "ir.actions.act_window", "name": self.env._("Transfers instead of buying"),
            "res_model": "chantrea.equilibrage", "view_mode": "list,form",
            "domain": [("id", "in", propositions.ids)],
        }


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    chantrea_transfert_source_id = fields.Many2one(
        "chantrea.pharmacie", string="Another pharmacy", compute="_compute_chantrea_transfert",
        help="A linked pharmacy (« Resupplied by ») has more than it needs of this medicine.")
    chantrea_transfert_quantite = fields.Float(
        string="It can send", digits="Product Unit", compute="_compute_chantrea_transfert",
        help="In the unit of the medicine: what it can send while keeping its days of sales (stock balancing "
             "settings).")

    @api.depends("product_id", "order_id.state", "order_id.company_id")
    def _compute_chantrea_transfert(self):
        self.chantrea_transfert_source_id = False
        self.chantrea_transfert_quantite = 0.0
        lignes = self.filtered(lambda l: l.product_id and not l.display_type
                               and l.order_id.state in ("draft", "sent") and l.order_id.chantrea_pharmacie_id
                               and not l.order_id.chantrea_achat_groupe_id)
        if not lignes:
            return
        Equilibrage = self.env["chantrea.equilibrage"].sudo()
        destinations = lignes.order_id.chantrea_pharmacie_id.sudo()
        sources = destinations.approvisionnee_par_ids
        if not sources:
            return
        situation = Equilibrage._chantrea_situation(sources)
        excedents = Equilibrage._chantrea_excedents(
            situation, {p: Equilibrage._chantrea_reglages(p) for p in sources})
        # Déjà promis par un transfert validé, pas encore parti, ou proposé et en attente (le même excédent n'est pas
        # demandé deux fois, audit du lot 31).
        for ligne in self.env["chantrea.equilibrage.ligne"].sudo().search(
                [("state", "in", ("proposee", "validee")), ("source_id", "in", sources.ids)]):
            cle = (ligne.source_id, ligne.product_id)
            if cle in excedents:
                excedents[cle] -= ligne.quantite
        for ligne in lignes:
            destination = ligne.order_id.chantrea_pharmacie_id.sudo()
            possibles = [(excedents.get((s, ligne.product_id), 0), s) for s in destination.approvisionnee_par_ids]
            quantite, source = max(possibles, key=lambda p: p[0], default=(0, False))
            if quantite > 0:
                ligne.chantrea_transfert_source_id = source.with_env(self.env)
                ligne.chantrea_transfert_quantite = quantite
