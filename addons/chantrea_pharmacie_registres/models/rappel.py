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

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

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

    # Vide jusqu'au lancement : « Draft » s'affiche dans la langue de chacun.
    name = fields.Char(string="Number", readonly=True, copy=False)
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
    retour_ids = fields.Many2many("stock.picking", "chantrea_rappel_retour_rel", "rappel_id", "picking_id",
                                  string="Returns to supplier", readonly=True, copy=False)
    destruction_ids = fields.Many2many("chantrea.destruction", string="Destruction reports", readonly=True, copy=False)
    quantite_restante = fields.Float(
        string="Stock left", digits="Product Unit", compute="_compute_restant", compute_sudo=True,
        help="Stock of the recalled lots still in your pharmacies (quarantine, shelves, transit).")
    date_cloture = fields.Datetime(string="Closed on", readonly=True, copy=False)
    motif_cloture = fields.Text(string="Reason for closing with stock left",
                                help="Needed only to close a recall while stock of the lots is still in a pharmacy.")
    vente_ids = fields.One2many("chantrea.rappel.vente", "rappel_id", string="Sales")
    quantite_vendue = fields.Float(string="Quantity sold", digits="Product Unit", compute="_compute_ventes")
    nb_ventes = fields.Integer(string="Number of sales", compute="_compute_ventes")
    nb_a_prevenir = fields.Integer(string="Patients to tell", compute="_compute_ventes",
                                   help="Sales to a known patient or customer who has not been told yet.")
    nb_sans_patient = fields.Integer(string="Sales without a patient", compute="_compute_ventes",
                                     help="Nobody to call: put up a notice in the pharmacy.")

    def _est_visible(self, pharmacie):
        """Pharmacie de l'utilisateur (un manager les a toutes) ; un stock hors pharmacie (transit)
        compte pour tous. Les totaux d'un pharmacien portent ainsi sur ses pharmacies seulement."""
        return not pharmacie or pharmacie.company_id in self.env.user.company_ids

    @api.depends("stock_ids.quantite", "lot_ids")
    @api.depends_context("uid")
    def _compute_totaux(self):
        for rappel in self:
            stock = rappel.stock_ids.filtered(lambda l: self._est_visible(l.pharmacie_id))
            rappel.pharmacie_ids = stock.pharmacie_id
            rappel.quantite_trouvee = sum(stock.mapped("quantite"))
            rappel.nb_lots = len(rappel.lot_ids)

    def _quants_restants(self):
        """Stock des lots rappelés encore présent, toutes pharmacies (la clôture le vérifie en entier)."""
        self.ensure_one()
        return self.env["stock.quant"].sudo().search([
            ("lot_id", "in", self.lot_ids.ids), ("location_id.usage", "in", ("internal", "transit")),
            ("quantity", ">", 0)])

    @api.depends("lot_ids", "state")
    @api.depends_context("uid")
    def _compute_restant(self):
        for rappel in self:
            quants = (rappel._quants_restants().filtered(lambda q: self._est_visible(q.chantrea_pharmacie_id))
                      if rappel.state in ("active", "done") else [])
            rappel.quantite_restante = sum(q.quantity for q in quants)

    @api.depends("vente_ids.quantite", "vente_ids.prevenu", "vente_ids.identifie")
    def _compute_ventes(self):
        """Ventes visibles de l'utilisateur (celles de ses pharmacies)."""
        for rappel in self:
            ventes = rappel.vente_ids
            rappel.quantite_vendue = sum(ventes.mapped("quantite"))
            rappel.nb_ventes = len(ventes)
            rappel.nb_a_prevenir = len(ventes.filtered(lambda v: v.identifie and not v.prevenu))
            rappel.nb_sans_patient = len(ventes.filtered(lambda v: not v.identifie))

    @api.depends("name", "product_id")
    def _compute_display_name(self):
        for rappel in self:
            numero = rappel.name or self.env._("Draft")
            rappel.display_name = f"{numero} – {rappel.product_id.display_name}" if rappel.product_id else numero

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

    # Écrits seulement par le lancement, la clôture et les suites du rappel (audit du lot 16).
    _CHAMPS_SERVEUR = ("state", "name", "date_lancement", "lance_par_id", "stock_ids", "quarantaine_ids",
                       "retour_ids", "destruction_ids", "date_cloture")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
        return super().create(vals_list)

    def write(self, vals):
        """Une fois lancé, le rappel ne change plus de médicament ni de lots (ils sont en quarantaine)."""
        refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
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
            rappel._prevenir_les_pharmacies()
            rappel._mettre_a_jour_ventes()
            rappel.message_post(body=self.env._(
                "Recall launched by %(user)s: %(nb)s lot(s), %(qty)s found in %(pharmacies)s pharmacy(ies), "
                "moved to quarantine.", user=self.env.user.name, nb=len(lots), qty=rappel.quantite_trouvee,
                pharmacies=len(rappel.pharmacie_ids)))
            _logger.info("Rappel %s lancé par %s : %s, %d lot(s), %s trouvé(s).", rappel.name, self.env.user.login,
                         rappel.product_id.display_name, len(lots), rappel.quantite_trouvee)
        return True

    def _prevenir_les_pharmacies(self):
        """Activité pour le pharmacien responsable de chaque pharmacie (une seule par personne, avec
        toutes ses pharmacies) : mettre les boîtes de côté — le stock est en quarantaine dans Odoo,
        pas encore sur l'étagère — et prévenir l'équipe."""
        self.ensure_one()
        lots = ", ".join(self.lot_ids.sorted("name").mapped("name"))
        par_destinataire = {}
        # Stock trouvé au lancement : les quants, eux, sont déjà vides après le transfert en quarantaine.
        for pharmacie, trouve in self.stock_ids.filtered("pharmacie_id").grouped("pharmacie_id").items():
            par_destinataire.setdefault(pharmacie._destinataire_des_rappels(), []).append(
                (pharmacie, sum(trouve.mapped("quantite"))))
        for destinataire, pharmacies in par_destinataire.items():
            langue = self.with_context(lang=destinataire.lang or self.env.lang)
            details = Markup("").join(Markup("<li>%s</li>") % langue.env._(
                "%(pharmacy)s: %(qty)s", pharmacy=pharmacie.name, qty=f"{quantite:g}") for pharmacie, quantite in pharmacies)
            langue.activity_schedule(
                "mail.mail_activity_data_todo", user_id=destinataire.id,
                summary=langue.env._("Recall %(recall)s: put aside lot(s) %(lots)s", recall=self.name, lots=lots),
                note=Markup("<p>%s</p><ul>%s</ul>") % (langue.env._(
                    "%s is in quarantine in Odoo: take the boxes off the shelves now and tell the cashiers; "
                    "the tills refuse these lots.", self.product_id.display_name), details))

    # ------------------------------------------------------------------
    # Ventes du lot et patients à prévenir (D55)
    # ------------------------------------------------------------------
    def _mettre_a_jour_ventes(self):
        """Ajoute les ventes de caisse des lots rappelés qui ne sont pas encore sur la fiche (une vente
        faite hors ligne arrive plus tard) ; celles déjà là gardent leur suivi."""
        for rappel in self.sudo():
            noms = rappel.lot_ids.mapped("name")
            lignes = self.env["pos.pack.operation.lot"].sudo().search([
                ("lot_name", "in", noms), ("pos_order_line_id.product_id", "=", rappel.product_id.id),
                ("pos_order_line_id.qty", ">", 0),
                ("pos_order_line_id.order_id.state", "in", ("paid", "done", "invoiced"))])
            deja = set(rappel.vente_ids.order_line_id.ids)
            lots = {lot.name: lot for lot in rappel.lot_ids}
            nouvelles = [{"rappel_id": rappel.id, "order_line_id": ligne.pos_order_line_id.id,
                          "lot_id": lots[ligne.lot_name].id}
                         for ligne in lignes if ligne.pos_order_line_id.id not in deja]
            self.env["chantrea.rappel.vente"].sudo().create(nouvelles)
            if nouvelles and rappel.state == "active" and deja:
                rappel.message_post(body=self.env._("%s new sale(s) of the recalled lots found.", len(nouvelles)))
        return True

    def action_mettre_a_jour_ventes(self):
        self._verifier_pharmacien()
        self.check_access("read")
        return self._mettre_a_jour_ventes()

    # ------------------------------------------------------------------
    # Fin du rappel : retours, destructions, clôture (D56)
    # ------------------------------------------------------------------
    def _quarantaine_a_sortir(self):
        """Stock en quarantaine des lots rappelés, par pharmacie de l'utilisateur, hors pharmacies qui ont
        déjà un retour ou un procès-verbal de ce rappel en cours."""
        self.ensure_one()
        en_cours = (self.retour_ids.filtered(lambda t: t.state not in ("done", "cancel")).picking_type_id.warehouse_id
                    | self.destruction_ids.filtered(lambda d: d.state == "draft").pharmacie_id.warehouse_id)
        pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.user.company_ids.ids)])
        quants = self.env["stock.quant"].sudo().search([
            ("lot_id", "in", self.lot_ids.ids), ("quantity", ">", 0),
            ("location_id", "in", pharmacies.filtered(lambda p: p.warehouse_id not in en_cours).quarantaine_location_id.ids)])
        return quants.grouped("chantrea_pharmacie_id")

    def _verifier_en_cours(self):
        self._verifier_pharmacien()
        self.ensure_one()
        if self.state != "active":
            raise UserError(self.env._("This recall is not in progress."))
        self.check_access("write")

    def action_preparer_retours(self):
        """Un retour au fournisseur par pharmacie, avec le stock en quarantaine (assistant D48)."""
        self._verifier_en_cours()
        if not self.partner_id:
            raise UserError(self.env._("Choose the supplier who takes the recalled stock back (« Return to »)."))
        groupes = self._quarantaine_a_sortir()
        if not groupes:
            raise UserError(self.env._("No recalled stock in quarantine to send out in your pharmacies."))
        Retour = self.env["chantrea.retour.fournisseur"]
        for pharmacie, quants in groupes.items():
            retour = Retour.create({
                "pharmacie_id": pharmacie.id, "partner_id": self.partner_id.id, "motif": "recall", "note": self.name,
                "ligne_ids": [(0, 0, {"quant_id": q.id, "quantite": q.quantity}) for q in quants]})
            transfert = self.env["stock.picking"].browse(retour.action_preparer()["res_id"])
            self.sudo().retour_ids |= transfert
        self.message_post(body=self.env._("Returns to %(supplier)s prepared by %(user)s: %(returns)s.",
                                          supplier=self.partner_id.name, user=self.env.user.name,
                                          returns=", ".join(self.sudo().retour_ids.mapped("name"))))
        return self.action_voir_retours()

    def action_preparer_destructions(self):
        """Un procès-verbal de destruction par pharmacie, en brouillon, avec le stock en quarantaine (D49)."""
        self._verifier_en_cours()
        groupes = self._quarantaine_a_sortir()
        if not groupes:
            raise UserError(self.env._("No recalled stock in quarantine to send out in your pharmacies."))
        for pharmacie, quants in groupes.items():
            destruction = self.env["chantrea.destruction"].create({
                "pharmacie_id": pharmacie.id,
                "note": self.env._("Recall %(recall)s (%(reference)s)", recall=self.name, reference=self.reference or "-"),
                "ligne_ids": [(0, 0, {"product_id": q.product_id.id, "lot_id": q.lot_id.id,
                                      "location_id": q.location_id.id, "quantite": q.quantity}) for q in quants]})
            self.sudo().destruction_ids |= destruction
        return self.action_voir_destructions()

    def action_voir_retours(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "name": self.env._("Returns of %s", self.name),
                "res_model": "stock.picking", "view_mode": "list,form", "domain": [("id", "in", self.retour_ids.ids)]}

    def action_voir_destructions(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "name": self.env._("Destruction reports of %s", self.name),
                "res_model": "chantrea.destruction", "view_mode": "list,form",
                "domain": [("id", "in", self.destruction_ids.ids)]}

    def action_clore(self):
        """Clôture par un manager : plus de stock des lots, ou un motif pour le stock qui reste."""
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can close a recall."))
        for rappel in self:
            if rappel.state != "active":
                raise UserError(self.env._("This recall is not in progress."))
            rappel.check_access("write")
            restant = sum(rappel._quants_restants().mapped("quantity"))  # jamais la valeur en cache
            if restant and not rappel.motif_cloture:
                raise UserError(self.env._(
                    "%(qty)s of the recalled lots is still in the pharmacies: send it back or destroy it, or give "
                    "the reason for closing anyway.", qty=restant))
            rappel.sudo().write({"state": "done", "date_cloture": fields.Datetime.now()})
            rappel.sudo().activity_feedback(["mail.mail_activity_data_todo"])
            rappel.message_post(body=self.env._("Recall closed by %(user)s: %(qty)s left in the pharmacies.",
                                                user=self.env.user.name, qty=restant))
        return True

    def action_imprimer(self):
        return self.env.ref("chantrea_pharmacie_registres.action_rapport_rappel").report_action(self)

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
        if not (self.env.su or self.env.user.has_group(MANAGERS)) and self.filtered(lambda r: r.create_uid != self.env.user):
            raise AccessError(self.env._("Only its author or a pharmacies manager can delete a recall."))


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


