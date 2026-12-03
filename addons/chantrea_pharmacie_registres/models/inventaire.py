"""Feuille de comptage du stock d'une pharmacie (lot 9, D50).

Un pharmacien ouvre la feuille (périmètre, compteur) ; le compteur, qui peut être un assistant, saisit
les quantités par lot et par emplacement sans voir le stock théorique. Celui-ci n'est calculé qu'à la
fin du comptage, à l'instant où chaque ligne a été comptée (quantité actuelle moins les mouvements
faits depuis) : la pharmacie reste ouverte, une vente faite après le comptage ne crée pas d'écart.
"""
import logging
from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)

PERIMETRES = [("all", "All stock"), ("narcotics", "Narcotics and psychotropics"),
              ("location", "One location"), ("products", "Chosen products")]
ETATS = [("draft", "Draft"), ("counting", "Counting"), ("review", "To validate"),
         ("done", "Done"), ("cancel", "Cancelled")]
# Ce qu'un compteur qui n'est pas pharmacien peut écrire sur une ligne, et à la création d'une ligne.
CHAMPS_COMPTEUR = {"quantite_comptee", "comptee", "lot_nom", "peremption"}
CHAMPS_COMPTEUR_CREATION = CHAMPS_COMPTEUR | {"inventaire_id", "product_id", "lot_id", "location_id"}
CHAMPS_LIGNE_PREVUE = {"product_id", "lot_id", "location_id", "inventaire_id"}
# Feuille : ce qu'un compteur peut écrire, ce que seuls les boutons écrivent, ce qui est figé à l'ouverture.
CHAMPS_FEUILLE_COMPTEUR = {"ligne_ids", "note", "date_reference"}
CHAMPS_FEUILLE_ACTIONS = {"state", "name"}
CHAMPS_FEUILLE_BROUILLON = {"pharmacie_id", "perimetre", "location_id", "product_ids", "date"}


