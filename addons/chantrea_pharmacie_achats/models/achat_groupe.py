"""Achat groupé pour plusieurs pharmacies (lot 15, D76).

Une fiche par fournisseur : une ligne par médicament et pharmacie, quantité dans l'unité du médicament,
préremplie par les besoins de chaque pharmacie (couverture du lot 7). Le prix est celui du fournisseur
pour la quantité totale. Deux livraisons, au choix par achat :

- « une pharmacie reçoit et répartit » : une commande dans la pharmacie qui reçoit ; à chaque réception
  validée, les parts des autres pharmacies partent par des transferts entre pharmacies (routes du lot 3)
  préparés avec les lots reçus (FEFO) et valorisés au prix d'achat ; une réception incomplète est
  répartie au prorata de ce qui reste à recevoir, parts arrondies à l'unité inférieure, le reste à la
  pharmacie qui reçoit ;
- « une commande par pharmacie » : livrée et facturée chez chacune, au prix obtenu sur le total.
"""
import logging
import math

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

LIVRAISONS = [("repartie", "One pharmacy receives and distributes"),
              ("par_pharmacie", "One order per pharmacy")]


class ChantreaAchatGroupe(models.Model):
    _name = "chantrea.achat.groupe"
    _description = "Grouped purchase"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default=lambda self: self.env._("New"))
    partner_id = fields.Many2one("res.partner", string="Supplier", required=True, tracking=True,
                                 domain="[('is_company', '=', True)]")
    date = fields.Date(string="Date", required=True, default=fields.Date.context_today)
    user_id = fields.Many2one("res.users", string="Buyer", default=lambda self: self.env.user, tracking=True)
    state = fields.Selection([("draft", "Draft"), ("ordered", "Ordered"), ("done", "Received"),
                              ("cancel", "Cancelled")], string="Status", default="draft", required=True,
                             readonly=True, tracking=True, copy=False)
    livraison = fields.Selection(LIVRAISONS, string="Delivery", required=True, default="repartie", tracking=True)
    pharmacie_reception_id = fields.Many2one(
        "chantrea.pharmacie", string="Received by", tracking=True,
        help="The pharmacy where the supplier delivers everything; it sends their share to the other pharmacies.")
    pharmacie_ids = fields.Many2many(
        "chantrea.pharmacie", string="Pharmacies", required=True,
        default=lambda self: self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)]))
    tous_les_produits = fields.Boolean(
        string="Also medicines not sold by this supplier",
        help="Fill from needs with every medicine to order, not only those in this supplier's price list or "
             "already bought from it.")
    note = fields.Text(string="Notes")
    ligne_ids = fields.One2many("chantrea.achat.groupe.ligne", "achat_id", string="Lines", copy=True)
    commande_ids = fields.One2many("purchase.order", "chantrea_achat_groupe_id", string="Purchase orders",
                                   readonly=True)
    transfert_ids = fields.Many2many("stock.picking", "chantrea_achat_groupe_transfert_rel", "achat_id", "picking_id",
                                     string="Transfers", readonly=True, copy=False)
    nb_commandes = fields.Integer(string="Orders", compute="_compute_nb")
    nb_transferts = fields.Integer(string="Transfers to pharmacies", compute="_compute_nb")
    a_confirmer = fields.Boolean(string="Orders to confirm", compute="_compute_nb")
    currency_id = fields.Many2one(related="pharmacie_reception_id.company_id.currency_id", string="Currency")
    montant = fields.Float(string="Amount (excl. tax)", compute="_compute_montant", digits="Product Price")
    alerte_marge = fields.Boolean(string="Margin too low", compute="_compute_montant")
    prix_acceptes = fields.Boolean(
        string="I accept the prices with a low margin", copy=False,
        help="Some purchase prices leave a margin on the public sale price below the minimum.")

    @api.depends("commande_ids.state", "transfert_ids")
    def _compute_nb(self):
        for achat in self:
            achat.nb_commandes = len(achat.commande_ids)
            achat.nb_transferts = len(achat.transfert_ids)
            achat.a_confirmer = any(c.state in ("draft", "sent") for c in achat.commande_ids)

    @api.depends("ligne_ids.montant", "ligne_ids.alerte_marge")
    def _compute_montant(self):
        for achat in self:
            achat.montant = sum(achat.ligne_ids.mapped("montant"))
            achat.alerte_marge = any(achat.ligne_ids.mapped("alerte_marge"))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals["name"] = self.env["ir.sequence"].next_by_code("chantrea.achat.groupe") or "/"
        achats = super().create(vals_list)
        achats._verifier_pharmacies_de_l_utilisateur()
        return achats

    def write(self, vals):
        resultat = super().write(vals)
        if {"pharmacie_ids", "pharmacie_reception_id", "ligne_ids"} & set(vals):
            self._verifier_pharmacies_de_l_utilisateur()
        return resultat

    def _verifier_pharmacies_de_l_utilisateur(self):
        """Les actions de l'achat travaillent en sudo (commandes, transferts) : toutes ses pharmacies doivent être
        celles de l'utilisateur, et chaque ligne pour une pharmacie de l'achat (audit du lot 16)."""
        if self.env.su:
            return
        for achat in self.sudo():
            pharmacies = achat.pharmacie_ids | achat.pharmacie_reception_id | achat.ligne_ids.pharmacie_id
            interdites = pharmacies.filtered(lambda p: p.company_id not in self.env.user.company_ids)
            if interdites:
                raise AccessError(self.env._("You have no access to %s.", ", ".join(interdites.mapped("name"))))
            hors_achat = achat.ligne_ids.pharmacie_id - achat.pharmacie_ids
            if hors_achat:
                raise UserError(self.env._("%s is not one of the pharmacies of this purchase.",
                                           ", ".join(hors_achat.mapped("name"))))

    @api.constrains("livraison", "pharmacie_reception_id", "pharmacie_ids")
    def _check_pharmacie_reception(self):
        for achat in self.filtered(lambda a: a.livraison == "repartie" and a.pharmacie_reception_id):
            if achat.pharmacie_reception_id not in achat.pharmacie_ids:
                raise UserError(self.env._("The pharmacy that receives must be one of the pharmacies of the purchase."))

    def _verifier_manager(self):
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can prepare or confirm a grouped purchase."))

    # Besoins (couverture du lot 7)

    def _unite_achat(self, produit):
        """Unité d'achat du fournisseur (son tarif de base), sinon celle du médicament."""
        fournisseur = self.partner_id.commercial_partner_id
        tarifs = produit.seller_ids.filtered(lambda s: s.partner_id.commercial_partner_id == fournisseur
                                             and s.product_id in (produit, self.env["product.product"]))
        return tarifs.sorted(lambda s: (s.min_qty, s.sequence, s.id))[:1].product_uom_id or produit.uom_id

    def _produits_du_fournisseur(self):
        fournisseur = self.partner_id.commercial_partner_id
        tarifs = self.env["product.supplierinfo"].sudo().search([("partner_id", "child_of", fournisseur.id)])
        achetes = self.env["purchase.order.line"].sudo().search(
            [("partner_id", "child_of", fournisseur.id), ("state", "=", "purchase")]).product_id
        return tarifs.product_tmpl_id.product_variant_ids | tarifs.product_id | achetes

    def action_remplir(self):
        """Ajoute ce qu'il faut pour revenir au maximum (délai + stock à garder) dans chaque pharmacie, pour les
        médicaments à commander ; les lignes déjà là gardent leur quantité, leur besoin est mis à jour."""
        self._verifier_manager()
        for achat in self.filtered(lambda a: a.state == "draft"):
            if not achat.pharmacie_ids:
                raise UserError(self.env._("Choose the pharmacies."))
            produits = None if achat.tous_les_produits else achat._produits_du_fournisseur()
            existantes = {(l.product_id, l.pharmacie_id): l for l in achat.ligne_ids}
            nouvelles = []
            couvertures = self.env["chantrea.couverture.stock"].sudo().search([
                ("pharmacie_id", "in", achat.pharmacie_ids.ids), ("medicament", "=", True),
                ("a_commander", "=", True)])
            for couverture in couvertures:
                produit = couverture.product_id
                if produits is not None and produit not in produits:
                    continue
                societe = couverture.company_id
                maximum = couverture.moyenne_prevue * (societe.chantrea_reappro_delai + societe.chantrea_reappro_couverture)
                besoin = math.ceil(maximum - couverture.stock_vendable - couverture.en_commande)
                if besoin <= 0:
                    continue
                # Arrondi à l'unité d'achat du fournisseur (boîtes entières).
                unite = achat._unite_achat(produit)
                if unite != produit.uom_id:
                    boites = math.ceil(produit.uom_id._compute_quantity(besoin, unite, round=False) - 1e-9)
                    besoin = unite._compute_quantity(boites, produit.uom_id, round=False)
                ligne = existantes.get((produit, couverture.pharmacie_id))
                if ligne:
                    ligne.besoin = besoin
                else:
                    nouvelles.append({"achat_id": achat.id, "product_id": produit.id,
                                      "pharmacie_id": couverture.pharmacie_id.id, "besoin": besoin, "quantite": besoin})
            self.env["chantrea.achat.groupe.ligne"].create(nouvelles)
            _logger.info("Achat groupé %s : %d lignes ajoutées d'après les besoins.", achat.name, len(nouvelles))
        return True

    # Commandes

    def _prix_fournisseur(self, produit, quantite, unite, societe, devise):
        """Prix du fournisseur dans l'unité d'achat et la devise de la commande, pour la quantité totale."""
        produit = produit.with_company(societe)
        tarif = produit._select_seller(partner_id=self.partner_id, quantity=quantite, uom_id=unite,
                                       date=fields.Date.context_today(self))
        if tarif:
            prix = produit.uom_id._compute_price(tarif.price_discounted, unite)  # remisé, à l'unité du produit
            return tarif.currency_id._convert(prix, devise, societe, fields.Date.context_today(self), round=False)
        prix = produit.uom_id._compute_price(produit.standard_price, unite)
        return societe.currency_id._convert(prix, devise, societe, fields.Date.context_today(self), round=False)

    def _devise(self, societe):
        return self.partner_id.with_company(societe).property_purchase_currency_id or societe.currency_id

    def _valeurs_commande(self, pharmacie, lignes):
        """Commande de la pharmacie pour ces lignes (une ligne de commande par médicament, quantité totale)."""
        pharmacie = pharmacie.sudo()
        societe = pharmacie.company_id
        devise = self._devise(societe)
        lignes_commande = []
        for produit, groupe in lignes.grouped("product_id").items():
            unite = self._unite_achat(produit)
            quantite = produit.uom_id._compute_quantity(sum(groupe.mapped("quantite")), unite, round=False)
            if unite != produit.uom_id:
                quantite = math.ceil(quantite - 1e-9)  # boîtes entières ; le surplus reste à qui reçoit
            total = produit.uom_id._compute_quantity(
                sum(self.ligne_ids.filtered(lambda l: l.product_id == produit).mapped("quantite")), unite)
            prix = self._prix_fournisseur(produit, total, unite, societe, devise)
            lignes_commande.append((produit, quantite, unite, prix))
        return {
            "partner_id": self.partner_id.id, "company_id": societe.id, "currency_id": devise.id,
            "picking_type_id": pharmacie.warehouse_id.in_type_id.id, "origin": self.name,
            "user_id": self.user_id.id, "chantrea_achat_groupe_id": self.id,
            "order_line": [(0, 0, {"product_id": p.id, "product_qty": q, "product_uom_id": u.id, "price_unit": prix})
                           for p, q, u, prix in lignes_commande],
        }, [prix for _p, _q, _u, prix in lignes_commande]

    def action_creer_commandes(self):
        """Demandes de prix : une dans la pharmacie qui reçoit, ou une par pharmacie."""
        self._verifier_manager()
        for achat in self:
            if achat.state != "draft":
                raise UserError(self.env._("The orders of %s are already created.", achat.name))
            lignes = achat.ligne_ids.filtered(lambda l: l.quantite > 0)
            if not lignes:
                raise UserError(self.env._("Add at least one medicine with a quantity."))
            if achat.livraison == "repartie":
                if not achat.pharmacie_reception_id:
                    raise UserError(self.env._("Choose the pharmacy that receives the goods."))
                groupes = {achat.pharmacie_reception_id: lignes}
            else:
                groupes = lignes.grouped("pharmacie_id")
            achat.check_access("write")
            Commande = self.env["purchase.order"].sudo()
            for pharmacie, groupe in groupes.items():
                valeurs, prix = achat._valeurs_commande(pharmacie, groupe)
                commande = Commande.with_company(valeurs["company_id"]).create(valeurs)
                # Prix pour la quantité totale (Odoo le recalculerait sur la quantité de la commande).
                for ligne, prix_ligne in zip(commande.order_line, prix):
                    ligne.write({"price_unit": prix_ligne, "technical_price_unit": prix_ligne})
            achat.state = "ordered"
            achat.message_post(body=self.env._("Requests for quotation created: %s",
                                               ", ".join(achat.commande_ids.mapped("name"))))
        return self.action_voir_commandes() if len(self) == 1 else True

    def action_confirmer_commandes(self):
        """Confirme les demandes de prix de l'achat ; les prix à marge trop faible doivent être acceptés."""
        self._verifier_manager()
        for achat in self:
            commandes = achat.commande_ids.filtered(lambda c: c.state in ("draft", "sent"))
            if not commandes:
                raise UserError(self.env._("No request for quotation to confirm."))
            marges = commandes.filtered("chantrea_alerte_marge")
            if marges and not achat.prix_acceptes:
                raise UserError(self.env._(
                    "Some purchase prices leave a margin below the minimum: tick \"I accept the prices with a low "
                    "margin\" or change them."))
            if marges:
                marges.sudo().write({"chantrea_prix_acceptes_par": self.env.user.id,
                                     "chantrea_prix_acceptes_le": fields.Datetime.now()})
            for commande in commandes:
                commande.with_company(commande.company_id).button_confirm()
            achat.message_post(body=self.env._("Orders confirmed: %s", ", ".join(commandes.mapped("name"))))
        return True

    def action_annuler(self):
        self._verifier_manager()
        for achat in self:
            if achat.commande_ids.filtered(lambda c: c.state == "purchase"):
                raise UserError(self.env._("Cancel the confirmed purchase orders first."))
            achat.commande_ids.filtered(lambda c: c.state != "cancel").sudo().button_cancel()
            achat.state = "cancel"
        return True

    def action_brouillon(self):
        self._verifier_manager()
        self.filtered(lambda a: a.state == "cancel" and not a.commande_ids.filtered(
            lambda c: c.state != "cancel")).write({"state": "draft"})
        return True

    def action_voir_commandes(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "purchase.order", "name": self.env._("Purchase orders"),
                "view_mode": "list,form", "domain": [("id", "in", self.commande_ids.ids)]}

    def action_voir_transferts(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "stock.picking", "name": self.env._("Transfers"),
                "view_mode": "list,form", "domain": [("id", "in", self.transfert_ids.ids)]}

    def action_voir_lignes(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.achat.groupe.ligne",
                "name": self.env._("Lines of %s", self.name), "view_mode": "list",
                "domain": [("achat_id", "=", self.id)],
                "context": {"group_by": ["product_id"], "default_achat_id": self.id}}

    # Réception et répartition

    def _chantrea_apres_reception(self, reception):
        """Appelé (en sudo) quand une réception d'une commande de l'achat est validée."""
        self.ensure_one()
        if self.livraison == "repartie":
            self._repartir(reception)
        en_attente = self.commande_ids.picking_ids.filtered(
            lambda p: p.picking_type_code == "incoming" and p.state not in ("done", "cancel"))
        if self.state == "ordered" and not en_attente and not self.commande_ids.filtered(
                lambda c: c.state in ("draft", "sent", "to approve")):
            self.state = "done"

    def _parts(self, recu, restes, source):
        """Parts de chaque ligne dans une réception : tout ce qui reste si la réception suffit, sinon au prorata
        de ce qui reste, à l'unité inférieure ; le reste (arrondis, surplus) va à la pharmacie qui reçoit."""
        total = sum(restes.values())
        if recu >= total - 1e-9:
            parts = dict(restes)
        else:
            parts = {ligne: math.floor(recu * reste / total + 1e-9) if total else 0 for ligne, reste in restes.items()}
        parts_autres = sum(q for ligne, q in parts.items() if ligne.pharmacie_id != source)
        return parts, recu - parts_autres

    def _repartir(self, reception):
        source = self.pharmacie_reception_id.sudo()
        destinations = {}  # pharmacie -> [(produit, quantité, [(lot, emplacement, quantité)], prix)]
        for produit, mouvements in reception.move_ids.filtered(
                lambda m: m.state == "done" and m.purchase_line_id).grouped("product_id").items():
            lignes = self.ligne_ids.filtered(lambda l: l.product_id == produit and l.quantite > 0)
            if not lignes:
                continue
            lignes_ml = mouvements.move_line_ids.filtered(lambda ml: ml.quantity_product_uom > 0)
            recu = sum(lignes_ml.mapped("quantity_product_uom"))
            restes = {ligne: max(ligne.quantite - ligne.quantite_repartie, 0.0) for ligne in lignes}
            parts, part_source = self._parts(recu, restes, source)
            # Lots reçus, à donner dans l'ordre FEFO.
            lots = [[ml.lot_id, ml.location_dest_id, ml.quantity_product_uom] for ml in lignes_ml.sorted(
                lambda ml: (ml.lot_id.expiration_date or fields.Datetime.now().replace(year=9999), ml.id))]
            ligne_commande = mouvements.purchase_line_id[:1]
            prix = ligne_commande.price_subtotal / ligne_commande.product_uom_qty / (
                ligne_commande.order_id.currency_rate or 1.0) if ligne_commande.product_uom_qty else 0.0
            for ligne, part in parts.items():
                if ligne.pharmacie_id == source:
                    continue
                ligne.quantite_repartie += part
                if part <= 0:
                    continue
                donnes, reste = [], part
                for lot in lots:
                    if reste <= 0:
                        break
                    pris = min(lot[2], reste)
                    if pris > 0:
                        donnes.append((lot[0], lot[1], pris))
                        lot[2] -= pris
                        reste -= pris
                destinations.setdefault(ligne.pharmacie_id, []).append((produit, part, donnes, prix))
            ligne_source = lignes.filtered(lambda l: l.pharmacie_id == source)[:1]
            if ligne_source:
                ligne_source.quantite_repartie += part_source
        for pharmacie, envois in destinations.items():
            self._preparer_transfert(source, pharmacie.sudo(), envois, reception)

    def _preparer_transfert(self, source, destination, envois, reception):
        """Transfert entre pharmacies (routes du lot 3) préparé avec les lots reçus, prêt à partir."""
        route = destination._route_depuis(source)
        origine = f"{self.name} ({reception.name}): {source.code} → {destination.code}"
        Regle = self.env["stock.rule"].sudo().with_context(
            allowed_company_ids=(destination.company_id | source.company_id).ids)
        Regle.run([
            Regle.Procurement(
                produit, quantite, produit.uom_id, destination.warehouse_id.lot_stock_id, origine, origine,
                destination.company_id,
                {"warehouse_id": destination.warehouse_id, "route_ids": route, "date_planned": fields.Datetime.now()})
            for produit, quantite, _lots, _prix in envois
        ])
        sorties = self.env["stock.picking"].sudo().search([
            ("origin", "=", origine), ("state", "not in", ("done", "cancel")),
            ("picking_type_id.warehouse_id", "=", source.warehouse_id.id)])
        for produit, _quantite, lots, prix in envois:
            mouvements = sorties.move_ids.filtered(lambda m: m.product_id == produit and m.state not in ("done", "cancel"))
            mouvement = mouvements[:1]
            if not mouvement:
                continue
            # Les lots de la réception, pas ceux qu'Odoo aurait réservés ailleurs dans le stock.
            mouvement.move_line_ids.unlink()
            self.env["stock.move.line"].sudo().create([{
                "move_id": mouvement.id, "picking_id": mouvement.picking_id.id, "product_id": produit.id,
                "product_uom_id": produit.uom_id.id, "lot_id": lot.id, "location_id": emplacement.id,
                "location_dest_id": mouvement.location_dest_id.id, "quantity": quantite,
            } for lot, emplacement, quantite in lots])
            # Valorisation au prix d'achat à l'arrivée dans la pharmacie servie.
            arrivees = mouvement.move_dest_ids
            while arrivees.filtered(lambda m: m.location_dest_id.usage != "internal" or m.company_id != destination.company_id):
                arrivees = arrivees.move_dest_ids
            (mouvement.move_dest_ids | arrivees).filtered(
                lambda m: m.company_id == destination.company_id).write({"chantrea_prix_achat": prix})
        self.transfert_ids |= sorties | sorties.move_ids.move_dest_ids.picking_id
        if sorties:
            sorties.message_post(body=self.env._("Share of %(pharmacy)s in the grouped purchase %(purchase)s, received "
                                                 "with %(reception)s.", pharmacy=destination.name, purchase=self.name,
                                                 reception=reception.name))
        _logger.info("Achat groupé %s : transfert %s préparé vers %s.", self.name, ", ".join(sorties.mapped("name")),
                     destination.name)