class ChantreaRappelVente(models.Model):
    """Vente de caisse d'un lot rappelé : le patient à prévenir, et le suivi de l'appel (D55)."""
    _name = "chantrea.rappel.vente"
    _description = "Lot recall: sale"
    _order = "date desc, id desc"

    rappel_id = fields.Many2one("chantrea.rappel", string="Recall", required=True, ondelete="cascade", index=True)
    order_line_id = fields.Many2one("pos.order.line", string="Sale line", required=True, readonly=True,
                                    ondelete="cascade")
    order_id = fields.Many2one(related="order_line_id.order_id", store=True, string="Sale")
    date = fields.Datetime(related="order_line_id.order_id.date_order", store=True, string="Date")
    company_id = fields.Many2one(related="order_line_id.order_id.company_id", store=True, index=True,
                                 string="Branch")
    pharmacie_id = fields.Many2one(related="order_line_id.order_id.config_id.chantrea_pharmacie_id", store=True,
                                   string="Pharmacy")
    lot_id = fields.Many2one("stock.lot", string="Lot", readonly=True)
    quantite = fields.Float(related="order_line_id.qty", store=True, string="Quantity")
    partner_id = fields.Many2one(related="order_line_id.order_id.partner_id", store=True, string="Customer")
    delivrance_id = fields.Many2one(related="order_line_id.chantrea_delivrance_id", store=True,
                                    string="Prescription / exception")
    patient = fields.Char(string="Patient", compute="_compute_patient", store=True)
    telephone = fields.Char(string="Phone", compute="_compute_patient", store=True)
    identifie = fields.Boolean(string="Patient known", compute="_compute_patient", store=True)
    prevenu = fields.Boolean(string="Told")
    date_prevenu = fields.Datetime(string="Told on", readonly=True)
    prevenu_par_id = fields.Many2one("res.users", string="Told by", readonly=True)
    note = fields.Char(string="Note", help="How the patient was reached, what was agreed (bring the box back…).")

    _unique_ligne = models.Constraint("unique(rappel_id, order_line_id)", "This sale is already on the recall.")

    @api.depends("partner_id.name", "partner_id.phone", "delivrance_id.patient_nom", "delivrance_id.patient_telephone")
    def _compute_patient(self):
        """Patient de l'ordonnance, sinon client de la vente ; téléphone de l'ordonnance d'abord."""
        for vente in self.sudo():
            delivrance, client = vente.delivrance_id, vente.partner_id
            vente.patient = delivrance.patient_nom or client.name or False
            vente.telephone = delivrance.patient_telephone or client.phone or False
            vente.identifie = bool(vente.patient or vente.telephone)

    def write(self, vals):
        """Seul le suivi de l'appel se modifie ; cocher « Told » note qui et quand."""
        if not self.env.su and set(vals) - {"prevenu", "note"}:
            raise AccessError(self.env._("Only whether the patient was told can be changed on a recalled sale."))
        if "prevenu" in vals:
            vals = dict(vals, date_prevenu=fields.Datetime.now() if vals["prevenu"] else False,
                        prevenu_par_id=self.env.uid if vals["prevenu"] else False)
        return super().write(vals)


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _chantrea_controler(self):
        """Une vente d'un lot rappelé reçue après le lancement (caisse hors ligne) rejoint son rappel."""
        resultat = super()._chantrea_controler()
        noms = self.lines.pack_lot_ids.mapped("lot_name")
        if noms:
            self.env["chantrea.rappel"].sudo().search([
                ("state", "=", "active"), ("product_id", "in", self.lines.product_id.ids),
                ("lot_ids.name", "in", noms)])._mettre_a_jour_ventes()
        return resultat
