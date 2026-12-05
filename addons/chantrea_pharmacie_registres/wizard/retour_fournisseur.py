"""Retour au fournisseur de lots en quarantaine ou en stock (lot 8, D48).

Un pharmacien choisit des lots dans la liste des péremptions ; le fournisseur proposé est celui de la
réception qui a fait entrer le premier lot. Le transfert de sortie est préparé avec les lots exacts,
puis validé quand la marchandise part (le registre des stupéfiants le montre alors en sortie).
L'avoir du fournisseur se fait dans les Achats natifs (suivi par chantrea_pharmacie_achats, lot 15).
"""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from ..models.reception import MOTIFS_RETOUR

_logger = logging.getLogger(__name__)

MOTIFS = MOTIFS_RETOUR


class StockQuant(models.Model):
    _inherit = "stock.quant"

    def action_chantrea_retour_fournisseur(self):
        """Ouvre le retour au fournisseur des quantités sélectionnées (une seule pharmacie)."""
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can return goods to a supplier."))
        quants = self.filtered(lambda q: q.quantity > 0 and q.lot_id)
        if not quants:
            raise UserError(self.env._("Select lots in stock."))
        if len(quants.chantrea_pharmacie_id) != 1:
            raise UserError(self.env._("Select lots of a single pharmacy."))
        quants.check_access("read")
        maintenant = fields.Datetime.now()
        retour = self.env["chantrea.retour.fournisseur"].create({
            "pharmacie_id": quants.chantrea_pharmacie_id.id,
            "partner_id": quants.lot_id._chantrea_fournisseur().id,
            "motif": "expired" if all(q.expiration_date and q.expiration_date < maintenant for q in quants) else "short",
            "ligne_ids": [(0, 0, {"quant_id": q.id, "quantite": q.quantity}) for q in quants],
        })
        return {"type": "ir.actions.act_window", "res_model": retour._name, "res_id": retour.id,
                "view_mode": "form", "target": "new", "name": self.env._("Return to supplier")}


class StockLot(models.Model):
    _inherit = "stock.lot"

    def _chantrea_fournisseur(self):
        """Fournisseur de la dernière réception qui a fait entrer l'un de ces lots."""
        ligne = self.env["stock.move.line"].sudo().search([
            ("lot_id", "in", self.ids), ("state", "=", "done"), ("location_id.usage", "=", "supplier"),
            ("picking_id.partner_id", "!=", False)], order="date desc", limit=1)
        return ligne.picking_id.partner_id