class ChantreaInventaire(models.Model):
    _name = "chantrea.inventaire"
    _description = "Stock count"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default=lambda self: self.env._("Draft"))
    pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", required=True, tracking=True,
        default=lambda self: self.env["chantrea.pharmacie"].search(
            [("company_id", "in", self.env.companies.ids)], limit=1))
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    stock_location_id = fields.Many2one(related="pharmacie_id.warehouse_id.lot_stock_id", string="Stock location")
    date = fields.Date(string="Date", required=True, default=fields.Date.context_today, tracking=True)
    perimetre = fields.Selection(PERIMETRES, string="Scope", required=True, default="all", tracking=True)
    location_id = fields.Many2one("stock.location", string="Location to count",
                                  domain="[('usage', '=', 'internal'), ('company_id', '=', company_id)]")
    product_ids = fields.Many2many("product.product", string="Products to count",
                                   domain="[('is_storable', '=', True)]")
    compteur_id = fields.Many2one(
        "res.users", string="Counted by", required=True, tracking=True, default=lambda self: self.env.user,
        domain="[('share', '=', False), ('company_ids', 'in', [company_id])]",
        help="The person who counts: an assistant or a pharmacist. They enter the quantities without seeing the stock.")
    date_reference = fields.Datetime(
        string="Counted at", tracking=True,
        help="Count on paper keyed in later: time at which the shelves were counted. "
             "Empty: each line is compared with the stock at the time its quantity is entered.")
    state = fields.Selection(ETATS, string="Status", default="draft", required=True, readonly=True, tracking=True,
                             copy=False)
    ligne_ids = fields.One2many("chantrea.inventaire.ligne", "inventaire_id", string="Lots")
    note = fields.Text(string="Notes")
    nb_lignes = fields.Integer(string="Lines", compute="_compute_totaux", compute_sudo=True)
    nb_a_compter = fields.Integer(string="To count", compute="_compute_totaux", compute_sudo=True)
    a_des_lots_trouves = fields.Boolean(string="Has lots found", compute="_compute_totaux", compute_sudo=True)
    # Stock théorique et écarts : jamais lisibles par un compteur qui n'est pas pharmacien (D50).
    nb_ecarts = fields.Integer(string="Variances", compute="_compute_totaux", compute_sudo=True,
                               groups="chantrea_pharmacie.groupe_pharmacien")
    valeur_ecarts = fields.Float(string="Variance value", compute="_compute_totaux", compute_sudo=True,
                                 digits="Product Price", groups="chantrea_pharmacie.groupe_pharmacien",
                                 help="Counted minus expected, at the cost of the branch. Negative: stock is missing.")

    @api.depends("ligne_ids.comptee", "ligne_ids.ecart", "ligne_ids.valeur_ecart", "ligne_ids.lot_nom")
    def _compute_totaux(self):
        for inventaire in self:
            lignes = inventaire.ligne_ids
            inventaire.nb_lignes = len(lignes)
            inventaire.nb_a_compter = len(lignes.filtered(lambda l: not l.comptee))
            inventaire.a_des_lots_trouves = bool(lignes.filtered("lot_nom"))
            inventaire.nb_ecarts = len(lignes.filtered(lambda l: l._a_un_ecart()))
            inventaire.valeur_ecarts = sum(lignes.mapped("valeur_ecart"))

    def _est_pharmacien(self):
        return self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")

    def _verifier_pharmacien(self):
        if not self._est_pharmacien():
            raise AccessError(self.env._("Only a pharmacist can open, review or cancel a stock count."))

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            vals_list = [{champ: valeur for champ, valeur in vals.items() if champ not in CHAMPS_FEUILLE_ACTIONS}
                         for vals in vals_list]
        return super().create(vals_list)

    def write(self, vals):
        """Le numéro et l'état ne changent que par les boutons, le périmètre qu'en brouillon ; un compteur
        qui n'est pas pharmacien n'écrit que ses lignes, pendant le comptage (la fiche les enregistre
        par la feuille)."""
        if not self.env.su:
            champs = set(vals)
            if champs & CHAMPS_FEUILLE_ACTIONS:
                raise AccessError(self.env._("The status of a stock count is changed with its buttons."))
            if champs & CHAMPS_FEUILLE_BROUILLON and self.filtered(lambda i: i.state != "draft"):
                raise UserError(self.env._("The scope of a count that has been started cannot be changed."))
            if not self._est_pharmacien():
                if champs - CHAMPS_FEUILLE_COMPTEUR:
                    raise AccessError(self.env._("Only a pharmacist can change a stock count."))
                if self.filtered(lambda i: i.state != "counting" or i.compteur_id != self.env.user):
                    raise AccessError(self.env._(
                        "You can only enter quantities on a count in progress that is assigned to you."))
        return super().write(vals)

    def _domaine_quants(self):
        """Stock à compter : tout ce que détient la pharmacie, quarantaine comprise, selon le périmètre."""
        self.ensure_one()
        domaine = [("chantrea_pharmacie_id", "=", self.pharmacie_id.id), ("location_id.usage", "=", "internal"),
                   ("quantity", "!=", 0)]
        if self.perimetre == "narcotics":
            domaine.append(("product_id.product_tmpl_id.chantrea_delivrance", "=", "stupefiant"))
        elif self.perimetre == "location":
            if not self.location_id:
                raise UserError(self.env._("Choose the location to count."))
            domaine.append(("location_id", "child_of", self.location_id.id))
        elif self.perimetre == "products":
            if not self.product_ids:
                raise UserError(self.env._("Choose the products to count."))
            domaine.append(("product_id", "in", self.product_ids.ids))
        return domaine

    def action_demarrer(self):
        """Numéro et lignes : une par produit, lot et emplacement en stock dans le périmètre."""
        self._verifier_pharmacien()
        for inventaire in self:
            if inventaire.state != "draft":
                raise UserError(self.env._("This count has already been started."))
            inventaire.check_access("write")
            pharmacie = inventaire.pharmacie_id.sudo()
            quants = self.env["stock.quant"].sudo().search(inventaire._domaine_quants())
            if not quants:
                raise UserError(self.env._("Nothing in stock in this scope."))
            cles = dict.fromkeys((q.product_id.id, q.lot_id.id, q.location_id.id) for q in quants)
            numero = self.env["ir.sequence"].sudo().next_by_code("chantrea.inventaire") or "0"
            inventaire.sudo().write({
                "name": f"INV/{pharmacie.code}/{inventaire.date.year}/{numero}", "state": "counting",
                "ligne_ids": [(0, 0, {"product_id": produit, "lot_id": lot, "location_id": emplacement,
                                      "ajoutee": False}) for produit, lot, emplacement in cles]})
            _logger.info("Pharmacie %s : comptage %s ouvert par %s (%d lignes, compteur %s).", pharmacie.name,
                         inventaire.name, self.env.user.login, len(cles), inventaire.compteur_id.login)
        return True

    def action_terminer(self):
        """Fin du comptage, par le compteur ou un pharmacien : stock théorique à l'instant de chaque
        comptage, écarts. Les lignes non comptées restent sans écart."""
        pharmacien = self._est_pharmacien()
        for inventaire in self:
            if inventaire.state != "counting":
                raise UserError(self.env._("This count is not in progress."))
            if not pharmacien and inventaire.compteur_id != self.env.user:
                raise AccessError(self.env._("Only the person counting or a pharmacist can finish this count."))
            inventaire.check_access("read")
            lignes = inventaire.sudo().ligne_ids
            if not lignes.filtered("comptee"):
                raise UserError(self.env._("Nothing has been counted yet."))
            lignes._verifier_lots()
            lignes._calculer_theorique()
            inventaire.sudo().state = "review"
            inventaire.sudo().message_post(body=self.env._(
                "Counting finished by %(user)s: %(counted)s line(s) counted, %(left)s not counted.",
                user=self.env.user.name, counted=len(lignes.filtered("comptee")),
                left=len(lignes.filtered(lambda l: not l.comptee))))
        if not pharmacien:
            # Le compteur ne voit pas les écarts : retour à ses comptages en cours.
            return self.env["ir.actions.act_window"]._for_xml_id("chantrea_pharmacie_registres.action_inventaires")
        return True

    def action_recompter(self):
        """Second comptage : les lignes en écart repartent au comptage, à l'aveugle."""
        self._verifier_pharmacien()
        for inventaire in self:
            if inventaire.state != "review":
                raise UserError(self.env._("Only a count waiting for validation can be recounted."))
            inventaire.check_access("write")
            ecarts = inventaire.ligne_ids.filtered(lambda l: l._a_un_ecart())
            if not ecarts:
                raise UserError(self.env._("No variance to recount."))
            ecarts.sudo().write({"comptee": False, "quantite_comptee": 0, "quantite_theorique": 0,
                                 "date_comptage": False, "compte_par_id": False})
            inventaire.sudo().state = "counting"
        return True

    def action_annuler(self):
        self._verifier_pharmacien()
        if self.filtered(lambda i: i.state == "done"):
            raise UserError(self.env._("A validated count cannot be cancelled: the stock has been adjusted."))
        self.check_access("write")
        self.sudo().state = "cancel"
        return True

    def action_voir_lignes(self):
        """Lignes de la feuille en pleine page, avec recherche (produit, code-barres, lot)."""
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "chantrea_pharmacie_registres.action_inventaire_lignes")
        action.update({
            "name": self.name, "domain": [("inventaire_id", "=", self.id)],
            "context": {"default_inventaire_id": self.id, "default_location_id": self.stock_location_id.id,
                        "search_default_a_compter": self.state == "counting",
                        "chantrea_a_l_aveugle": self.state == "counting"}})
        return action

    @api.ondelete(at_uninstall=False)
    def _unlink_brouillon(self):
        if self.filtered(lambda i: i.state not in ("draft", "cancel")):
            raise UserError(self.env._("Only a draft or cancelled count can be deleted."))


