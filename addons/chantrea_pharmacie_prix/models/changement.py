"""Prix changés (lot 27, D130) : propositions de nouveaux prix publics validées par un manager, et historique."""
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

from .product_template import ORIGINE_PRIX
from .referentiels import MANAGERS

ORIGINES = [
    ("calcul", "Nightly computation"),
    ("achat", "Purchase confirmed"),
    ("manuel", "Changed by hand"),
    ("proposition", "Price change validated"),
]


class ChantreaPrixChangement(models.Model):
    _name = "chantrea.prix.changement"
    _description = "Sale price change to validate"
    _order = "state_ordre, ecart_absolu desc, id desc"

    product_tmpl_id = fields.Many2one("product.template", string="Product", required=True, readonly=True,
                                      ondelete="cascade", index=True)
    medicament = fields.Boolean(related="product_tmpl_id.chantrea_medicament", string="Is a medicine")
    classe_id = fields.Many2one(related="product_tmpl_id.chantrea_classe_id", string="Therapeutic class")
    categ_id = fields.Many2one(related="product_tmpl_id.categ_id", string="Product category")
    uom_id = fields.Many2one(related="product_tmpl_id.uom_id", string="Unit")
    currency_id = fields.Many2one(related="product_tmpl_id.currency_id")
    state = fields.Selection([("proposee", "To validate"), ("appliquee", "Applied"), ("refusee", "Refused")],
                             string="Status", default="proposee", required=True, readonly=True, index=True)
    state_ordre = fields.Integer(string="Status order", compute="_compute_state_ordre", store=True)
    origine = fields.Selection(ORIGINES[:2], string="Origin", default="calcul", required=True, readonly=True)
    # Coût, coefficient et marge : achats de toutes les pharmacies (R6, audit du lot 31), pour les managers seulement.
    purchase_order_id = fields.Many2one("purchase.order", string="Purchase order", readonly=True,
                                        ondelete="set null", groups="chantrea_pharmacie.groupe_manager")
    cout_reference = fields.Float(string="Reference cost", digits="Product Price", readonly=True,
                                  groups="chantrea_pharmacie.groupe_manager",
                                  help="Price per unit of the last confirmed purchase (all pharmacies), else the "
                                       "highest cost of the pharmacies.")
    coefficient = fields.Float(string="Coefficient", digits=(6, 3), readonly=True,
                               groups="chantrea_pharmacie.groupe_manager")
    arrondi = fields.Float(string="Rounding", digits="Product Price", readonly=True)
    ancien_prix = fields.Monetary(string="Current price", readonly=True)
    prix_calcule = fields.Monetary(string="Computed price", readonly=True, groups="chantrea_pharmacie.groupe_manager",
                                   help="Reference cost × coefficient, rounded up.")
    nouveau_prix = fields.Monetary(string="New price", required=True,
                                   help="Price applied on validation: the computed price, or the one the manager "
                                        "sets.")
    ecart = fields.Float(string="Change (%)", digits=(16, 1), compute="_compute_ecart", store=True)
    ecart_absolu = fields.Float("Absolute change (%)", compute="_compute_ecart", store=True)
    marge = fields.Float(string="Margin (%)", digits=(16, 1), compute="_compute_ecart", store=True,
                         groups="chantrea_pharmacie.groupe_manager",
                         help="Margin of the new price (excluding taxes) on the reference cost.")
    decide_par_id = fields.Many2one("res.users", string="Decided by", readonly=True)
    decide_le = fields.Datetime(string="Decided on", readonly=True)
    motif_refus = fields.Char(string="Reason for refusal")
    peut_decider = fields.Boolean(string="Can decide", compute="_compute_peut_decider")

    _CHAMPS_SERVEUR = ("product_tmpl_id", "state", "origine", "purchase_order_id", "cout_reference", "coefficient",
                       "arrondi", "ancien_prix", "prix_calcule", "decide_par_id", "decide_le")

    _une_ouverte_par_produit = models.UniqueIndex("(product_tmpl_id) WHERE state = 'proposee'")
    _check_nouveau_prix = models.Constraint("CHECK(nouveau_prix > 0)", "The new price must be greater than zero.")

    @api.depends("state")
    def _compute_state_ordre(self):
        ordre = {"proposee": 0, "appliquee": 1, "refusee": 2}
        for changement in self:
            changement.state_ordre = ordre.get(changement.state, 9)

    @api.depends("nouveau_prix", "ancien_prix", "cout_reference")
    def _compute_ecart(self):
        racine = self.env.company.sudo().root_id
        for changement in self:
            ecart = ((changement.nouveau_prix - changement.ancien_prix) / changement.ancien_prix * 100.0
                     if changement.ancien_prix else 100.0)
            changement.ecart = ecart
            changement.ecart_absolu = abs(ecart)
            produit = changement.product_tmpl_id.sudo().product_variant_id
            ht = produit._chantrea_hors_taxes(changement.nouveau_prix, racine) if produit else changement.nouveau_prix
            changement.marge = (ht - changement.cout_reference) / ht * 100.0 if ht else 0.0

    @api.depends_context("uid")
    def _compute_peut_decider(self):
        manager = self.env.user.has_group(MANAGERS)
        for changement in self:
            changement.peut_decider = manager

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("Price changes are proposed by the application."))
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
        if not self.env.su and set(vals) & {"nouveau_prix", "motif_refus"}:
            self._chantrea_verifier_manager()
            if any(c.state != "proposee" for c in self):
                raise UserError(self.env._("A price change already decided cannot be modified."))
        return super().write(vals)

    def _chantrea_verifier_manager(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager validates or refuses a price change."))

    def action_appliquer(self):
        """Nouveaux prix publics appliqués en lot ; chaque changement est gardé dans l'historique (D130)."""
        self._chantrea_verifier_manager()
        a_appliquer = self.filtered(lambda c: c.state == "proposee")
        if not a_appliquer:
            raise UserError(self.env._("Select price changes to validate."))
        maintenant = fields.Datetime.now()
        for changement in a_appliquer:
            jeton = ORIGINE_PRIX.set(("proposition", changement.id))
            try:
                changement.product_tmpl_id.sudo().write({"list_price": changement.nouveau_prix})
            finally:
                ORIGINE_PRIX.reset(jeton)
        a_appliquer.sudo().write({"state": "appliquee", "decide_par_id": self.env.uid, "decide_le": maintenant})
        return True

    def action_refuser(self):
        self._chantrea_verifier_manager()
        a_refuser = self.filtered(lambda c: c.state == "proposee")
        if not a_refuser:
            raise UserError(self.env._("Select price changes to refuse."))
        a_refuser.sudo().write({"state": "refusee", "decide_par_id": self.env.uid,
                                "decide_le": fields.Datetime.now()})
        return True

    @api.model
    def action_recalculer(self):
        self._chantrea_verifier_manager()
        self.env["product.template"]._cron_prix()
        return {"type": "ir.actions.client", "tag": "soft_reload"}

    def action_imprimer_etiquettes(self):
        modeles = self.filtered(lambda c: c.state == "appliquee").product_tmpl_id or self.product_tmpl_id
        return modeles.action_chantrea_imprimer_etiquettes()


class ChantreaPrixHistorique(models.Model):
    _name = "chantrea.prix.historique"
    _description = "Sale price history"
    _order = "create_date desc, id desc"
    _rec_name = "product_tmpl_id"

    product_tmpl_id = fields.Many2one("product.template", string="Product", required=True, readonly=True,
                                      ondelete="cascade", index=True)
    currency_id = fields.Many2one(related="product_tmpl_id.currency_id")
    create_date = fields.Datetime(string="Date", readonly=True)
    ancien_prix = fields.Monetary(string="Old price", readonly=True)
    nouveau_prix = fields.Monetary(string="New price", readonly=True)
    ecart = fields.Float(string="Change (%)", digits=(16, 1), compute="_compute_ecart", store=True)
    origine = fields.Selection(ORIGINES[2:], string="Origin", required=True, readonly=True)
    changement_id = fields.Many2one("chantrea.prix.changement", string="Price change", readonly=True,
                                    ondelete="set null")
    user_id = fields.Many2one("res.users", string="Changed by", readonly=True)

    @api.depends("ancien_prix", "nouveau_prix")
    def _compute_ecart(self):
        for ligne in self:
            ligne.ecart = ((ligne.nouveau_prix - ligne.ancien_prix) / ligne.ancien_prix * 100.0
                           if ligne.ancien_prix else 0.0)

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("The price history is written by the application."))
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su:
            raise AccessError(self.env._("The price history is written by the application."))
        return super().write(vals)