class ChantreaRetourFournisseur(models.TransientModel):
    _name = "chantrea.retour.fournisseur"
    _description = "Return to supplier"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, readonly=True)
    # Pas obligatoire en base : un lot entré par inventaire n'a pas de fournisseur à proposer.
    partner_id = fields.Many2one("res.partner", string="Supplier",
                                 help="Proposed: the supplier of the last reception of these lots.")
    motif = fields.Selection(MOTIFS, string="Reason", required=True, default="expired")
    note = fields.Char(string="Note")
    ligne_ids = fields.One2many("chantrea.retour.fournisseur.ligne", "retour_id", string="Lots")

    def action_preparer(self):
        """Transfert de sortie vers le fournisseur, prêt à valider, avec les lots choisis."""
        self.ensure_one()
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can return goods to a supplier."))
        if not self.partner_id:
            raise UserError(self.env._("Choose the supplier."))
        lignes = self.ligne_ids.filtered(lambda l: l.quantite > 0)
        if not lignes:
            raise UserError(self.env._("Enter a quantity to return."))
        for ligne in lignes:
            if ligne.quantite > ligne.quant_id.quantity:
                raise UserError(self.env._("%(lot)s: only %(qty)s in this location.",
                                           lot=ligne.lot_id.name, qty=ligne.quant_id.quantity))
        lignes.quant_id.check_access("read")
        # L'assistant peut être créé par un appel direct : pharmacie accessible, lots de cette pharmacie.
        self.pharmacie_id.check_access("read")
        if lignes.quant_id.filtered(lambda q: q.location_id.warehouse_id != self.pharmacie_id.sudo().warehouse_id):
            raise AccessError(self.env._("These lots are not in the stock of %s.", self.pharmacie_id.name))
        pharmacie = self.pharmacie_id.sudo()
        entrepot = pharmacie.warehouse_id
        destination = self.partner_id.property_stock_supplier or self.env.ref("stock.stock_location_suppliers")
        origine = self.env._("Return to supplier: %s", dict(self._fields["motif"]._description_selection(self.env))[self.motif])
        if self.note:
            origine += f" ({self.note})"
        Transfert = self.env["stock.picking"].sudo().with_company(pharmacie.company_id)
        transfert = Transfert.create({
            "picking_type_id": entrepot.out_type_id.id, "partner_id": self.partner_id.id,
            "location_id": entrepot.view_location_id.id, "location_dest_id": destination.id, "origin": origine,
            "chantrea_retour_motif": self.motif,
        })
        groupes = list(lignes.grouped(self._cle_mouvement).values())
        mouvements = self.env["stock.move"].sudo().with_company(pharmacie.company_id).create([{
            **self._valeurs_mouvement(groupe),
            "picking_id": transfert.id, "product_id": groupe.product_id.id, "product_uom": groupe.product_id.uom_id.id,
            "product_uom_qty": sum(groupe.mapped("quantite")),
            "location_id": entrepot.view_location_id.id, "location_dest_id": destination.id,
        } for groupe in groupes])
        transfert.action_confirm()
        for mouvement, groupe in zip(mouvements, groupes):
            mouvement.move_line_ids.unlink()
            self.env["stock.move.line"].sudo().create([{
                "move_id": mouvement.id, "picking_id": transfert.id, "product_id": ligne.product_id.id,
                "product_uom_id": ligne.product_id.uom_id.id, "lot_id": ligne.lot_id.id,
                "location_id": ligne.quant_id.location_id.id, "location_dest_id": destination.id,
                "quantity": ligne.quantite,
            } for ligne in groupe])
            mouvement.picked = True
        transfert.message_post(body=self.env._("Return prepared by %(user)s: %(lots)s", user=self.env.user.name,
                                               lots="; ".join(f"{l.lot_id.name} × {l.quantite:g}" for l in lignes)))
        _logger.info("Pharmacie %s : retour au fournisseur %s préparé (%s).", pharmacie.name,
                     self.partner_id.name, transfert.name)
        return {"type": "ir.actions.act_window", "res_model": "stock.picking", "res_id": transfert.id,
                "view_mode": "form", "name": transfert.name}


    def _cle_mouvement(self, ligne):
        """Lots réunis dans un même mouvement du retour : par produit (étendu par les achats, lot 15)."""
        return ligne.product_id

    def _valeurs_mouvement(self, lignes):
        """Valeurs propres au mouvement de ces lots (lignes d'un même produit)."""
        return {}


class ChantreaRetourFournisseurLigne(models.TransientModel):
    _name = "chantrea.retour.fournisseur.ligne"
    _description = "Return to supplier: lot"

    retour_id = fields.Many2one("chantrea.retour.fournisseur", string="Return", required=True, ondelete="cascade")
    quant_id = fields.Many2one("stock.quant", string="Stock", required=True, readonly=True)
    product_id = fields.Many2one(related="quant_id.product_id", string="Product")
    lot_id = fields.Many2one(related="quant_id.lot_id", string="Lot")
    expiration_date = fields.Datetime(related="quant_id.lot_id.expiration_date", string="Expiry")
    location_id = fields.Many2one(related="quant_id.location_id", string="Location")
    disponible = fields.Float(related="quant_id.quantity", string="In stock")
    quantite = fields.Float(string="To return", digits="Product Unit")

    @api.constrains("quantite")
    def _check_quantite(self):
        for ligne in self:
            if ligne.quantite < 0:
                raise UserError(self.env._("A quantity cannot be negative."))