class ChantreaInventaireLigne(models.Model):
    _name = "chantrea.inventaire.ligne"
    _description = "Stock count: lot"
    _order = "inventaire_id, location_id, product_id, id"

    inventaire_id = fields.Many2one("chantrea.inventaire", string="Stock count", required=True, ondelete="cascade",
                                    index=True)
    pharmacie_id = fields.Many2one(related="inventaire_id.pharmacie_id", store=True, string="Pharmacy")
    company_id = fields.Many2one(related="inventaire_id.company_id", store=True, string="Branch")
    date = fields.Date(related="inventaire_id.date", store=True, string="Date")
    state = fields.Selection(related="inventaire_id.state", store=True, string="Status")
    product_id = fields.Many2one("product.product", string="Product", required=True,
                                 domain="[('is_storable', '=', True)]")
    lot_id = fields.Many2one("stock.lot", string="Lot", domain="[('product_id', '=', product_id)]")
    lot_nom = fields.Char(string="Lot found",
                          help="Lot printed on the box when it is not in the list: created when the count is validated.")
    peremption = fields.Date(string="Expiry of the lot found", help="Expiry date printed on the box of a lot found.")
    expiration_date = fields.Datetime(related="lot_id.expiration_date", string="Expiry")
    location_id = fields.Many2one("stock.location", string="Location", required=True,
                                  domain="[('usage', '=', 'internal'), ('company_id', '=', company_id)]")
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    stupefiant = fields.Boolean(string="Narcotic", compute="_compute_stupefiant", store=True)
    ajoutee = fields.Boolean(string="Added by hand", default=True, readonly=True,
                             help="Found on the shelf, not in the stock when the count was started.")
    quantite_comptee = fields.Float(string="Counted quantity", digits="Product Unit")
    comptee = fields.Boolean(string="Counted", help="Tick it for a lot that is no longer on the shelf (quantity 0).")
    date_comptage = fields.Datetime(string="Counted on", readonly=True)
    compte_par_id = fields.Many2one("res.users", string="Counted by", readonly=True)
    quantite_theorique = fields.Float(string="Expected", digits="Product Unit", readonly=True,
                                      groups="chantrea_pharmacie.groupe_pharmacien",
                                      help="Stock at the time the line was counted.")
    ecart = fields.Float(string="Variance", digits="Product Unit", compute="_compute_ecart", store=True,
                         groups="chantrea_pharmacie.groupe_pharmacien",
                         help="Counted minus expected. Negative: stock is missing.")
    cout_unitaire = fields.Float(string="Unit cost", digits="Product Price", compute="_compute_cout", store=True,
                                 help="Cost of the product in the branch, fixed at validation.")
    valeur_ecart = fields.Float(string="Variance value", digits="Product Price", compute="_compute_ecart", store=True,
                                groups="chantrea_pharmacie.groupe_pharmacien")

    @api.depends("product_id.product_tmpl_id.chantrea_delivrance")
    def _compute_stupefiant(self):
        for ligne in self:
            ligne.stupefiant = ligne.product_id.product_tmpl_id.chantrea_delivrance == "stupefiant"

    @api.depends("product_id", "inventaire_id.company_id")
    def _compute_cout(self):
        for ligne in self:
            if ligne.state != "done":
                ligne.cout_unitaire = ligne.product_id.with_company(ligne.inventaire_id.company_id).standard_price

    @api.depends("comptee", "quantite_comptee", "quantite_theorique", "cout_unitaire", "inventaire_id.state")
    def _compute_ecart(self):
        """Pas d'écart tant que le comptage est en cours : le stock théorique n'est pas encore calculé."""
        for ligne in self:
            connu = ligne.comptee and ligne.inventaire_id.state in ("review", "done")
            ligne.ecart = ligne.quantite_comptee - ligne.quantite_theorique if connu else 0.0
            ligne.valeur_ecart = ligne.ecart * ligne.cout_unitaire

    def _a_un_ecart(self):
        self.ensure_one()
        return bool(self.comptee and self.product_id.uom_id.compare(self.ecart, 0))

    def _nom(self):
        self.ensure_one()
        lot = self.lot_id.name or self.lot_nom
        return f"{self.product_id.display_name}, lot {lot}" if lot else self.product_id.display_name

    # ------------------------------------------------------------------
    # Saisie
    # ------------------------------------------------------------------
    def _verifier_saisie(self, inventaires, champs, autorises):
        """Un compteur saisit pendant le comptage, sur sa feuille ; un pharmacien corrige aussi pendant
        la revue ; plus rien ne change une fois la feuille validée ou annulée."""
        if self.env.su:
            return
        pharmacien = self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")
        for inventaire in inventaires:
            if inventaire.state not in ("counting", "review"):
                raise UserError(self.env._("The lines of %s can no longer be changed.", inventaire.name))
            if pharmacien:
                continue
            if inventaire.state != "counting" or inventaire.compteur_id != self.env.user:
                raise AccessError(self.env._(
                    "You can only enter quantities on a count in progress that is assigned to you."))
            if set(champs) - autorises:
                raise AccessError(self.env._("Only the counted quantities can be entered."))

    @api.model
    def _valeurs_de_comptage(self, vals):
        """Saisir une quantité compte la ligne ; décocher « Counted » l'efface."""
        vals = dict(vals)
        if "quantite_comptee" in vals and "comptee" not in vals:
            vals["comptee"] = True
        if "comptee" in vals and "date_comptage" not in vals:
            if vals["comptee"]:
                vals.update(date_comptage=fields.Datetime.now(), compte_par_id=self.env.uid)
            else:
                vals.update(quantite_comptee=0, date_comptage=False, compte_par_id=False)
        return vals

    @api.model_create_multi
    def create(self, vals_list):
        inventaires = self.env["chantrea.inventaire"].browse(
            {vals.get("inventaire_id") for vals in vals_list if vals.get("inventaire_id")})
        for vals in vals_list:
            self._verifier_saisie(inventaires, vals, CHAMPS_COMPTEUR_CREATION)
        lignes = super().create([self._valeurs_de_comptage(vals) for vals in vals_list])
        lignes._recalculer_en_revue()
        return lignes

    def write(self, vals):
        self._verifier_saisie(self.inventaire_id, vals, CHAMPS_COMPTEUR)
        if not self.env.su and CHAMPS_LIGNE_PREVUE & set(vals) and self.filtered(lambda l: not l.ajoutee):
            raise UserError(self.env._("The product, lot and location of a line of the count cannot be changed."))
        resultat = super().write(self._valeurs_de_comptage(vals))
        if {"quantite_comptee", "comptee", "lot_id", "location_id", "product_id"} & set(vals):
            self._recalculer_en_revue()
        return resultat

    def unlink(self):
        if not self.env.su and self.filtered(lambda l: l.inventaire_id.state not in ("counting", "review")
                                             or not l.ajoutee):
            raise UserError(self.env._("Only a line added by hand can be removed, while the count is open."))
        return super().unlink()

    def _recalculer_en_revue(self):
        """Une quantité corrigée pendant la revue est comparée au stock de cet instant."""
        en_revue = self.filtered(lambda l: l.inventaire_id.state == "review")
        if en_revue:
            en_revue._calculer_theorique()

    # ------------------------------------------------------------------
    # Fin du comptage
    # ------------------------------------------------------------------
    def _verifier_lots(self):
        """Lots trouvés rattachés à un lot connu ; pas deux lignes pour le même lot au même endroit ;
        lot (et péremption d'un nouveau lot de médicament) obligatoires sur une ligne comptée."""
        lignes = self.sudo()
        for ligne in lignes.filtered(lambda l: l.lot_nom and not l.lot_id):
            lot = self.env["stock.lot"].sudo().search([
                ("product_id", "=", ligne.product_id.id), ("name", "=", ligne.lot_nom.strip()),
                ("company_id", "in", [False, ligne.company_id.id])], limit=1)
            if lot:
                ligne.write({"lot_id": lot.id, "lot_nom": False, "peremption": False})
        vues = set()
        for ligne in lignes:
            cle = (ligne.product_id.id, ligne.lot_id.id or (ligne.lot_nom or "").strip(), ligne.location_id.id)
            if cle in vues:
                raise UserError(self.env._("%s is on two lines for the same location: keep one.", ligne._nom()))
            vues.add(cle)
            if not ligne.comptee or ligne.lot_id:
                continue
            if ligne.product_id.tracking != "none" and not ligne.lot_nom:
                raise UserError(self.env._("%s: enter the lot printed on the box.", ligne._nom()))
            if ligne.lot_nom and ligne.quantite_comptee > 0 and not ligne.peremption \
                    and ligne.product_id.product_tmpl_id.chantrea_medicament:
                raise UserError(self.env._("%s: enter the expiry date printed on the box.", ligne._nom()))

    def _calculer_theorique(self):
        """Stock de chaque ligne comptée à l'instant de son comptage (à l'heure de la feuille pour un
        comptage sur papier) : quantité actuelle, moins ce qui est entré et plus ce qui est sorti depuis."""
        lignes = self.sudo()
        comptees = lignes.filtered("comptee")
        (lignes - comptees).write({"quantite_theorique": 0})
        if not comptees:
            return
        maintenant = fields.Datetime.now()
        instants = {ligne.id: ligne.inventaire_id.date_reference or ligne.date_comptage or maintenant
                    for ligne in comptees}
        produits, emplacements = comptees.product_id.ids, comptees.location_id.ids
        actuel = defaultdict(float)
        for quant in self.env["stock.quant"].sudo().search(
                [("product_id", "in", produits), ("location_id", "in", emplacements)]):
            actuel[quant.product_id.id, quant.lot_id.id, quant.location_id.id] += quant.quantity
        # Mouvements faits depuis le premier comptage : (instant, quantité signée) par produit, lot, emplacement.
        depuis = defaultdict(list)
        for mouvement in self.env["stock.move.line"].sudo().search([
                ("state", "=", "done"), ("date", ">", min(instants.values())), ("product_id", "in", produits),
                "|", ("location_id", "in", emplacements), ("location_dest_id", "in", emplacements)]):
            quantite = mouvement.quantity_product_uom
            depuis[mouvement.product_id.id, mouvement.lot_id.id, mouvement.location_dest_id.id].append(
                (mouvement.date, quantite))
            depuis[mouvement.product_id.id, mouvement.lot_id.id, mouvement.location_id.id].append(
                (mouvement.date, -quantite))
        for ligne in comptees:
            cle = (ligne.product_id.id, ligne.lot_id.id, ligne.location_id.id)
            ligne.quantite_theorique = actuel[cle] - sum(
                quantite for date, quantite in depuis[cle] if date > instants[ligne.id])
