"""Rappels de lots (lot 10, D54).

Un pharmacien prépare la fiche d'après l'avis du fabricant, du Ministère ou du fournisseur ; un manager
des pharmacies la lance, car un rappel touche toutes les pharmacies : les lots sont marqués « rappelés »,
leur stock part en quarantaine partout, l'état du stock trouvé est figé et chaque pharmacien responsable
concerné reçoit une activité pour mettre les boîtes de côté.
"""
import logging

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)

SOURCES = [("manufacturer", "Manufacturer"), ("ministry", "Ministry of Health"), ("supplier", "Supplier"),
           ("internal", "Internal decision")]
ETATS = [("draft", "Draft"), ("active", "In progress"), ("done", "Closed"), ("cancel", "Cancelled")]
MANAGERS = "chantrea_pharmacie.groupe_manager"
PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


class ChantreaRappel(models.Model):
    _name = "chantrea.rappel"
    _description = "Lot recall"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date_lancement desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default=lambda self: self.env._("Draft"))
    state = fields.Selection(ETATS, string="Status", default="draft", required=True, readonly=True, tracking=True,
                             copy=False)
    product_id = fields.Many2one(
        "product.product", string="Medicine", required=True, tracking=True,
        domain="[('product_tmpl_id.chantrea_medicament', '=', True), ('tracking', '=', 'lot')]")
    tous_les_lots = fields.Boolean(string="All lots", tracking=True,
                                   help="The notice recalls every lot of this medicine, whatever its number.")
    lot_ids = fields.Many2many("stock.lot", string="Recalled lots", domain="[('product_id', '=', product_id)]")
    source = fields.Selection(SOURCES, string="Recalled by", required=True, default="manufacturer", tracking=True)
    reference = fields.Char(string="Notice reference", tracking=True,
                            help="Number or reference of the recall notice received.")
    date_avis = fields.Date(string="Notice date", default=fields.Date.context_today, tracking=True)
    motif = fields.Text(string="Reason", help="Why the lots are recalled, as written in the notice.")
    partner_id = fields.Many2one(
        "res.partner", string="Return to", tracking=True,
        help="Supplier who takes the recalled stock back. Proposed: the supplier of the last reception of these lots.")
    note = fields.Text(string="Notes")
    date_lancement = fields.Datetime(string="Launched on", readonly=True, copy=False)
    lance_par_id = fields.Many2one("res.users", string="Launched by", readonly=True, copy=False)
    stock_ids = fields.One2many("chantrea.rappel.stock", "rappel_id", string="Stock found", readonly=True)
    quarantaine_ids = fields.Many2many("stock.picking", "chantrea_rappel_quarantaine_rel", "rappel_id",
                                       "picking_id", string="Moves to quarantine", readonly=True, copy=False)
    pharmacie_ids = fields.Many2many("chantrea.pharmacie", string="Pharmacies concerned",
                                     compute="_compute_totaux", compute_sudo=True)
    quantite_trouvee = fields.Float(string="Quantity found", digits="Product Unit", compute="_compute_totaux",
                                    compute_sudo=True)
    nb_lots = fields.Integer(string="Lots", compute="_compute_totaux", compute_sudo=True)

    @api.depends("stock_ids.quantite", "lot_ids")
    def _compute_totaux(self):
        for rappel in self:
            rappel.pharmacie_ids = rappel.stock_ids.pharmacie_id
            rappel.quantite_trouvee = sum(rappel.stock_ids.mapped("quantite"))
            rappel.nb_lots = len(rappel.lot_ids)

    @api.depends("name", "product_id")
    def _compute_display_name(self):
        for rappel in self:
            rappel.display_name = (f"{rappel.name} – {rappel.product_id.display_name}"
                                   if rappel.product_id else rappel.name)

    @api.onchange("product_id")
    def _onchange_product_id(self):
        self.lot_ids = self.lot_ids.filtered(lambda lot: lot.product_id == self.product_id)

    @api.onchange("lot_ids", "tous_les_lots")
    def _onchange_lots(self):
        if not self.partner_id and self.lot_ids:
            self.partner_id = self.lot_ids._chantrea_fournisseur()

    def _verifier_pharmacien(self):
        if not (self.env.su or self.env.user.has_group(PHARMACIENS)):
            raise AccessError(self.env._("Only a pharmacist can prepare a recall."))

    def write(self, vals):
        """Une fois lancé, le rappel ne change plus de médicament ni de lots (ils sont en quarantaine)."""
        if not self.env.su and {"product_id", "lot_ids", "tous_les_lots"} & set(vals) and self.filtered(
                lambda r: r.state != "draft"):
            raise UserError(self.env._("The medicine and lots of a launched recall cannot be changed."))
        return super().write(vals)

    # ------------------------------------------------------------------
    # Lancement
    # ------------------------------------------------------------------
    def _lots_rappeles(self):
        self.ensure_one()
        if self.tous_les_lots:
            return self.env["stock.lot"].sudo().search([("product_id", "=", self.product_id.id)])
        return self.lot_ids.sudo()

    def action_lancer(self):
        """Lots marqués, stock de toutes les pharmacies en quarantaine, stock trouvé, activités."""
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can launch a recall: it concerns every pharmacy."))
        for rappel in self:
            if rappel.state != "draft":
                raise UserError(self.env._("This recall has already been launched."))
            rappel.check_access("write")
            lots = rappel._lots_rappeles()
            if not lots:
                raise UserError(self.env._("Choose the recalled lots, or tick « All lots »."))
            rappel = rappel.sudo()
            numero = self.env["ir.sequence"].next_by_code("chantrea.rappel") or "0"
            rappel.write({"name": f"RCL/{fields.Date.context_today(rappel).year}/{numero}", "state": "active",
                          "lot_ids": [(6, 0, lots.ids)], "date_lancement": fields.Datetime.now(),
                          "lance_par_id": self.env.uid})
            lots.write({"chantrea_rappele": True})
            quants = self.env["stock.quant"].sudo().search([
                ("lot_id", "in", lots.ids), ("location_id.usage", "in", ("internal", "transit")),
                ("quantity", ">", 0)])
            rappel.stock_ids = [(0, 0, {
                "pharmacie_id": quant.chantrea_pharmacie_id.id, "location_id": quant.location_id.id,
                "lot_id": quant.lot_id.id, "quantite": quant.quantity,
                "deja_en_quarantaine": quant.chantrea_en_quarantaine}) for quant in quants]
            # Quarantaine : le stock vendable de chaque pharmacie (le transit et la quarantaine restent).
            for pharmacie, groupe in quants.filtered(lambda q: q.chantrea_pharmacie_id and not q.chantrea_en_quarantaine
                                                     ).grouped("chantrea_pharmacie_id").items():
                stock = groupe.filtered(lambda q: q.location_id._child_of(pharmacie.warehouse_id.lot_stock_id))
                if stock:
                    rappel.quarantaine_ids |= pharmacie._chantrea_mettre_en_quarantaine(stock, origine=rappel.name)
            rappel._prevenir_les_pharmacies(quants)
            rappel.message_post(body=self.env._(
                "Recall launched by %(user)s: %(nb)s lot(s), %(qty)s found in %(pharmacies)s pharmacy(ies), "
                "moved to quarantine.", user=self.env.user.name, nb=len(lots), qty=rappel.quantite_trouvee,
                pharmacies=len(rappel.pharmacie_ids)))
            _logger.info("Rappel %s lancé par %s : %s, %d lot(s), %s trouvé(s).", rappel.name, self.env.user.login,
                         rappel.product_id.display_name, len(lots), rappel.quantite_trouvee)
        return True

    def _prevenir_les_pharmacies(self, quants):
        """Activité pour le pharmacien responsable de chaque pharmacie (une seule par personne, avec
        toutes ses pharmacies) : mettre les boîtes de côté — le stock est en quarantaine dans Odoo,
        pas encore sur l'étagère — et prévenir l'équipe."""
        self.ensure_one()
        lots = ", ".join(self.lot_ids.sorted("name").mapped("name"))
        par_destinataire = {}
        for pharmacie, trouve in quants.filtered("chantrea_pharmacie_id").grouped("chantrea_pharmacie_id").items():
            par_destinataire.setdefault(pharmacie._destinataire_des_rappels(), []).append(
                (pharmacie, sum(trouve.mapped("quantity"))))
        for destinataire, pharmacies in par_destinataire.items():
            langue = self.with_context(lang=destinataire.lang or self.env.lang)
            details = Markup("").join(Markup("<li>%s</li>") % langue.env._(
                "%(pharmacy)s: %(qty)s", pharmacy=pharmacie.name, qty=quantite) for pharmacie, quantite in pharmacies)
            langue.activity_schedule(
                "mail.mail_activity_data_todo", user_id=destinataire.id,
                summary=langue.env._("Recall %(recall)s: put aside lot(s) %(lots)s", recall=self.name, lots=lots),
                note=Markup("<p>%s</p><ul>%s</ul>") % (langue.env._(
                    "%s is in quarantine in Odoo: take the boxes off the shelves now and tell the cashiers; "
                    "the tills refuse these lots.", self.product_id.display_name), details))

    def action_annuler(self):
        """Un rappel préparé par erreur s'annule avant d'être lancé."""
        self._verifier_pharmacien()
        if self.filtered(lambda r: r.state != "draft"):
            raise UserError(self.env._("A launched recall cannot be cancelled: close it once the stock is gone."))
        self.check_access("write")
        self.sudo().state = "cancel"
        return True

    @api.ondelete(at_uninstall=False)
    def _unlink_brouillon(self):
        if self.filtered(lambda r: r.state not in ("draft", "cancel")):
            raise UserError(self.env._("Only a draft or cancelled recall can be deleted."))


class ChantreaRappelStock(models.Model):
    """Stock d'un lot rappelé trouvé au lancement, figé : par pharmacie, emplacement et lot."""
    _name = "chantrea.rappel.stock"
    _description = "Lot recall: stock found"
    _order = "pharmacie_id, lot_id, location_id"

    rappel_id = fields.Many2one("chantrea.rappel", string="Recall", required=True, ondelete="cascade", index=True)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    location_id = fields.Many2one("stock.location", string="Location", readonly=True)
    lot_id = fields.Many2one("stock.lot", string="Lot", readonly=True)
    quantite = fields.Float(string="Quantity", digits="Product Unit", readonly=True)
    deja_en_quarantaine = fields.Boolean(string="Already in quarantine", readonly=True)


class StockLot(models.Model):
    _inherit = "stock.lot"

    chantrea_rappele = fields.Boolean(
        string="Recalled", readonly=True, copy=False, index=True,
        help="Recalled by the manufacturer, the Ministry or the supplier: never sold, kept in quarantine.")
