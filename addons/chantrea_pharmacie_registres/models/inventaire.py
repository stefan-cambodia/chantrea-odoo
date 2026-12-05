"""Feuille de comptage du stock d'une pharmacie (lot 9, D50 et D51).

Un pharmacien ouvre la feuille (périmètre, compteur) ; le compteur, qui peut être un assistant, saisit
les quantités par lot et par emplacement sans voir le stock théorique. Celui-ci n'est calculé qu'à la
fin du comptage, à l'instant où chaque ligne a été comptée (quantité actuelle moins les mouvements
faits depuis) : la pharmacie reste ouverte, une vente faite après le comptage ne crée pas d'écart.

Un pharmacien valide ensuite la feuille : chaque écart est appliqué au stock comme une différence, par un
ajustement d'inventaire natif qui porte le numéro de la feuille. Au-dessus d'un seuil de valeur, ou pour
un stupéfiant, un manager des pharmacies approuve d'abord.
"""
import logging
from collections import defaultdict
from datetime import datetime, time

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur, verifier_pharmacie_accessible

_logger = logging.getLogger(__name__)

PERIMETRES = [("all", "All stock"), ("narcotics", "Narcotics and psychotropics"),
              ("location", "One location"), ("products", "Chosen products"), ("due", "Products due for counting")]
CLASSES_ABC = [("a", "A"), ("b", "B"), ("c", "C")]
JAMAIS_COMPTE = 10 ** 6  # retard, en jours, d'un produit qui n'a jamais été compté
ETATS = [("draft", "Draft"), ("counting", "Counting"), ("review", "To validate"), ("approval", "To approve"),
         ("done", "Done"), ("cancel", "Cancelled")]
ETATS_ECARTS = ("review", "approval", "done")  # le stock théorique est calculé
MOTIFS = [("dispensing", "Dispensing error"), ("reception", "Reception error"), ("breakage", "Breakage"),
          ("theft", "Theft or loss"), ("expired", "Expired, not recorded"), ("count", "Earlier counting error"),
          ("other", "Other")]
ACTIVITE_APPROBATION = "chantrea_pharmacie_registres.activite_approbation_inventaire"
ACTIVITE_RAPPEL = "mail.mail_activity_data_todo"  # rappel du comptage mensuel des stupéfiants (D52)
# Ce qu'un compteur qui n'est pas pharmacien peut écrire sur une ligne, et à la création d'une ligne.
CHAMPS_COMPTEUR = {"quantite_comptee", "comptee", "lot_nom", "peremption"}
CHAMPS_COMPTEUR_CREATION = CHAMPS_COMPTEUR | {"inventaire_id", "product_id", "lot_id", "location_id"}
CHAMPS_LIGNE_PREVUE = {"product_id", "lot_id", "location_id", "inventaire_id"}
# Feuille : ce qu'un compteur peut écrire, ce que seuls les boutons écrivent, ce qui est figé à l'ouverture.
# L'heure d'un comptage sur papier change le stock théorique : fixée par un pharmacien (audit du lot 16).
CHAMPS_FEUILLE_COMPTEUR = {"ligne_ids", "note"}
CHAMPS_FEUILLE_ACTIONS = {"state", "name", "valide_par_id", "date_validation", "approuve_par_id"}
# Ligne : écrits seulement par les actions (stock théorique, écarts, coût, ouverture de la feuille).
CHAMPS_LIGNE_SERVEUR = ("stupefiant", "ecart", "valeur_ecart", "cout_unitaire", "quantite_theorique", "ecart_applique",
                        "date_comptage", "compte_par_id", "ajoutee", "classe_abc", "dernier_comptage")
