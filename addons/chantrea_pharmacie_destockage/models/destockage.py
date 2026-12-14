"""Déstockage des lots bientôt périmés (lot 32, D140, D141, D143).

Chaque nuit, après le risque de péremption (lot 7) et l'équilibrage (lot 26) : un lot qui périmera avant d'être
vendu, qu'aucun transfert proposé ou validé ne sauve et qui n'est pas dans un retour au fournisseur en cours, devient
une proposition de remise au palier atteint (jours restant avant la péremption). Un manager de la pharmacie la valide
(prix réduit modifiable, jamais sous le coût sans motif) ou la refuse ; la caisse applique alors d'office le prix
réduit à ce lot. À l'arrêt (30 jours avant la péremption) la remise s'arrête, le lot passe en quarantaine et le
pharmacien responsable doit le rendre au fournisseur ou le détruire.
"""
import logging
import math
from collections import defaultdict

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.tools import format_amount

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur
from odoo.addons.chantrea_pharmacie_prix.models.product_template import arrondi_haut

_logger = logging.getLogger(__name__)

MANAGERS = "chantrea_pharmacie.groupe_manager"
PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
ETATS = [
    ("proposee", "To validate"),
    ("en_cours", "Discount in progress"),
    ("remplacee", "Replaced by the next step"),
    ("terminee", "Sold out"),
    ("arretee", "Stopped, in quarantine"),
    ("refusee", "Refused"),
]
# Remises appliquées par la caisse (lot validé) à un moment ou à un autre : une vente faite pendant leur période les
# justifie, même si elles sont finies depuis (vente hors ligne arrivée plus tard).
ETATS_VALIDES = ("en_cours", "remplacee", "terminee", "arretee")
TOLERANCE_PRIX = 0.005  # le prix payé est arrondi au centime par la caisse


