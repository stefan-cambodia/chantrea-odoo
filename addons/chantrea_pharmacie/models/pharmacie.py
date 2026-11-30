import logging
from datetime import datetime, time

import pytz
from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError

from .licence import ETATS_LICENCE
from .outils import nommer_dans_les_langues

_logger = logging.getLogger(__name__)

# Champs d'adresse de la fiche pharmacie, lus et écrits sur sa branche (aucune donnée en double).
CHAMPS_ADRESSE = ("street", "street2", "zip", "city", "state_id", "country_id", "phone", "email", "vat")


class ChantreaPharmacie(models.Model):
    """Une pharmacie = une branche (res.company enfant) = un entrepôt (docs/pharmacy/PLAN.md)."""
    _name = "chantrea.pharmacie"
    _description = "Pharmacy"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"
    _check_company_auto = True

    name = fields.Char(string="Name", required=True, tracking=True,
                       help="Name of the pharmacy in English, as on the licence.")
    nom_km = fields.Char(string="Name in Khmer", tracking=True,
                         help="Printed on receipts and documents, above the English name.")
    code = fields.Char(string="Code", required=True, size=5, tracking=True,
                       help="Short code (5 characters at most): code of the warehouse and prefix of its tills.")
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company", string="Branch", required=True, readonly=True, index=True, ondelete="restrict",
        help="Branch of the company that runs this pharmacy. Created with the pharmacy.")
    warehouse_id = fields.Many2one(
        "stock.warehouse", string="Warehouse", required=True, readonly=True, check_company=True,
        ondelete="restrict")
    quarantaine_location_id = fields.Many2one(
        "stock.location", string="Quarantine location", readonly=True, check_company=True,
        help="Expired or recalled lots. Outside the stock of the tills: they never sell from it.")

    street = fields.Char(related="company_id.street", readonly=False)
    street2 = fields.Char(related="company_id.street2", readonly=False)
    zip = fields.Char(related="company_id.zip", readonly=False)
    city = fields.Char(related="company_id.city", readonly=False)
    state_id = fields.Many2one(related="company_id.state_id", string="Province", readonly=False)
    country_id = fields.Many2one(related="company_id.country_id", readonly=False)
    phone = fields.Char(related="company_id.phone", readonly=False)
    email = fields.Char(related="company_id.email", readonly=False)
    vat = fields.Char(related="company_id.vat", string="VAT number (VATTIN)", readonly=False,
                      help="Only if this pharmacy is registered for VAT. Printed on receipts and invoices.")

    horaires_id = fields.Many2one(
        "resource.calendar", string="Opening hours", check_company=True,
        domain="[('company_id', 'in', [company_id, False])]")
    pharmacien_responsable_id = fields.Many2one(
        "hr.employee", string="Responsible pharmacist", tracking=True, check_company=True,
        domain="[('company_id', '=', company_id), ('chantrea_pharmacien', '=', True)]",
        help="Receives the licence and expiry reminders.")
    employee_ids = fields.One2many("hr.employee", compute="_compute_employee_ids", string="Staff")
    nb_employes = fields.Integer(compute="_compute_employee_ids", string="Staff count")
    pricelist_id = fields.Many2one(
        "product.pricelist", string="Pricelist", check_company=True,
        help="Default pricelist of the tills of this pharmacy.")

    licence_ids = fields.One2many("chantrea.pharmacie.licence", "pharmacie_id", string="Licences")
    licence_id = fields.Many2one("chantrea.pharmacie.licence", string="Licence in force",
                                 compute="_compute_licence")
    licence_expiration = fields.Date(string="Licence expires on", compute="_compute_licence")
    etat_licence = fields.Selection(ETATS_LICENCE, string="Licence status", compute="_compute_licence")
    nb_licences = fields.Integer(compute="_compute_licence", string="Licence count")

    config_ids = fields.One2many("pos.config", "chantrea_pharmacie_id", string="Tills")
    nb_caisses = fields.Integer(compute="_compute_ventes", string="Till count")
    nb_sessions_ouvertes = fields.Integer(compute="_compute_ventes", string="Open sessions")
    ventes_du_jour = fields.Monetary(compute="_compute_ventes", string="Sales today",
                                     currency_field="currency_id")
    currency_id = fields.Many2one(related="company_id.currency_id")
    mise_en_service = fields.Html(string="To do before opening", compute="_compute_mise_en_service",
                                  sanitize=False)
    nb_points_mise_en_service = fields.Integer(compute="_compute_mise_en_service", string="Setup points")

    _code_unique = models.Constraint("unique(code)", "Another pharmacy already uses this code.")
    _company_unique = models.Constraint("unique(company_id)", "This branch already has a pharmacy.")

    @api.depends("company_id")
    def _compute_employee_ids(self):
        for pharmacie in self:
            employes = self.env["hr.employee"].search([("company_id", "=", pharmacie.company_id.id)])
            pharmacie.employee_ids = employes
            pharmacie.nb_employes = len(employes)

    def _debut_du_jour(self):
        """Minuit aujourd'hui, heure locale (Phnom Penh par défaut), exprimé en UTC sans fuseau."""
        fuseau = pytz.timezone(self.env.context.get("tz") or self.env.user.tz or "Asia/Phnom_Penh")
        minuit = fuseau.localize(datetime.combine(fields.Date.context_today(self), time.min))
        return minuit.astimezone(pytz.utc).replace(tzinfo=None)

    def _domaine_ventes_du_jour(self):
        return [("config_id", "in", self.config_ids.ids), ("date_order", ">=", self._debut_du_jour()),
                ("state", "in", ("paid", "done"))]

    @api.depends("config_ids")
    def _compute_ventes(self):
        """Chiffres de la pharmacie, que sa branche soit cochée ou non dans le sélecteur de
        sociétés : quiconque voit la pharmacie y est affecté (règle d'accès, D24)."""
        for pharmacie in self:
            caisses = pharmacie.sudo().config_ids
            pharmacie.nb_caisses = len(caisses)
            pharmacie.nb_sessions_ouvertes = self.env["pos.session"].sudo().search_count(
                [("config_id", "in", caisses.ids), ("state", "!=", "closed")])
            commandes = self.env["pos.order"].sudo().search(pharmacie.sudo()._domaine_ventes_du_jour())
            pharmacie.ventes_du_jour = sum(commandes.mapped("amount_total"))

    def _points_mise_en_service(self):
        """Ce qui manque pour ouvrir la pharmacie, en phrases (complété par chantrea_pharmacie_pos)."""
        self.ensure_one()
        pharmacie = self.sudo()
        points = []
        if not pharmacie.pharmacien_responsable_id:
            points.append(self.env._("Choose the responsible pharmacist (Staff tab)."))
        if pharmacie.etat_licence in ("absente", "expiree"):
            points.append(self.env._("Record the Ministry of Health licence in force (Licences)."))
        if not pharmacie.employee_ids.filtered("chantrea_pharmacien"):
            points.append(self.env._("Tick « Pharmacist » on the employee form of each pharmacist."))
        if not pharmacie.config_ids:
            points.append(self.env._("Create a till (New till)."))
        if pharmacie.warehouse_id and not self.env["stock.quant"].sudo().search_count([
                ("location_id", "child_of", pharmacie.warehouse_id.view_location_id.id),
                ("location_id.usage", "=", "internal"), ("quantity", ">", 0)], limit=1):
            points.append(self.env._("Import the opening stock (Import opening stock)."))
        return points

    @api.depends("pharmacien_responsable_id", "licence_ids.date_expiration", "config_ids")
    @api.depends_context("uid")
    def _compute_mise_en_service(self):
        for pharmacie in self:
            points = pharmacie._points_mise_en_service() if pharmacie.id else []
            pharmacie.nb_points_mise_en_service = len(points)
            pharmacie.mise_en_service = Markup("<ul class=\"mb-0\">%s</ul>") % Markup("").join(
                Markup("<li>%s</li>") % point for point in points) if points else False

    @api.depends("licence_ids.date_expiration", "licence_ids.date_emission")
    def _compute_licence(self):
        for pharmacie in self:
            pharmacie.licence_id = pharmacie._licence_en_vigueur()
            pharmacie.licence_expiration = pharmacie.licence_id.date_expiration
            pharmacie.etat_licence = pharmacie.licence_id.etat or "absente"
            pharmacie.nb_licences = len(pharmacie.licence_ids)

    def _licence_en_vigueur(self, type_licence=None):
        """Licence déjà délivrée qui expire le plus tard (d'un type donné, ou de tous types)."""
        self.ensure_one()
        aujourd_hui = fields.Date.context_today(self)
        licences = self.licence_ids.filtered(
            lambda licence: (not type_licence or licence.type_id == type_licence)
            and (not licence.date_emission or licence.date_emission <= aujourd_hui))
        return licences.sorted(lambda licence: (licence.date_expiration, licence.id))[-1:]

    def _destinataire_des_rappels(self):
        """Pharmacien responsable ; à défaut, un manager des pharmacies affecté à la pharmacie ;
        à défaut, l'administrateur."""
        self.ensure_one()
        if self.pharmacien_responsable_id.user_id:
            return self.pharmacien_responsable_id.user_id
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").all_user_ids.filtered(
            lambda u: self.company_id in u.company_ids and not u.share)
        return managers.sorted("id")[:1] or self.env.ref("base.user_admin")

    @api.constrains("warehouse_id", "company_id")
    def _check_entrepot(self):
        for pharmacie in self:
            if pharmacie.warehouse_id.company_id != pharmacie.company_id:
                raise ValidationError(self.env._(
                    "The warehouse of %(pharmacy)s must belong to its branch.", pharmacy=pharmacie.name))

    @api.constrains("pharmacien_responsable_id")
    def _check_pharmacien_responsable(self):
        for pharmacie in self.filtered("pharmacien_responsable_id"):
            if not pharmacie.pharmacien_responsable_id.chantrea_pharmacien:
                raise ValidationError(self.env._(
                    "%(employee)s is not marked as a pharmacist.",
                    employee=pharmacie.pharmacien_responsable_id.name))

    # ------------------------------------------------------------------
    # Création : branche, entrepôt, FEFO, quarantaine
    # ------------------------------------------------------------------
    @api.model_create_multi
    def create(self, vals_list):
        nouvelles_branches = self.env["res.company"]
        for vals in vals_list:
            if vals.get("code"):
                vals["code"] = vals["code"].strip().upper()
            adresse = {champ: vals.pop(champ) for champ in CHAMPS_ADRESSE if champ in vals}
            if not vals.get("company_id"):
                branche = self._creer_branche(vals.get("name"), adresse)
                nouvelles_branches |= branche
                vals["company_id"] = branche.id
            elif adresse:
                self.env["res.company"].browse(vals["company_id"]).write(adresse)
            if not vals.get("warehouse_id"):
                branche = self.env["res.company"].browse(vals["company_id"])
                vals["warehouse_id"] = self._entrepot_de_la_branche(
                    branche, vals, nouvelle=branche in nouvelles_branches).id
        pharmacies = super().create(vals_list)
        pharmacies._configurer_stock()
        # Caisses déjà créées dans une branche existante : elles rejoignent leur pharmacie.
        caisses = self.env["pos.config"].sudo().with_context(active_test=False).search(
            [("company_id", "in", pharmacies.company_id.ids)])
        if caisses:
            self.env.add_to_compute(caisses._fields["chantrea_pharmacie_id"], caisses)
        return pharmacies

    def _creer_branche(self, nom, adresse):
        """Branche de la société mère, ouverte aux managers des pharmacies (D2)."""
        if not (self.env.is_superuser() or self.env.user._is_superuser()
                or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can create a pharmacy."))
        mere = self.env.company.root_id
        branche = self.env["res.company"].sudo().create({
            "name": nom,
            "parent_id": mere.id,
            "country_id": mere.country_id.id,
            **adresse,
        })
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").sudo().all_user_ids.filtered(
            lambda u: mere in u.company_ids)
        (managers | self.env.user).sudo().write({"company_ids": [(4, branche.id)]})
        _logger.info("Pharmacie « %s » : branche %s créée sous %s.", nom, branche.id, mere.name)
        return branche

    @api.model
    def _entrepot_de_la_branche(self, branche, vals, nouvelle=False):
        """Entrepôt de la branche, créé au besoin (Odoo n'en crée pas pour une nouvelle société).
        Sur une branche toute neuve, il prend le nom et le code de la pharmacie."""
        Entrepot = self.env["stock.warehouse"].sudo().with_company(branche)
        valeurs = {"name": vals.get("name") or branche.name, "code": vals.get("code") or branche.name[:5]}
        entrepot = Entrepot.search([("company_id", "=", branche.id)], limit=1)
        if not entrepot:
            entrepot = Entrepot.create({**valeurs, "company_id": branche.id, "partner_id": branche.partner_id.id})
        elif nouvelle:
            entrepot.write(valeurs)
        return entrepot

    def _configurer_stock(self):
        """FEFO sur le stock de la pharmacie, emplacement de quarantaine hors du stock des
        caisses, stock mis à jour à chaque vente (D9)."""
        fefo = self.env.ref("product_expiry.removal_fefo")
        for pharmacie in self:
            entrepot = pharmacie.warehouse_id.sudo()
            entrepot.lot_stock_id.removal_strategy_id = fefo
            if not pharmacie.quarantaine_location_id:
                pharmacie.quarantaine_location_id = self.env["stock.location"].sudo().create({
                    "name": self.env._("Quarantine"),
                    "usage": "internal",
                    "location_id": entrepot.view_location_id.id,
                    "company_id": pharmacie.company_id.id,
                })
            pharmacie.company_id.sudo().point_of_sale_update_stock_quantities = "real"

    # ------------------------------------------------------------------
    # Boutons de la fiche
    # ------------------------------------------------------------------
    def action_voir_stock(self):
        self.ensure_one()
        action = self.env["stock.quant"].with_context(
            allowed_company_ids=self.company_id.ids)._get_quants_action()
        action["domain"] = [("location_id", "child_of", self.warehouse_id.view_location_id.id),
                            ("location_id.usage", "=", "internal")]
        action["name"] = self.env._("Stock of %s", self.name)
        return action

    def action_stock_ouverture(self):
        """Stock d'ouverture importé d'un fichier, par inventaire (D42)."""
        self.ensure_one()
        assistant = self.env["chantrea.stock.ouverture"].create({"pharmacie_id": self.id})
        return assistant._rouvrir()

    def action_nouvelle_caisse(self):
        """Caisse créée dans la branche (journaux et moyens de paiement de la branche), vendant
        depuis l'entrepôt de la pharmacie, avec sa liste de prix."""
        self.ensure_one()
        Caisse = self.env["pos.config"].with_company(self.company_id).with_context(
            allowed_company_ids=(self.company_id | self.env.companies).ids)
        valeurs = {
            "name": f"{self.code} – {self.env._('Till %s', self.nb_caisses + 1)}",
            "company_id": self.company_id.id,
            "picking_type_id": self.warehouse_id.pos_type_id.id,
        }
        if self.pricelist_id:
            valeurs.update(use_pricelist=True, pricelist_id=self.pricelist_id.id,
                           available_pricelist_ids=[(6, 0, self.pricelist_id.ids)])
        avant = self.env["pos.payment.method"].sudo().search([("company_id", "=", self.company_id.id)])
        caisse = Caisse.create(valeurs)
        # Moyens créés par Odoo avec la première caisse de la branche : nommés dans chaque langue.
        nouveaux = caisse.sudo().payment_method_ids - avant
        nommer_dans_les_langues(nouveaux.filtered("is_cash_count"), "name", lambda env: env._("Cash"))
        nommer_dans_les_langues(nouveaux.filtered(lambda m: m.type == "pay_later"), "name",
                                lambda env: env._("Customer Account"))
        nommer_dans_les_langues(nouveaux.filtered(lambda m: m.type == "bank" and m.payment_method_type == "none"),
                                "name", lambda env: env._("Card"))
        caisse._chantrea_assurer_especes()
        return {
            "type": "ir.actions.act_window",
            "res_model": "pos.config",
            "res_id": caisse.id,
            "view_mode": "form",
            "context": {"allowed_company_ids": Caisse.env.context["allowed_company_ids"]},
        }

    def action_voir_caisses(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Tills of %s", self.name),
            "res_model": "pos.config",
            "view_mode": "kanban,list,form",
            "domain": [("chantrea_pharmacie_id", "=", self.id)],
        }

    def action_voir_sessions(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Sessions of %s", self.name),
            "res_model": "pos.session",
            "view_mode": "list,form",
            "domain": [("config_id", "in", self.config_ids.ids)],
            "context": {"search_default_open_sessions": 1},
        }

    def action_voir_ventes_du_jour(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Sales of %s", self.name),
            "res_model": "pos.order",
            "view_mode": "list,form",
            "domain": self._domaine_ventes_du_jour(),
        }

    def action_voir_licences(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Licences of %s", self.name),
            "res_model": "chantrea.pharmacie.licence",
            "view_mode": "list,form",
            "domain": [("pharmacie_id", "=", self.id)],
            "context": {"default_pharmacie_id": self.id},
        }

    def action_voir_employes(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Staff of %s", self.name),
            "res_model": "hr.employee",
            "view_mode": "kanban,list,form",
            "domain": [("company_id", "=", self.company_id.id)],
            "context": {"default_company_id": self.company_id.id},
        }