CHAMPS_FEUILLE_BROUILLON = {"pharmacie_id", "perimetre", "location_id", "product_ids", "date"}
CHAMPS_FEUILLE_COMPTAGE = {"compteur_id", "date_reference"}
ETATS_OUVERTS = ("draft", "counting", "review")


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
    approbation_requise = fields.Boolean(
        string="Approval needed", compute="_compute_totaux", compute_sudo=True,
        groups="chantrea_pharmacie.groupe_pharmacien",
        help="A narcotic has a variance, or the variances (shortages and surpluses added up) are worth more "
             "than the threshold of the settings: a pharmacies manager approves the count.")
    valide_par_id = fields.Many2one("res.users", string="Validated by", readonly=True, copy=False, tracking=True)
    date_validation = fields.Datetime(string="Validated on", readonly=True, copy=False)
    approuve_par_id = fields.Many2one("res.users", string="Approved by", readonly=True, copy=False, tracking=True)

    @api.depends("ligne_ids.comptee", "ligne_ids.ecart", "ligne_ids.valeur_ecart", "ligne_ids.lot_nom",
                 "ligne_ids.stupefiant", "company_id")
    def _compute_totaux(self):
        for inventaire in self:
            lignes = inventaire.ligne_ids
            inventaire.nb_lignes = len(lignes)
            inventaire.nb_a_compter = len(lignes.filtered(lambda l: not l.comptee))
            inventaire.a_des_lots_trouves = bool(lignes.filtered("lot_nom"))
            ecarts = lignes.filtered(lambda l: l._a_un_ecart())
            inventaire.nb_ecarts = len(ecarts)
            inventaire.valeur_ecarts = sum(ecarts.mapped("valeur_ecart"))
            seuil = inventaire.company_id.chantrea_inventaire_seuil
            inventaire.approbation_requise = bool(ecarts.filtered("stupefiant")) or bool(
                seuil and sum(abs(ligne.valeur_ecart) for ligne in ecarts) > seuil)

    def _est_pharmacien(self):
        return self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")

    def _est_manager(self):
        return self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")

    def _verifier_pharmacien(self):
        if not self._est_pharmacien():
            raise AccessError(self.env._("Only a pharmacist can open, review or cancel a stock count."))

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            vals_list = [{champ: valeur for champ, valeur in vals.items() if champ not in CHAMPS_FEUILLE_ACTIONS}
                         for vals in vals_list]
            for vals in vals_list:
                verifier_pharmacie_accessible(self, vals)
        return super().create(vals_list)

    def write(self, vals):
        """Le numéro et l'état ne changent que par les boutons, le périmètre qu'en brouillon ; un compteur
        qui n'est pas pharmacien n'écrit que ses lignes, pendant le comptage (la fiche les enregistre
        par la feuille)."""
        if not self.env.su:
            champs = set(vals)
            verifier_pharmacie_accessible(self, vals)
            if champs & CHAMPS_FEUILLE_ACTIONS:
                raise AccessError(self.env._("The status of a stock count is changed with its buttons."))
            if champs & CHAMPS_FEUILLE_BROUILLON and self.filtered(lambda i: i.state != "draft"):
                raise UserError(self.env._("The scope of a count that has been started cannot be changed."))
            if champs & CHAMPS_FEUILLE_COMPTAGE and self.filtered(lambda i: i.state not in ETATS_OUVERTS):
                raise UserError(self.env._("This count can no longer be changed."))
            if not self._est_pharmacien():
                if champs - CHAMPS_FEUILLE_COMPTEUR:
                    raise AccessError(self.env._("Only a pharmacist can change a stock count."))
                if self.filtered(lambda i: i.state != "counting" or i.compteur_id != self.env.user):
                    raise AccessError(self.env._(
                        "You can only enter quantities on a count in progress that is assigned to you."))
        resultat = super().write(vals)
        if "date_reference" in vals:
            # Heure d'un comptage sur papier saisie pendant la revue : écarts recalculés à cette heure.
            self.filtered(lambda i: i.state == "review").ligne_ids._calculer_theorique()
        return resultat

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
        elif self.perimetre == "due":
            produits = self._produits_a_compter()
            if not produits:
                raise UserError(self.env._("No product is due for counting."))
            domaine.append(("product_id", "in", produits))
        return domaine

    # ------------------------------------------------------------------
    # Comptage tournant (D53)
    # ------------------------------------------------------------------
    def _classes_abc(self):
        """Classe de chaque produit vendu par la pharmacie, d'après la valeur vendue au coût en 90 jours :
        A = les produits qui font 80 % de cette valeur, B = les 15 % suivants, C = le reste. Un produit
        sans vente n'est pas dans le résultat : il est en classe C."""
        self.ensure_one()
        societe = self.company_id
        self.env["stock.move"].flush_model()  # la couverture est une vue SQL des mouvements de stock
        valeurs = {
            ligne.product_id.id: ligne.vendu_90 * ligne.product_id.with_company(societe).standard_price
            for ligne in self.env["chantrea.couverture.stock"].sudo().search(
                [("pharmacie_id", "=", self.pharmacie_id.id), ("vendu_90", ">", 0)])}
        total = sum(valeurs.values())
        classes, cumul = {}, 0.0
        for produit, valeur in sorted(valeurs.items(), key=lambda paire: (-paire[1], paire[0])):
            classes[produit] = "a" if cumul < 0.8 * total else "b" if cumul < 0.95 * total else "c"
            cumul += valeur
        return classes

    def _derniers_comptages(self, produits):
        """Date du dernier comptage validé de chaque produit dans la pharmacie."""
        self.ensure_one()
        return {produit.id: date for produit, date in self.env["chantrea.inventaire.ligne"].sudo()._read_group(
            [("pharmacie_id", "=", self.pharmacie_id.id), ("state", "=", "done"), ("comptee", "=", True),
             ("product_id", "in", produits)], ["product_id"], ["date:max"])}

    def _produits_a_compter(self):
        """Produits en stock dont le comptage est dû (classe A tous les 30 jours, B 90, C 180 : réglages),
        les plus en retard d'abord, dans la limite du nombre de produits par feuille. Les stupéfiants n'y
        sont jamais : ils ont leur comptage mensuel (D52), qu'une feuille tournante ouverte bloquerait."""
        self.ensure_one()
        societe = self.company_id
        frequences = {"a": societe.chantrea_inventaire_frequence_a, "b": societe.chantrea_inventaire_frequence_b,
                      "c": societe.chantrea_inventaire_frequence_c}
        produits = self.env["stock.quant"].sudo().search([
            ("chantrea_pharmacie_id", "=", self.pharmacie_id.id), ("location_id.usage", "=", "internal"),
            ("quantity", "!=", 0), ("product_id.product_tmpl_id.chantrea_delivrance", "!=", "stupefiant")]).product_id
        # Un produit déjà sur une feuille ouverte attend qu'elle soit validée.
        produits -= self.env["chantrea.inventaire.ligne"].sudo().search([
            ("pharmacie_id", "=", self.pharmacie_id.id), ("inventaire_id", "!=", self.id),
            ("state", "in", ("counting", "review", "approval"))]).product_id
        classes, derniers = self._classes_abc(), self._derniers_comptages(produits.ids)
        dus = []
        for produit in produits:
            classe = classes.get(produit.id, "c")
            if not frequences[classe]:
                continue  # 0 : cette classe n'est pas comptée d'office
            dernier = derniers.get(produit.id)
            retard = (self.date - dernier).days - frequences[classe] if dernier else JAMAIS_COMPTE
            if retard >= 0:
                dus.append((-retard, classe, produit.display_name, produit.id))
        limite = societe.chantrea_inventaire_produits_par_feuille or len(dus)
        return [produit for _retard, _classe, _nom, produit in sorted(dus)[:limite]]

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
            self.env["chantrea.inventaire.ligne"]._verifier_cles_libres(cles, inventaire)
            numero = self.env["ir.sequence"].sudo().next_by_code("chantrea.inventaire") or "0"
            classes = inventaire._classes_abc()
            derniers = inventaire._derniers_comptages(list({cle[0] for cle in cles}))
            inventaire.sudo().write({
                "name": f"INV/{pharmacie.code}/{inventaire.date.year}/{numero}", "state": "counting",
                "ligne_ids": [(0, 0, {"product_id": produit, "lot_id": lot, "location_id": emplacement,
                                      "ajoutee": False, "classe_abc": classes.get(produit, "c"),
                                      "dernier_comptage": derniers.get(produit)})
                              for produit, lot, emplacement in cles]})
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
                                 "date_comptage": False, "compte_par_id": False, "motif": False,
                                 "commentaire": False})
            inventaire.sudo().state = "counting"
        return True

    def action_annuler(self):
        self._verifier_pharmacien()
        if self.filtered(lambda i: i.state == "done"):
            raise UserError(self.env._("A validated count cannot be cancelled: the stock has been adjusted."))
        self.check_access("write")
        self.sudo().state = "cancel"
        self.sudo().activity_unlink([ACTIVITE_APPROBATION, ACTIVITE_RAPPEL])
        return True

    # ------------------------------------------------------------------
    # Validation des écarts (D51)
    # ------------------------------------------------------------------
    def action_valider(self):
        """Validation par un pharmacien : les écarts sont appliqués au stock, ou la feuille attend
        l'approbation d'un manager (stupéfiant en écart, valeur au-dessus du seuil)."""
        self._verifier_pharmacien()
        manager = self._est_manager()
        for inventaire in self:
            if inventaire.state != "review":
                raise UserError(self.env._("Only a count waiting for validation can be validated."))
            inventaire.check_access("write")
            feuille = inventaire.sudo()
            sans_motif = feuille.ligne_ids.filtered(lambda l: l._a_un_ecart() and l.stupefiant and not l.motif)
            if sans_motif:
                raise UserError(self.env._("Give the reason for the variance of each narcotic: %s.",
                                           ", ".join(ligne._nom() for ligne in sans_motif)))
            feuille.write({"valide_par_id": self.env.uid, "date_validation": fields.Datetime.now()})
            if feuille.approbation_requise and not manager:
                feuille.state = "approval"
                feuille._demander_approbation()
            else:
                if feuille.approbation_requise:
                    feuille.approuve_par_id = self.env.uid
                feuille._appliquer_ecarts()
        return True

    def action_approuver(self):
        if not self._est_manager():
            raise AccessError(self.env._("Only a pharmacies manager can approve a stock count."))
        for inventaire in self:
            if inventaire.state != "approval":
                raise UserError(self.env._("This count is not waiting for approval."))
            inventaire.check_access("write")
            feuille = inventaire.sudo()
            feuille.approuve_par_id = self.env.uid
            feuille._appliquer_ecarts()
        return True

    def action_renvoyer(self):
        """Le manager n'approuve pas : la feuille revient au pharmacien (second comptage, motifs)."""
        if not self._est_manager():
            raise AccessError(self.env._("Only a pharmacies manager can send a stock count back."))
        for inventaire in self:
            if inventaire.state != "approval":
                raise UserError(self.env._("This count is not waiting for approval."))
            inventaire.check_access("write")
            feuille = inventaire.sudo()
            feuille.write({"state": "review", "valide_par_id": False, "date_validation": False})
            feuille.activity_unlink([ACTIVITE_APPROBATION])
            feuille.message_post(body=self.env._("Sent back by %s: to recount or explain before validating again.",
                                                 self.env.user.name))
        return True

    def _demander_approbation(self):
        """Activité pour chaque manager des pharmacies qui a accès à la branche."""
        self.ensure_one()
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").sudo().all_user_ids.filtered(
            lambda u: u.active and not u.share and self.company_id in u.company_ids)
        for manager in managers:
            langue = self.with_context(lang=manager.lang or self.env.lang)
            langue.activity_schedule(
                ACTIVITE_APPROBATION, user_id=manager.id, summary=langue.env._("Stock count to approve"),
                note=langue.env._(
                    "%(count)s of %(pharmacy)s: %(nb)s variance(s), value %(value).2f. Validated by %(user)s.",
                    count=self.name, pharmacy=self.pharmacie_id.name, nb=self.nb_ecarts,
                    value=self.valeur_ecarts, user=self.env.user.name))
        if not managers:
            _logger.warning("Comptage %s : aucun manager des pharmacies à prévenir pour l'approbation.", self.name)

    def _appliquer_ecarts(self):
        """Chaque écart devient un ajustement d'inventaire natif au numéro de la feuille. L'écart est
        ajouté au stock de maintenant (les ventes faites depuis le comptage restent), sans le faire passer
        sous zéro ; le coût des lignes est figé ; le lot trouvé sur l'étagère est créé."""
        self.ensure_one()
        feuille = self.sudo()
        societe = feuille.company_id
        Quant = self.env["stock.quant"].sudo().with_company(societe).with_context(inventory_mode=True)
        for ligne in feuille.ligne_ids:
            ligne.cout_unitaire = ligne.product_id.with_company(societe).standard_price
        quants = Quant.browse()
        limites = []
        for ligne in feuille.ligne_ids.filtered(lambda l: l._a_un_ecart()):
            lot = ligne.lot_id or ligne._creer_lot_trouve()
            quant = Quant._gather(ligne.product_id, ligne.location_id, lot_id=lot, strict=True)[:1]
            actuel = quant.quantity if quant else 0.0
            cible = max(actuel + ligne.ecart, 0.0)
            ligne.ecart_applique = cible - actuel
            if ligne.uom_id.compare(ligne.ecart_applique, ligne.ecart):
                limites.append(ligne._nom())
            if not ligne.uom_id.compare(cible, actuel):
                continue
            if quant:
                quant.inventory_quantity = cible
            else:
                quant = Quant.create({"product_id": ligne.product_id.id, "location_id": ligne.location_id.id,
                                      "lot_id": lot.id or False, "inventory_quantity": cible})
            quants |= quant
        if quants and isinstance(quants.with_context(inventory_name=feuille.name).action_apply_inventory(), dict):
            # Odoo demande une confirmation (quantité changée entre-temps, produit suivi sans lot).
            raise UserError(self.env._("The stock could not be adjusted: validate the count again."))
        feuille.state = "done"
        feuille.activity_feedback([ACTIVITE_APPROBATION, ACTIVITE_RAPPEL])
        corps = self.env._("Count validated by %(user)s: %(nb)s variance(s) applied to the stock, value %(value).2f.",
                           user=self.env.user.name, nb=feuille.nb_ecarts, value=feuille.valeur_ecarts)
        if limites:
            corps += " " + self.env._("Stock sold since the count, shortage applied in part: %s.", ", ".join(limites))
        feuille.message_post(body=corps)
        _logger.info("Pharmacie %s : comptage %s validé par %s (%d écarts, valeur %.2f).", feuille.pharmacie_id.name,
                     feuille.name, self.env.user.login, feuille.nb_ecarts, feuille.valeur_ecarts)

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
    classe_abc = fields.Selection(
        CLASSES_ABC, string="ABC class", readonly=True,
        help="From the value sold at cost in 90 days when the count was started: A = the products that make "
             "80 % of it, B = the next 15 %, C = the rest and the products not sold.")
    dernier_comptage = fields.Date(string="Previous count", readonly=True,
                                   help="Date of the last validated count of this product before this one.")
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
                                 aggregator=None,
                                 help="Cost of the product in the branch, fixed at validation.")
    valeur_ecart = fields.Float(string="Variance value", digits="Product Price", compute="_compute_ecart", store=True,
                                groups="chantrea_pharmacie.groupe_pharmacien")
    motif = fields.Selection(MOTIFS, string="Reason", groups="chantrea_pharmacie.groupe_pharmacien",
                             help="Why the stock differs from the count. Empty: unexplained.")
    commentaire = fields.Char(string="Comment", groups="chantrea_pharmacie.groupe_pharmacien")
    ecart_applique = fields.Float(
        string="Applied to stock", digits="Product Unit", readonly=True, copy=False,
        groups="chantrea_pharmacie.groupe_pharmacien",
        help="Quantity added to or removed from the stock at validation. A shortage is applied in part when "
             "the stock was sold in the meantime: the stock never goes below zero.")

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
            connu = ligne.comptee and ligne.inventaire_id.state in ETATS_ECARTS
            ligne.ecart = ligne.quantite_comptee - ligne.quantite_theorique if connu else 0.0
            ligne.valeur_ecart = ligne.ecart * ligne.cout_unitaire

    def _a_un_ecart(self):
        self.ensure_one()
        return bool(self.comptee and self.product_id.uom_id.compare(self.ecart, 0))

    def _nom(self):
        self.ensure_one()
        lot = self.lot_id.name or self.lot_nom
        return f"{self.product_id.display_name}, lot {lot}" if lot else self.product_id.display_name

    def _creer_lot_trouve(self):
        """Lot trouvé sur l'étagère et inconnu d'Odoo : créé à la validation, avec la date de la boîte."""
        self.ensure_one()
        if not self.lot_nom:
            return self.env["stock.lot"]
        lot = self.env["stock.lot"].sudo().with_company(self.company_id).create({
            "name": self.lot_nom.strip(), "product_id": self.product_id.id,
            "expiration_date": self.peremption and datetime.combine(self.peremption, time.min)})
        self.sudo().write({"lot_id": lot.id, "lot_nom": False, "peremption": False})
        return lot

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
            refuser_champs_serveur(self, vals, CHAMPS_LIGNE_SERVEUR)
        lignes = super().create([self._valeurs_de_comptage(vals) for vals in vals_list])
        lignes._verifier_emplacements()
        lignes._recalculer_en_revue()
        return lignes

    def _verifier_emplacements(self):
        """Une ligne ne compte que le stock de la pharmacie de sa feuille : sans ce contrôle, une ligne posée
        sur l'emplacement d'une autre pharmacie en lirait et modifierait le stock (audit du lot 16)."""
        if self.env.su:
            return
        for ligne in self.sudo():
            racine = ligne.inventaire_id.pharmacie_id.warehouse_id.view_location_id
            if not ligne.location_id._child_of(racine):
                raise AccessError(self.env._("%s is not a location of this pharmacy.", ligne.location_id.display_name))
            if ligne.lot_id.company_id and ligne.lot_id.company_id != ligne.company_id:
                raise AccessError(self.env._("Lot %s belongs to another pharmacy.", ligne.lot_id.name))

    def write(self, vals):
        self._verifier_saisie(self.inventaire_id, vals, CHAMPS_COMPTEUR)
        refuser_champs_serveur(self, vals, CHAMPS_LIGNE_SERVEUR)
        if not self.env.su and CHAMPS_LIGNE_PREVUE & set(vals) and self.filtered(lambda l: not l.ajoutee):
            raise UserError(self.env._("The product, lot and location of a line of the count cannot be changed."))
        resultat = super().write(self._valeurs_de_comptage(vals))
        if {"location_id", "lot_id", "inventaire_id"} & set(vals):
            self._verifier_emplacements()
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
    @api.model
    def _verifier_cles_libres(self, cles, feuilles):
        """Un lot n'est que sur une feuille ouverte à la fois : deux feuilles qui trouvent le même manque
        l'appliqueraient deux fois au stock. « cles » : (produit, lot, emplacement) ; « feuilles » : ignorées."""
        cles = set(cles)
        for autre in self.sudo().search([
                ("inventaire_id", "not in", feuilles.ids), ("state", "in", ("counting", "review", "approval")),
                ("product_id", "in", list({cle[0] for cle in cles})),
                ("location_id", "in", list({cle[2] for cle in cles}))]):
            if (autre.product_id.id, autre.lot_id.id, autre.location_id.id) in cles:
                raise UserError(self.env._(
                    "%(lot)s is already on the count %(count)s: validate or cancel that count first.",
                    lot=autre._nom(), count=autre.inventaire_id.name))

    def _verifier_autres_feuilles(self):
        lignes = self.sudo()
        self._verifier_cles_libres({(l.product_id.id, l.lot_id.id, l.location_id.id) for l in lignes},
                                   lignes.inventaire_id)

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
        lignes.filtered("ajoutee")._verifier_autres_feuilles()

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


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    dernier_comptage_stupefiants = fields.Date(
        string="Last narcotics count", compute="_compute_dernier_comptage_stupefiants",
        help="Date of the last validated stock count on which narcotics or psychotropics were counted.")

    def _compute_dernier_comptage_stupefiants(self):
        Ligne = self.env["chantrea.inventaire.ligne"].sudo()
        for pharmacie in self:
            pharmacie.dernier_comptage_stupefiants = Ligne.search([
                ("pharmacie_id", "=", pharmacie.id), ("state", "=", "done"), ("stupefiant", "=", True),
                ("comptee", "=", True)], order="date desc", limit=1).date

    @api.model
    def _cron_comptage_stupefiants(self):
        """Le 1ᵉʳ du mois : une feuille « stupéfiants » en brouillon dans chaque pharmacie qui en détient,
        avec un rappel pour le pharmacien responsable. Il la démarre le jour où il compte : la liste des
        lots est alors celle du stock de ce jour (D52)."""
        aujourd_hui = fields.Date.context_today(self)
        for pharmacie in self.search([]):
            Inventaire = self.env["chantrea.inventaire"].sudo().with_company(pharmacie.company_id)
            if Inventaire.search_count([("pharmacie_id", "=", pharmacie.id), ("perimetre", "=", "narcotics"),
                                        ("state", "in", ("draft", "counting", "review", "approval"))], limit=1):
                continue  # le comptage précédent n'est pas terminé : pas de seconde feuille
            if not self.env["stock.quant"].sudo().search_count([
                    ("chantrea_pharmacie_id", "=", pharmacie.id), ("location_id.usage", "=", "internal"),
                    ("quantity", ">", 0),
                    ("product_id.product_tmpl_id.chantrea_delivrance", "=", "stupefiant")], limit=1):
                continue
            responsable = pharmacie._destinataire_des_rappels()
            feuille = Inventaire.create({"pharmacie_id": pharmacie.id, "perimetre": "narcotics",
                                         "date": aujourd_hui, "compteur_id": responsable.id})
            feuille.activity_schedule(
                ACTIVITE_RAPPEL, user_id=responsable.id, date_deadline=fields.Date.add(aujourd_hui, days=5),
                summary=self.env._("Monthly count of narcotics (%s)", pharmacie.name),
                note=self.env._("Start the count, count each lot of narcotics and psychotropics, then validate "
                                "the count. The register shows the counts of the month."))
            _logger.info("Pharmacie %s : comptage mensuel des stupéfiants préparé pour %s.", pharmacie.name,
                         responsable.login)