class ChantreaAchatGroupeLigne(models.Model):
    _name = "chantrea.achat.groupe.ligne"
    _description = "Grouped purchase: line"
    _order = "achat_id, product_id, pharmacie_id"

    achat_id = fields.Many2one("chantrea.achat.groupe", string="Grouped purchase", required=True, ondelete="cascade",
                               index=True)
    state = fields.Selection(related="achat_id.state", string="Status")
    product_id = fields.Many2one("product.product", string="Medicine", required=True,
                                 domain="[('is_storable', '=', True), ('purchase_ok', '=', True)]")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True)
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    besoin = fields.Float(string="Need", digits="Product Unit", readonly=True,
                          help="To bring the stock back to its maximum (supplier lead time + stock to keep), "
                               "rounded up to the supplier's unit.")
    quantite = fields.Float(string="Quantity", digits="Product Unit", help="In the unit of the medicine.")
    quantite_repartie = fields.Float(
        string="Received for this pharmacy", digits="Product Unit", readonly=True, copy=False,
        help="Share of this pharmacy in the receptions so far (sent by transfer, or kept by the pharmacy that "
             "receives).")
    quantite_recue = fields.Float(string="Received", compute="_compute_quantite_recue", digits="Product Unit")
    prix_unite = fields.Float(string="Price per unit", compute="_compute_prix", digits="Product Price",
                              help="Supplier price for the total quantity of the grouped purchase, per unit.")
    montant = fields.Float(string="Amount", compute="_compute_prix", digits="Product Price")
    marge = fields.Float(string="Margin (%)", compute="_compute_prix", digits=(16, 1))
    alerte_marge = fields.Boolean(string="Margin too low", compute="_compute_prix")

    _unique_produit_pharmacie = models.Constraint(
        "UNIQUE(achat_id, product_id, pharmacie_id)", "A medicine appears once per pharmacy in a grouped purchase.")

    @api.model_create_multi
    def create(self, vals_list):
        lignes = super().create(vals_list)
        lignes.achat_id._verifier_pharmacies_de_l_utilisateur()
        return lignes

    def write(self, vals):
        refuser_champs_serveur(self, vals, ("quantite_repartie",))
        resultat = super().write(vals)
        if {"pharmacie_id", "achat_id"} & set(vals):
            self.achat_id._verifier_pharmacies_de_l_utilisateur()
        return resultat

    @api.depends("quantite_repartie", "achat_id.livraison", "achat_id.commande_ids.order_line.qty_received")
    def _compute_quantite_recue(self):
        for ligne in self:
            achat = ligne.achat_id
            if achat.livraison == "repartie":
                ligne.quantite_recue = ligne.quantite_repartie
                continue
            commandes = achat.commande_ids.filtered(lambda c: c.company_id == ligne.pharmacie_id.company_id)
            lignes_commande = commandes.order_line.filtered(lambda l: l.product_id == ligne.product_id)
            ligne.quantite_recue = sum(l.product_uom_id._compute_quantity(l.qty_received, ligne.product_id.uom_id)
                                       for l in lignes_commande)

    @api.depends("product_id", "quantite", "achat_id.partner_id", "achat_id.ligne_ids.quantite",
                 "achat_id.pharmacie_reception_id")
    def _compute_prix(self):
        for ligne in self:
            achat, produit = ligne.achat_id, ligne.product_id
            if not produit or not achat.partner_id:
                ligne.prix_unite = ligne.montant = ligne.marge = 0.0
                ligne.alerte_marge = False
                continue
            societe = (achat.pharmacie_reception_id or ligne.pharmacie_id).sudo().company_id or self.env.company
            unite = achat._unite_achat(produit)
            total = produit.uom_id._compute_quantity(
                sum(achat.ligne_ids.filtered(lambda l: l.product_id == produit).mapped("quantite")), unite)
            prix = achat._prix_fournisseur(produit, total, unite, societe, societe.currency_id)
            prix_unite = unite._compute_price(prix, produit.uom_id)
            _vente, marge, faible = produit._chantrea_marge(prix_unite, societe)
            ligne.prix_unite, ligne.montant = prix_unite, prix_unite * ligne.quantite
            ligne.marge, ligne.alerte_marge = marge, faible