class ChantreaDestockage(models.Model):
    _name = "chantrea.destockage"
    _description = "Short-expiry discount"
    _inherit = ["mail.thread", "pos.load.mixin"]
    _order = "state_ordre, expiration_date, id desc"

    name = fields.Char(string="Reference", required=True, readonly=True, copy=False, default="/")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, readonly=True, index=True,
                                   ondelete="cascade")
    company_id = fields.Many2one(related="pharmacie_id.company_id", store=True, index=True, string="Branch")
    currency_id = fields.Many2one(related="company_id.currency_id")
    product_id = fields.Many2one("product.product", string="Product", required=True, readonly=True, index=True,
                                 ondelete="cascade")
    product_tmpl_id = fields.Many2one(related="product_id.product_tmpl_id", store=True, string="Product template")
    medicament = fields.Boolean(related="product_tmpl_id.chantrea_medicament", string="Is a medicine")
    classe_id = fields.Many2one(related="product_tmpl_id.chantrea_classe_id", store=True, string="Therapeutic class")
    categ_id = fields.Many2one(related="product_tmpl_id.categ_id", store=True, string="Product category")
    lot_id = fields.Many2one("stock.lot", string="Lot", required=True, readonly=True, index=True, ondelete="cascade")
    lot_nom = fields.Char(related="lot_id.name", store=True, string="Lot number")
    expiration_date = fields.Datetime(related="lot_id.expiration_date", store=True, string="Expiry date")
    jours_restants = fields.Integer(string="Days left", compute="_compute_jours_restants")
    state = fields.Selection(ETATS, string="Status", default="proposee", required=True, readonly=True, index=True,
                             tracking=True)
    state_ordre = fields.Integer(string="Status order", compute="_compute_state_ordre", store=True)
    palier = fields.Integer(string="Step", readonly=True, help="1: first step (furthest from expiry), then 2, 3.")
    remise_palier = fields.Float(string="Step discount (%)", digits=(5, 1), readonly=True)
    quantite_stock = fields.Float(string="In stock when proposed", digits="Product Unit", readonly=True)
    quantite_a_risque = fields.Float(string="Would expire unsold", digits="Product Unit", readonly=True,
                                     help="Quantity of the lot still in stock at its expiry date at the current pace "
                                          "of sales, when proposed.")
    quantite_en_stock = fields.Float(string="In stock", digits="Product Unit", compute="_compute_quantite_en_stock",
                                     help="Quantity of the lot in the sellable stock of the pharmacy (quarantine "
                                          "excluded).")
    prix_public = fields.Monetary(string="Normal price", readonly=True,
                                  help="Price of the product in the pharmacy (its pricelist) when proposed.")
    cout = fields.Float(string="Unit cost", digits="Product Price", readonly=True, groups=MANAGERS,
                        help="Cost of the product in the pharmacy (excluding taxes) when proposed.")
    prix_plancher = fields.Monetary(string="Lowest price at cost", readonly=True, groups=MANAGERS,
                                    help="Lowest rounded price whose amount excluding taxes covers the cost.")
    plafonne = fields.Boolean(string="Limited by the cost", readonly=True,
                              help="The step discount would sell below cost: the price is kept at cost.")
    prix_reduit = fields.Monetary(string="Short-expiry price", required=True, tracking=True,
                                  help="Price applied by the till to this lot: the normal price less the step "
                                       "discount, rounded up like the sale prices, never below cost unless forced.")
    remise = fields.Float(string="Discount (%)", digits=(5, 1), compute="_compute_remise", store=True)
    sous_le_cout = fields.Boolean(string="Below cost", compute="_compute_remise", store=True, groups=MANAGERS)
    motif_forcage = fields.Char(string="Reason for selling below cost", tracking=True,
                                help="Required to validate a price below cost.")
    motif_refus = fields.Char(string="Reason for refusal", tracking=True)
    decide_par_id = fields.Many2one("res.users", string="Decided by", readonly=True)
    decide_le = fields.Datetime(string="Decided on", readonly=True)
    debut = fields.Datetime(string="Discount from", readonly=True)
    fin = fields.Datetime(string="Discount until", readonly=True)
    precedente_id = fields.Many2one("chantrea.destockage", string="Previous step", readonly=True, ondelete="set null")
    pastilles_imprimees = fields.Boolean(string="Stickers printed", readonly=True, copy=False,
                                         help="The short-expiry stickers of this step were printed.")
    ligne_ids = fields.One2many("pos.order.line", "chantrea_destockage_id", string="Sales", readonly=True)
    quantite_vendue = fields.Float(string="Sold at a discount", digits="Product Unit", compute="_compute_ventes",
                                   store=True)
    valeur_evitee = fields.Monetary(string="Saved from expiry", compute="_compute_ventes", store=True,
                                    help="Value at cost of the quantities sold at the short-expiry price.")
    remise_accordee = fields.Monetary(string="Discounts given", compute="_compute_ventes", store=True,
                                      help="Short-expiry discounts on the sales of this lot.")
    peut_decider = fields.Boolean(string="Can decide", compute="_compute_peut_decider")

    _une_ouverte = models.UniqueIndex("(pharmacie_id, lot_id) WHERE state = 'proposee'")
    _une_en_cours = models.UniqueIndex("(pharmacie_id, lot_id) WHERE state = 'en_cours'")
    _check_prix_reduit = models.Constraint("CHECK(prix_reduit >= 0)", "The short-expiry price cannot be negative.")

    # Écrits seulement par l'application : un manager ne change que le prix réduit et les motifs (audit du lot 16).
    _CHAMPS_LIBRES = ("prix_reduit", "motif_forcage", "motif_refus")

    # ------------------------------------------------------------------
    # Champs calculés
    # ------------------------------------------------------------------
    @api.depends("state")
    def _compute_state_ordre(self):
        ordre = {"proposee": 0, "en_cours": 1, "remplacee": 2, "terminee": 3, "arretee": 4, "refusee": 5}
        for destockage in self:
            destockage.state_ordre = ordre.get(destockage.state, 9)

    @api.depends("expiration_date")
    def _compute_jours_restants(self):
        aujourd_hui = fields.Date.context_today(self)
        for destockage in self:
            date = destockage.expiration_date
            destockage.jours_restants = (date.date() - aujourd_hui).days if date else 0

    @api.depends("prix_reduit", "prix_public", "prix_plancher")
    def _compute_remise(self):
        for destockage in self:
            public = destockage.prix_public
            destockage.remise = (1 - destockage.prix_reduit / public) * 100.0 if public else 0.0
            plancher = destockage.sudo().prix_plancher
            destockage.sous_le_cout = destockage.prix_reduit < plancher - 1e-6

    def _compute_quantite_en_stock(self):
        quantites = self._chantrea_quantites_en_stock()
        for destockage in self:
            destockage.quantite_en_stock = quantites.get((destockage.pharmacie_id.id, destockage.lot_id.id), 0.0)

    def _chantrea_boites(self):
        """Nombre de boîtes du lot en stock : quantité convertie dans le plus grand conditionnement du produit (boîte
        de 30 comprimés, lot 4), arrondie au-dessus ; à l'unité sans conditionnement."""
        self.ensure_one()
        produit = self.sudo().product_id
        quantite = self.quantite_en_stock
        conditionnements = produit.product_tmpl_id.uom_ids.filtered(
            lambda u: u != produit.uom_id and produit.uom_id._has_common_reference(u))
        if conditionnements:
            boite = min(conditionnements, key=lambda u: produit.uom_id._compute_quantity(1.0, u, round=False))
            quantite = produit.uom_id._compute_quantity(quantite, boite, round=False)
        return math.ceil(quantite - 1e-6) if quantite > 0 else 0

    def _chantrea_quantites_en_stock(self, sans_reserve=True):
        """{(pharmacie, lot): quantité dans le stock vendable de la pharmacie}, quarantaine exclue ; sans le stock mis
        de côté (`sans_reserve`), sauf pour dire un lot épuisé."""
        resultat = defaultdict(float)
        for pharmacie, destockages in self.sudo().grouped("pharmacie_id").items():
            groupes = self.env["stock.quant"].sudo()._read_group(
                [("location_id", "child_of", pharmacie.warehouse_id.lot_stock_id.id),
                 ("location_id", "!=", pharmacie.quarantaine_location_id.id),
                 ("lot_id", "in", destockages.lot_id.ids), ("quantity", ">", 0)],
                ["lot_id"], ["quantity:sum"])
            for lot, quantite in groupes:
                resultat[(pharmacie.id, lot.id)] += quantite
        # Stock mis de côté (commande à distance prête, lot 34, D150) : sera vendu au prix de la préparation.
        reserves = self.env["chantrea.stock.reserve"]._quantites(self.sudo().pharmacie_id) if sans_reserve else {}
        for cle, reserve in reserves.items():
            if cle in resultat:
                resultat[cle] = max(resultat[cle] - reserve, 0.0)
        return resultat

    @api.depends("ligne_ids.qty", "ligne_ids.chantrea_destockage_montant", "ligne_ids.order_id.state", "cout")
    def _compute_ventes(self):
        for destockage in self:
            lignes = destockage.sudo().ligne_ids.filtered(lambda l: l.order_id.state in ("paid", "done", "invoiced"))
            destockage.quantite_vendue = sum(lignes.mapped("qty"))
            destockage.valeur_evitee = destockage.quantite_vendue * destockage.sudo().cout
            destockage.remise_accordee = sum(lignes.mapped("chantrea_destockage_montant"))

    @api.depends_context("uid")
    def _compute_peut_decider(self):
        manager = self.env.user.has_group(MANAGERS)
        for destockage in self:
            destockage.peut_decider = manager and destockage._chantrea_sa_pharmacie()

    def _chantrea_sa_pharmacie(self):
        """La pharmacie est à l'utilisateur (lue sur la pharmacie elle-même, pas sur la proposition)."""
        self.ensure_one()
        return self.sudo().pharmacie_id.company_id in self.env.user.company_ids

    # ------------------------------------------------------------------
    # Écritures
    # ------------------------------------------------------------------
    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("Short-expiry discounts are proposed by the application."))
        for vals in vals_list:
            if vals.get("name", "/") == "/":
                vals["name"] = self.env["ir.sequence"].next_by_code("chantrea.destockage") or "/"
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, [nom for nom in vals if nom not in self._CHAMPS_LIBRES])
        if not self.env.su and set(vals) & set(self._CHAMPS_LIBRES):
            self._chantrea_verifier_manager()
            if any(destockage.state != "proposee" for destockage in self):
                raise UserError(self.env._("A short-expiry discount already decided cannot be modified."))
            if "prix_reduit" in vals:
                for destockage in self:
                    if vals["prix_reduit"] <= 0:
                        # Prix négatif : remise de plus de 100 %, la caisse rendait de l'argent (audit du lot 33).
                        raise UserError(self.env._("%s: the short-expiry price must be above zero.",
                                                   destockage.name))
                    if vals["prix_reduit"] > destockage.prix_public + 1e-6:
                        raise UserError(self.env._("%s: the short-expiry price cannot be above the normal price.",
                                                   destockage.name))
        return super().write(vals)

    def _chantrea_verifier_manager(self):
        if self.env.su:
            return
        if not self.env.user.has_group(MANAGERS):
            raise AccessError(self.env._("Only a pharmacies manager validates or refuses a short-expiry discount."))
        for destockage in self:
            if not destockage._chantrea_sa_pharmacie():
                raise AccessError(self.env._("You do not manage the pharmacy of %s.", destockage.name))

    # ------------------------------------------------------------------
    # Prix réduit (D141)
    # ------------------------------------------------------------------
    @api.model
    def _chantrea_prix(self, pharmacie, produit, remise):
        """Prix normal dans la pharmacie (sa liste de prix), coût, prix plancher au coût et prix réduit arrondi au
        pas supérieur du prix public (D129), jamais sous le plancher."""
        pharmacie = pharmacie.sudo()
        societe = pharmacie.company_id
        produit = produit.sudo().with_company(societe)
        liste = pharmacie.pricelist_id
        prix_public = liste._get_product_price(produit, 1.0) if liste else produit.lst_price
        _coefficient, pas = produit.product_tmpl_id._chantrea_regle_prix(societe.root_id)
        cout = produit.standard_price
        hors_taxes = produit._chantrea_hors_taxes(prix_public, societe) if prix_public else 0.0
        ratio = hors_taxes / prix_public if prix_public and hors_taxes else 1.0
        plancher = arrondi_haut(cout / ratio, pas) if cout > 0 else 0.0
        prix = arrondi_haut(prix_public * (1 - remise / 100.0), pas)
        plafonne = prix < plancher - 1e-6
        prix = min(max(prix, plancher), prix_public)
        return {"prix_public": prix_public, "cout": cout, "prix_plancher": plancher, "prix_reduit": prix,
                "plafonne": plafonne}

    # ------------------------------------------------------------------
    # Calcul de la nuit (D140)
    # ------------------------------------------------------------------
    @api.model
    def _chantrea_palier(self, pharmacie, jours):
        """(rang, remise) du palier atteint à ``jours`` de la péremption, ou (0, 0) : avant le premier palier, ou
        à l'arrêt."""
        racine = pharmacie.sudo().company_id.root_id
        if jours <= racine.chantrea_destockage_arret:
            return 0, 0.0
        atteint = (0, 0.0)
        for rang, (seuil, remise) in enumerate(racine._chantrea_paliers_destockage(), start=1):
            if jours <= seuil:
                atteint = (rang, remise)
        return atteint

    @api.model
    def _chantrea_sauves(self, pharmacies):
        """{(pharmacie, lot): quantité} partant dans un transfert d'équilibrage proposé ou validé (lot 26)."""
        sauves = defaultdict(float)
        for ligne in self.env["chantrea.equilibrage.ligne"].sudo().search_fetch(
                [("source_id", "in", pharmacies.ids), ("state", "in", ("proposee", "validee")),
                 ("lot_id", "!=", False), ("quantite", ">", 0)], ["source_id", "lot_id", "quantite"]):
            sauves[(ligne.source_id.id, ligne.lot_id.id)] += ligne.quantite
        return sauves

    @api.model
    def _chantrea_en_retour(self, pharmacies):
        """{(pharmacie, lot)} dans un retour au fournisseur pas encore fait (lot 8)."""
        par_entrepot = {p.warehouse_id.id: p.id for p in pharmacies}
        lignes = self.env["stock.move.line"].sudo().search_fetch(
            [("state", "not in", ("done", "cancel")), ("lot_id", "!=", False),
             ("location_dest_id.usage", "=", "supplier"),
             ("location_id.warehouse_id", "in", list(par_entrepot))], ["lot_id", "location_id"])
        return {(par_entrepot[l.location_id.warehouse_id.id], l.lot_id.id) for l in lignes}

    @api.model
    def _chantrea_proposer(self, pharmacies=None):
        """Propositions de la nuit : une par lot et par pharmacie, au palier atteint ; une proposition en attente
        suit le palier ; une remise en cours ou refusée n'est reproposée qu'au palier suivant ; une proposition en
        attente dont le lot n'est plus à risque (vendu, sauvé par un transfert, rendu) est retirée."""
        Pharmacie = self.env["chantrea.pharmacie"].sudo()
        pharmacies = (Pharmacie.search([]) if pharmacies is None else pharmacies).sudo()
        aujourd_hui = fields.Date.context_today(self)
        risques = self.env["chantrea.risque.peremption"].sudo().search(
            [("pharmacie_id", "in", pharmacies.ids), ("quantite_a_risque", ">", 0)])
        sauves = self._chantrea_sauves(pharmacies)
        en_retour = self._chantrea_en_retour(pharmacies)
        existantes = self.sudo().search([("pharmacie_id", "in", pharmacies.ids),
                                         ("state", "in", ("proposee", "en_cours", "refusee"))])
        ouvertes, en_cours, refusees = {}, {}, defaultdict(int)
        for destockage in existantes:
            cle = (destockage.pharmacie_id.id, destockage.lot_id.id)
            if destockage.state == "proposee":
                ouvertes[cle] = destockage
            elif destockage.state == "en_cours":
                en_cours[cle] = destockage
            else:
                refusees[cle] = max(refusees[cle], destockage.palier)
        gardees = self.browse()
        nouvelles = []
        for risque in risques:
            pharmacie, lot, produit = risque.pharmacie_id, risque.lot_id, risque.product_id
            cle = (pharmacie.id, lot.id)
            if not lot.expiration_date or not produit.product_tmpl_id._chantrea_destockable():
                continue
            if cle in en_retour or risque.quantite_a_risque - sauves.get(cle, 0.0) <= 0:
                continue
            rang, remise = self._chantrea_palier(pharmacie, (lot.expiration_date.date() - aujourd_hui).days)
            if not rang or rang <= refusees.get(cle, 0):
                continue
            actuelle = en_cours.get(cle)
            if actuelle and rang <= actuelle.palier:
                continue
            valeurs = {"palier": rang, "remise_palier": remise, "quantite_stock": risque.quantite,
                       "quantite_a_risque": risque.quantite_a_risque, "precedente_id": actuelle.id if actuelle else False}
            ouverte = ouvertes.get(cle)
            if ouverte and ouverte.palier == rang:
                ouverte.write({"quantite_stock": risque.quantite, "quantite_a_risque": risque.quantite_a_risque})
                gardees |= ouverte
                continue
            valeurs.update(self._chantrea_prix(pharmacie, produit, remise))
            if ouverte:  # palier suivant atteint avant la décision : la proposition le suit
                ouverte.write(valeurs)
                gardees |= ouverte
            else:
                nouvelles.append(dict(valeurs, pharmacie_id=pharmacie.id, product_id=produit.id, lot_id=lot.id))
        (self.browse([o.id for o in ouvertes.values()]) - gardees).unlink()
        creees = self.sudo().create(nouvelles)
        _logger.info("Déstockage : %d nouvelle(s) proposition(s), %d mise(s) à jour.", len(creees), len(gardees))
        return creees | gardees

    @api.model
    def _chantrea_arreter(self, pharmacies=None):
        """À l'arrêt (D143) : remise arrêtée, reste du lot en quarantaine, activité pour le pharmacien responsable
        (retour au fournisseur ou destruction) ; une proposition pas encore décidée est retirée. Une remise dont le lot
        n'a plus de stock vendable est terminée."""
        domaine = [("state", "in", ("proposee", "en_cours"))]
        if pharmacies is not None:
            domaine.append(("pharmacie_id", "in", pharmacies.ids))
        ouvertes = self.sudo().search(domaine)
        aujourd_hui = fields.Date.context_today(self)
        maintenant = fields.Datetime.now()
        a_arreter = ouvertes.filtered(lambda d: d.expiration_date and (d.expiration_date.date() - aujourd_hui).days
                                      <= d.pharmacie_id.company_id.root_id.chantrea_destockage_arret)
        a_arreter.filtered(lambda d: d.state == "proposee").unlink()
        a_arreter = a_arreter.exists()
        for destockage in a_arreter:
            destockage._chantrea_mettre_en_quarantaine()
        a_arreter.write({"state": "arretee", "fin": maintenant})
        en_cours = (ouvertes - a_arreter).exists().filtered(lambda d: d.state == "en_cours")
        quantites = en_cours._chantrea_quantites_en_stock(sans_reserve=False)
        epuises = en_cours.filtered(lambda d: quantites.get((d.pharmacie_id.id, d.lot_id.id), 0.0) <= 0)
        epuises.write({"state": "terminee", "fin": maintenant})
        return a_arreter, epuises

    def _chantrea_mettre_en_quarantaine(self):
        self.ensure_one()
        pharmacie = self.pharmacie_id.sudo()
        quants = self.env["stock.quant"].sudo().search([
            ("location_id", "child_of", pharmacie.warehouse_id.lot_stock_id.id),
            ("location_id", "!=", pharmacie.quarantaine_location_id.id),
            ("lot_id", "=", self.lot_id.id), ("quantity", ">", 0)])
        transfert = pharmacie._chantrea_mettre_en_quarantaine(quants, origine=self.name) if quants else False
        destinataire = pharmacie._destinataire_des_rappels()
        if not destinataire:
            return transfert
        langue = self.with_context(lang=destinataire.lang or self.env.lang)
        quantite = sum(quants.mapped("quantity"))
        self.lot_id.sudo().activity_schedule(
            "mail.mail_activity_data_todo", user_id=destinataire.id,
            date_deadline=min(self.expiration_date.date(), fields.Date.context_today(self)),
            summary=langue.env._("Short-expiry sale stopped: return or destroy %(product)s, lot %(lot)s (%(pharmacy)s)",
                                 product=self.product_id.display_name, lot=self.lot_id.name, pharmacy=pharmacie.name),
            note=Markup("<p>%s</p>") % langue.env._(
                "%(qty)s moved to quarantine (%(reference)s): the lot expires on %(date)s. Return it to the supplier "
                "(Return to supplier) or destroy it (Destruction report).", qty=quantite, reference=self.name,
                date=self.expiration_date.strftime("%d/%m/%Y")))
        return transfert

    @api.model
    def _chantrea_nuit(self, pharmacies=None):
        """Après l'équilibrage : arrêts et fins de stock, puis propositions."""
        self._chantrea_arreter(pharmacies)
        return self._chantrea_proposer(pharmacies)

    def action_recalculer(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can recompute the short-expiry discounts."))
        pharmacies = self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.user.company_ids.ids)])
        self.env["chantrea.risque.peremption"]._chantrea_recalculer(pharmacies)
        self._chantrea_nuit(pharmacies)
        return {"type": "ir.actions.client", "tag": "soft_reload"}

    # ------------------------------------------------------------------
    # Décision d'un manager (D140, D141)
    # ------------------------------------------------------------------
    def action_valider(self):
        self._chantrea_verifier_manager()
        a_valider = self.filtered(lambda d: d.state == "proposee")
        if not a_valider:
            raise UserError(self.env._("Select short-expiry discounts to validate."))
        maintenant = fields.Datetime.now()
        for destockage in a_valider:
            destockage._chantrea_verifier_garde_fous()
            precedente = self.sudo().search([("pharmacie_id", "=", destockage.pharmacie_id.id),
                                             ("lot_id", "=", destockage.lot_id.id), ("state", "=", "en_cours")])
            precedente.write({"state": "remplacee", "fin": maintenant})
            # Écrit tout de suite : sinon, plusieurs validations d'un coup envoyaient « en cours » avant
            # « remplacée » à la base (une seule remise en cours par lot ; base de charge, lot 33).
            precedente.flush_recordset(["state"])
            destockage.sudo().write({"state": "en_cours", "debut": maintenant, "decide_par_id": self.env.uid,
                                     "decide_le": maintenant, "precedente_id": precedente[:1].id or destockage.sudo().precedente_id.id})
            message = self.env._("Validated by %(user)s: %(price)s instead of %(normal)s (−%(discount)s %%).",
                                 user=self.env.user.name, price=format_amount(self.env, destockage.prix_reduit,
                                                                              destockage.currency_id),
                                 normal=format_amount(self.env, destockage.prix_public, destockage.currency_id),
                                 discount=round(destockage.remise, 1))
            if destockage.sudo().sous_le_cout:
                message += " " + self.env._("Below cost, forced: %s", destockage.motif_forcage)
            destockage.sudo().message_post(body=message)
        return True

    def _chantrea_verifier_garde_fous(self):
        """Revérifiés à la validation : une proposition peut attendre ; entre-temps le médicament devient exclu,
        le lot approche de l'arrêt, ou le prix passe sous le coût sans motif."""
        self.ensure_one()
        destockage = self.sudo()
        if not destockage.product_tmpl_id._chantrea_destockable():
            raise UserError(self.env._("%s can no longer get a short-expiry discount (prescription medicine, narcotic "
                                       "or excluded class).", destockage.product_id.display_name))
        if not self._chantrea_palier(destockage.pharmacie_id, destockage.jours_restants)[0]:
            raise UserError(self.env._("Lot %s is too close to its expiry date: it goes to quarantine.",
                                       destockage.lot_id.name))
        if destockage.sous_le_cout and not (destockage.motif_forcage or "").strip():
            raise UserError(self.env._(
                "%(reference)s: %(price)s is below cost. Give the reason for selling below cost first, or raise the "
                "price.", reference=destockage.name,
                price=format_amount(self.env, destockage.prix_reduit, destockage.currency_id)))

    def action_refuser(self):
        self._chantrea_verifier_manager()
        a_refuser = self.filtered(lambda d: d.state == "proposee")
        if not a_refuser:
            raise UserError(self.env._("Select short-expiry discounts to refuse."))
        sans_motif = a_refuser.filtered(lambda d: not (d.motif_refus or "").strip())
        if sans_motif:
            raise UserError(self.env._("Give the reason for the refusal first (column « Reason for refusal »): %s.",
                                       ", ".join(sans_motif.mapped("name"))))
        a_refuser.sudo().write({"state": "refusee", "decide_par_id": self.env.uid,
                                "decide_le": fields.Datetime.now()})
        return True

    def action_ouvrir(self):
        """Fiche de la remise : prix, décision et historique (forçage sous le coût compris)."""
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": self._name, "res_id": self.id, "view_mode": "form",
                "views": [(False, "form")], "target": "current"}

    def action_imprimer_pastilles(self):
        destockages = self.filtered(lambda d: d.state == "en_cours")
        if not destockages:
            raise UserError(self.env._("Select short-expiry discounts in progress to print their stickers."))
        return {
            "type": "ir.actions.act_window", "res_model": "chantrea.destockage.pastilles", "view_mode": "form",
            "target": "new", "name": self.env._("Print short-expiry stickers"),
            "context": {"default_destockage_ids": [(6, 0, destockages.ids)]},
        }

    # ------------------------------------------------------------------
    # Caisse : remises en cours de la pharmacie, hors ligne comprise (D142)
    # ------------------------------------------------------------------
    @api.model
    def _load_pos_data_domain(self, data, config):
        return [("pharmacie_id", "=", config.chantrea_pharmacie_id.id), ("state", "=", "en_cours")]

    @api.model
    def _load_pos_data_fields(self, config):
        return ["id", "name", "lot_nom", "product_id", "prix_reduit", "remise_palier", "expiration_date"]

    @api.model
    def _load_pos_data_search_read(self, data, config):
        # Les caissiers ne lisent pas les remises : lecture limitée à celles de la pharmacie de leur caisse.
        return super(ChantreaDestockage, self.sudo())._load_pos_data_search_read(data, config)

    def _server_date_to_domain(self, domain):
        return domain  # une remise peut finir sans être modifiée : toujours tout recharger

    @api.model
    def _chantrea_valide_pour(self, pharmacie, produit, noms_lots, date):
        """Remise validée de ce lot dans la pharmacie à la date de la vente (la plus forte si plusieurs)."""
        if not (pharmacie and noms_lots and date):
            return self.browse()
        return self.sudo().search(
            [("pharmacie_id", "=", pharmacie.id), ("product_id", "=", produit.id), ("lot_nom", "in", noms_lots),
             ("state", "in", ETATS_VALIDES), ("debut", "<=", date), "|", ("fin", "=", False), ("fin", ">", date)],
            order="prix_reduit, id desc", limit=1)
