"""Équilibrage du stock entre pharmacies (lot 26, D124 à D127) : transferts proposés chaque matin, validés par un
manager, préparés par les routes du lot 3, suivis jusqu'aux gains (péremption et achats évités)."""
import logging
import math
from collections import defaultdict
from datetime import datetime, timedelta

from odoo import api, fields, models
from odoo.tools import format_amount
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

MANAGERS = "chantrea_pharmacie.groupe_manager"
MOTIFS = [
    ("peremption", "Will expire here"),
    ("surstock", "Overstock"),
    ("dormant", "Dormant stock"),
    ("achat", "Instead of a purchase"),
]
JOURS_REFUS = 30  # une proposition refusée n'est pas refaite avant ce délai (même paire, même médicament)
JOURS_SUIVI = 180  # ventes du lot sauvé suivies pendant ce délai après la réception


def arrondi_bas(quantite):
    """Quantités proposées en unités entières (comprimés, flacons) : jamais plus que ce qui est calculé."""
    return math.floor(quantite + 1e-6)


class ChantreaEquilibrage(models.Model):
    """Proposition de transfert d'une pharmacie vers une autre : une par paire de pharmacies et par calcul."""
    _name = "chantrea.equilibrage"
    _description = "Stock balancing proposal"
    _inherit = ["mail.thread"]
    _order = "state_ordre, valeur desc, id desc"

    name = fields.Char(string="Reference", required=True, readonly=True, copy=False, default="/")
    source_id = fields.Many2one("chantrea.pharmacie", string="From pharmacy", required=True, readonly=True,
                                index=True, ondelete="cascade")
    destination_id = fields.Many2one("chantrea.pharmacie", string="To pharmacy", required=True, readonly=True,
                                     index=True, ondelete="cascade")
    source_company_id = fields.Many2one(related="source_id.company_id", store=True, string="From branch")
    destination_company_id = fields.Many2one(related="destination_id.company_id", store=True, string="To branch")
    state = fields.Selection([
        ("proposee", "Proposed"),
        ("validee", "Transfer prepared"),
        ("recue", "Received"),
        ("refusee", "Refused"),
        ("annulee", "Cancelled"),
    ], string="Status", default="proposee", required=True, readonly=True, tracking=True, index=True)
    state_ordre = fields.Integer(string="Status order", compute="_compute_state_ordre", store=True)
    origine = fields.Selection([("calcul", "Computed"), ("achat", "Purchase")], string="Origin", default="calcul",
                               required=True, readonly=True)
    ligne_ids = fields.One2many("chantrea.equilibrage.ligne", "equilibrage_id", string="Medicines")
    currency_id = fields.Many2one(related="source_company_id.currency_id")
    valeur = fields.Monetary(string="Value at cost", compute="_compute_valeur", store=True)
    chaine_froid = fields.Boolean(string="Cold chain", compute="_compute_valeur", store=True,
                                  help="At least one medicine must stay cold during the transport.")
    motif_refus = fields.Char(string="Reason for refusal", tracking=True)
    validee_par_id = fields.Many2one("res.users", string="Validated by", readonly=True)
    validee_le = fields.Datetime(string="Validated on", readonly=True)
    picking_ids = fields.One2many("stock.picking", "chantrea_equilibrage_id", string="Transfers", readonly=True)
    date_recue = fields.Datetime(string="Received on", readonly=True)
    perte_evitee = fields.Monetary(string="Saved from expiry", compute="_compute_gains", store=True)
    achat_evite = fields.Monetary(string="Purchases avoided", compute="_compute_gains", store=True)
    peut_decider = fields.Boolean(string="Can decide", compute="_compute_peut_decider",
                                  help="Technical: the user is a pharmacies manager of both pharmacies.")

    @api.depends_context("uid")
    def _compute_peut_decider(self):
        manager = self.env.user.has_group(MANAGERS)
        for proposition in self:
            proposition.peut_decider = manager and proposition._chantrea_les_deux_pharmacies()

    def _chantrea_les_deux_pharmacies(self):
        """Les deux pharmacies sont à l'utilisateur, lues sur les pharmacies elles-mêmes (audit du lot 31 : jamais sur
        les sociétés gardées sur la proposition)."""
        self.ensure_one()
        societes = self.env.user.company_ids
        proposition = self.sudo()
        return proposition.source_id.company_id in societes and proposition.destination_id.company_id in societes

    @api.depends("state")
    def _compute_state_ordre(self):
        ordre = {"proposee": 0, "validee": 1, "recue": 2, "refusee": 3, "annulee": 4}
        for proposition in self:
            proposition.state_ordre = ordre.get(proposition.state, 9)

    @api.depends("ligne_ids.valeur", "ligne_ids.chaine_froid", "ligne_ids.quantite")
    def _compute_valeur(self):
        for proposition in self:
            lignes = proposition.ligne_ids.filtered(lambda l: l.quantite > 0)
            proposition.valeur = sum(lignes.mapped("valeur"))
            proposition.chaine_froid = any(lignes.mapped("chaine_froid"))

    @api.depends("ligne_ids.perte_evitee", "ligne_ids.achat_evite")
    def _compute_gains(self):
        for proposition in self:
            proposition.perte_evitee = sum(proposition.ligne_ids.mapped("perte_evitee"))
            proposition.achat_evite = sum(proposition.ligne_ids.mapped("achat_evite"))

    # Écrits seulement par l'application (audit du lot 16) : la proposition se valide ou se refuse par ses actions.
    _CHAMPS_SERVEUR = ("name", "source_id", "destination_id", "state", "origine", "validee_par_id", "validee_le",
                       "date_recue", "purchase_order_id")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, self._CHAMPS_SERVEUR)
            if vals.get("name", "/") == "/":
                vals["name"] = self.env["ir.sequence"].sudo().next_by_code("chantrea.equilibrage") or "/"
        return super().create(vals_list)

    # ------------------------------------------------------------------
    # Calcul des propositions (D124 à D126)
    # ------------------------------------------------------------------
    def write(self, vals):
        # Hors du serveur, seuls le motif de refus et les quantités des lignes (par leurs propres contrôles) changent :
        # sociétés, valeur, chaîne du froid, gains et transferts sont tenus par l'application (audit du lot 31).
        refuser_champs_serveur(self, vals, [nom for nom in vals if nom not in ("motif_refus", "ligne_ids")])
        if not self.env.su and any(commande[0] != 1 for commande in vals.get("ligne_ids") or ()):
            raise AccessError(self.env._("Stock balancing lines are computed by the application."))
        if "motif_refus" in vals and not self.env.su:
            self._chantrea_verifier_manager()
        return super().write(vals)

    @api.model
    def _chantrea_reglages(self, pharmacie):
        racine = pharmacie.company_id.sudo().root_id
        return {
            "garde": racine.chantrea_equilibrage_garde,
            "seuil": racine.chantrea_equilibrage_seuil,
            "cible": racine.chantrea_reappro_delai + racine.chantrea_reappro_couverture,
        }

    @api.model
    def _chantrea_situation(self, pharmacies):
        """Couverture du stock (vue du lot 7) des pharmacies : {(pharmacie, produit): ligne}, stupéfiants exclus
        (D126 : ils ne voyagent pas sur proposition)."""
        lignes = self.env["chantrea.couverture.stock"].sudo().search_fetch(
            [("pharmacie_id", "in", pharmacies.ids),
             ("product_id.product_tmpl_id.chantrea_delivrance", "!=", "stupefiant")],
            ["pharmacie_id", "product_id", "stock_vendable", "en_commande", "moyenne_prevue", "a_commander",
             "dormant"])
        return {(ligne.pharmacie_id, ligne.product_id): ligne for ligne in lignes}

    @api.model
    def _chantrea_deja_en_cours(self):
        """(source, destination, produit) déjà proposés hors calcul, en route, ou refusés depuis peu."""
        limite = fields.Datetime.now() - timedelta(days=JOURS_REFUS)
        lignes = self.env["chantrea.equilibrage.ligne"].sudo().search([
            "|", "|",
            ("equilibrage_id.state", "=", "validee"),
            "&", ("equilibrage_id.state", "=", "proposee"), ("equilibrage_id.origine", "=", "achat"),
            "&", ("equilibrage_id.state", "=", "refusee"), ("equilibrage_id.write_date", ">=", limite)])
        return {(l.equilibrage_id.source_id, l.equilibrage_id.destination_id, l.product_id) for l in lignes}

    @api.model
    def _chantrea_excedents(self, situation, reglages):
        """Stock qu'une pharmacie peut céder en gardant « garde » jours de ventes prévues (dormant : tout)."""
        excedents = {}
        for (pharmacie, produit), ligne in situation.items():
            garde = reglages[pharmacie]["garde"]
            excedent = arrondi_bas(ligne.stock_vendable - ligne.moyenne_prevue * garde)
            if excedent > 0:
                excedents[(pharmacie, produit)] = excedent
        return excedents

    @api.model
    def _chantrea_besoins(self, situation, reglages):
        """Ce qui manque à une pharmacie qui vend le produit pour tenir le délai fournisseur plus le stock à garder
        (même cible que les règles de réapprovisionnement du lot 7), ce qui arrive déjà compté."""
        besoins = {}
        for (pharmacie, produit), ligne in situation.items():
            if ligne.moyenne_prevue <= 0:
                continue
            besoin = math.ceil(ligne.moyenne_prevue * reglages[pharmacie]["cible"]
                               - ligne.stock_vendable - ligne.en_commande - 1e-6)
            if besoin > 0:
                besoins[(pharmacie, produit)] = besoin
        return besoins

    @api.model
    def _chantrea_calculer(self, pharmacies=None):
        """Lignes proposées {(source, destination): [valeurs de ligne]} : péremption d'abord (le lot est perdu
        sinon), puis surstock vers une pharmacie « à commander » et stock dormant vers une pharmacie qui le vend."""
        Pharmacie = self.env["chantrea.pharmacie"].sudo()
        pharmacies = (pharmacies or Pharmacie.search([])).sudo()
        reglages = {p: self._chantrea_reglages(p) for p in pharmacies}
        # Sources possibles de chaque destination : pharmacies reliées (« Resupplied by », D126).
        sources_de = {d: d.approvisionnee_par_ids & pharmacies for d in pharmacies}
        situation = self._chantrea_situation(pharmacies)
        excedents = self._chantrea_excedents(situation, reglages)
        besoins = self._chantrea_besoins(situation, reglages)
        en_cours = self._chantrea_deja_en_cours()
        propositions = defaultdict(list)
        maintenant = fields.Datetime.now()

        # 1. Lots qui périmeront avant d'être vendus ici (risque du lot 7), vers la pharmacie qui les vendra à temps.
        risques = self.env["chantrea.risque.peremption"].sudo().search(
            [("pharmacie_id", "in", pharmacies.ids), ("quantite_a_risque", ">=", 1),
             ("product_id.product_tmpl_id.chantrea_delivrance", "!=", "stupefiant")],
            order="valeur_a_risque desc")
        for risque in risques:
            source, produit = risque.pharmacie_id, risque.product_id
            jours = (risque.lot_id.expiration_date - maintenant).total_seconds() / 86400
            reste = arrondi_bas(risque.quantite_a_risque)
            candidates = []
            for destination in pharmacies:
                if source not in sources_de[destination] or (source, destination, produit) in en_cours:
                    continue
                ligne = situation.get((destination, produit))
                if not ligne or ligne.moyenne_prevue <= 0:
                    continue
                # Ce que la destination vendra avant la péremption, au-delà de son propre stock.
                capacite = arrondi_bas(ligne.moyenne_prevue * jours - ligne.stock_vendable - ligne.en_commande
                                       - sum(v["quantite"] for v in propositions[(source, destination)]
                                             if v["product_id"] == produit.id))
                if capacite > 0:
                    candidates.append((capacite, destination))
            for capacite, destination in sorted(candidates, key=lambda c: -c[0]):
                quantite = min(reste, capacite)
                if quantite <= 0:
                    break
                propositions[(source, destination)].append(self._chantrea_ligne(
                    "peremption", source, destination, produit, quantite, situation, lot=risque.lot_id))
                reste -= quantite
                excedents[(source, produit)] = max(excedents.get((source, produit), 0) - quantite, 0)
                besoins[(destination, produit)] = max(besoins.get((destination, produit), 0) - quantite, 0)

        # 2. Surstock vers une pharmacie « à commander » ; stock dormant vers une pharmacie qui le vend.
        for (destination, produit), besoin in sorted(besoins.items(), key=lambda b: -b[1]):
            a_commander = situation[(destination, produit)].a_commander
            sources = sorted((s for s in sources_de.get(destination, ())
                              if excedents.get((s, produit), 0) > 0 and (s, destination, produit) not in en_cours),
                             key=lambda s: -excedents[(s, produit)])
            for source in sources:
                if besoin <= 0:
                    break
                dormant = situation[(source, produit)].dormant
                if not dormant and not a_commander:
                    continue
                quantite = min(besoin, excedents[(source, produit)])
                propositions[(source, destination)].append(self._chantrea_ligne(
                    "dormant" if dormant else "surstock", source, destination, produit, quantite, situation))
                excedents[(source, produit)] -= quantite
                besoin -= quantite
            besoins[(destination, produit)] = besoin
        return propositions

    @api.model
    def _chantrea_ligne(self, motif, source, destination, produit, quantite, situation, lot=None):
        ici, la_bas = situation.get((source, produit)), situation.get((destination, produit))
        return {
            "motif": motif, "product_id": produit.id, "lot_id": lot.id if lot else False,
            "quantite": quantite, "quantite_proposee": quantite,
            "cout": produit.sudo().with_company(source.company_id).standard_price,
            "stock_source": ici.stock_vendable if ici else 0.0,
            "vendu_jour_source": ici.moyenne_prevue if ici else 0.0,
            "stock_destination": la_bas.stock_vendable if la_bas else 0.0,
            "vendu_jour_destination": la_bas.moyenne_prevue if la_bas else 0.0,
        }

    @api.model
    def _chantrea_recalculer(self, pharmacies=None):
        """Propositions calculées refaites (celles d'un achat, validées ou refusées restent) ; une proposition sous
        le seuil de valeur n'est pas gardée (D126)."""
        Pharmacie = self.env["chantrea.pharmacie"].sudo()
        toutes = Pharmacie.search([])
        pharmacies = toutes if pharmacies is None else pharmacies.sudo()
        # Seules les paires dont les deux pharmacies sont demandées sont refaites (un manager de certaines pharmacies
        # ne supprime pas des propositions qu'il ne pourrait pas refaire, audit du lot 31) ; le calcul voit toutes les
        # pharmacies, comme celui de la nuit.
        self.sudo().search([("state", "=", "proposee"), ("origine", "=", "calcul"),
                            ("source_id", "in", pharmacies.ids), ("destination_id", "in", pharmacies.ids)]).unlink()
        valeurs = []
        for (source, destination), lignes in self._chantrea_calculer(toutes).items():
            if not lignes or source not in pharmacies or destination not in pharmacies:
                continue
            valeur = sum(l["quantite"] * l["cout"] for l in lignes)
            if valeur < self._chantrea_reglages(source)["seuil"]:
                continue
            valeurs.append({"source_id": source.id, "destination_id": destination.id,
                            "ligne_ids": [(0, 0, l) for l in lignes]})
        propositions = self.sudo().create(valeurs)
        # Gains suivis six mois après la réception (le lot sauvé se vend ensuite là-bas).
        self.sudo().search(["|", ("state", "=", "validee"), "&", ("state", "=", "recue"),
                            ("date_recue", ">=", fields.Datetime.now() - timedelta(days=JOURS_SUIVI))])._chantrea_suivre()
        _logger.info("Équilibrage du stock : %d proposition(s) de transfert.", len(propositions))
        return propositions

    def action_recalculer(self):
        if not (self.env.su or self.env.user.has_group(MANAGERS)):
            raise AccessError(self.env._("Only a pharmacies manager can recompute the stock balancing."))
        self._chantrea_recalculer(self.env["chantrea.pharmacie"].search([("company_id", "in", self.env.companies.ids)]))
        return {"type": "ir.actions.client", "tag": "soft_reload"}

    # ------------------------------------------------------------------
    # Validation par un manager (D125)
    # ------------------------------------------------------------------
    def _chantrea_verifier_manager(self):
        if self.env.su:
            return
        if not self.env.user.has_group(MANAGERS):
            raise AccessError(self.env._("Only a pharmacies manager validates or refuses a stock transfer."))
        for proposition in self:
            if not proposition._chantrea_les_deux_pharmacies():
                raise AccessError(self.env._("You manage only one of the pharmacies of %s.", proposition.name))

    def action_valider(self):
        self._chantrea_verifier_manager()
        for proposition in self:
            if proposition.state != "proposee":
                raise UserError(self.env._("%s is not waiting for a decision.", proposition.name))
            lignes = proposition.ligne_ids.filtered(lambda l: l.quantite > 0)
            if not lignes:
                raise UserError(self.env._("Give a quantity to at least one medicine of %s.", proposition.name))
            proposition._chantrea_verifier_garde_fous(lignes)
            proposition.sudo()._chantrea_preparer(lignes)
            proposition.sudo().write({"state": "validee", "validee_par_id": self.env.user.id,
                                      "validee_le": fields.Datetime.now()})
            proposition.message_post(body=self.env._(
                "Validated by %(user)s: transfer of %(count)s medicine(s), %(value)s at cost.",
                user=self.env.user.name, count=len(lignes),
                value=format_amount(self.env, proposition.valeur, proposition.currency_id)))
        return True

    def _chantrea_verifier_garde_fous(self, lignes):
        """Revérifiés à la validation (D126, audit du lot 31) : une proposition peut attendre ; entre-temps un
        médicament devient stupéfiant ou les pharmacies ne sont plus reliées."""
        self.ensure_one()
        proposition = self.sudo()
        if proposition.source_id not in proposition.destination_id.approvisionnee_par_ids:
            raise UserError(self.env._("%(destination)s is no longer resupplied by %(sender)s.",
                                       destination=proposition.destination_id.name, sender=proposition.source_id.name))
        stupefiants = lignes.sudo().product_id.filtered(lambda p: p.chantrea_delivrance == "stupefiant")
        if stupefiants:
            raise UserError(self.env._("Controlled drugs are not transferred on a proposal: %s.",
                                       ", ".join(stupefiants.mapped("display_name"))))

    def action_refuser(self):
        self._chantrea_verifier_manager()
        for proposition in self:
            if proposition.state != "proposee":
                raise UserError(self.env._("%s is not waiting for a decision.", proposition.name))
            if not (proposition.motif_refus or "").strip():
                raise UserError(self.env._("Give the reason for the refusal first (field « Reason for refusal »)."))
            proposition.sudo().state = "refusee"
            proposition._chantrea_signaler_achat_refuse()
        return True

    def action_voir_transferts(self):
        self.ensure_one()
        transferts = self.sudo().picking_ids
        return {
            "type": "ir.actions.act_window", "name": self.env._("Transfers of %s", self.name),
            "res_model": "stock.picking", "view_mode": "list,form", "domain": [("id", "in", transferts.ids)],
            "context": {"create": False, "allowed_company_ids": (
                self.env.companies | (transferts.company_id & self.env.user.company_ids)).ids},
        }

    def _chantrea_signaler_achat_refuse(self):
        """Prolongé par les achats : la demande de prix d'origine est prévenue."""

    def _chantrea_preparer(self, lignes):
        """Réapprovisionnement natif depuis la source (routes du lot 3) : sortie chez la source, réception chez la
        destination. Un lot proposé parce qu'il périmera est réservé tel quel ; le reste en FEFO."""
        self.ensure_one()
        source, destination = self.source_id.sudo(), self.destination_id.sudo()
        route = destination._route_depuis(source)
        societes = (destination.company_id | source.company_id).ids
        Regle = self.env["stock.rule"].sudo().with_context(allowed_company_ids=societes)
        quantites = defaultdict(float)
        for ligne in lignes:
            quantites[ligne.product_id] += ligne.quantite
        Regle.run([
            Regle.Procurement(
                produit, quantite, produit.uom_id, destination.warehouse_id.lot_stock_id, self.name, self.name,
                destination.company_id,
                {"warehouse_id": destination.warehouse_id, "route_ids": route, "date_planned": fields.Datetime.now()},
            ) for produit, quantite in quantites.items()
        ])
        transferts = self.env["stock.picking"].sudo().with_context(allowed_company_ids=societes).search(
            [("origin", "=", self.name), ("state", "not in", ("done", "cancel"))])
        if not transferts:
            raise UserError(self.env._("No transfer could be prepared from %(source)s to %(destination)s.",
                                       source=source.name, destination=destination.name))
        transferts.chantrea_equilibrage_id = self
        sortie = transferts.filtered(lambda p: p.company_id == source.company_id)
        self._chantrea_reserver_lots(sortie, lignes.filtered("lot_id"))
        responsable = source.pharmacien_responsable_id.user_id
        if responsable and sortie:
            for picking in sortie:
                picking.activity_schedule(
                    "mail.mail_activity_data_todo", user_id=responsable.id,
                    summary=self.env._("Send the medicines of %s", self.name),
                    note=self.env._("Stock balancing validated by a manager: prepare and send this transfer to %s.",
                                    destination.name))

    def _chantrea_reserver_lots(self, sortie, lignes_lot):
        """Lots imposés sur la sortie de la source, puis le reste du mouvement en FEFO ; jamais le stock mis de côté
        pour une commande à distance prête (lot 34, D150), que la réservation d'Odoo ne connaît pas."""
        if not sortie:
            return
        sortie = sortie.with_context(allowed_company_ids=sortie.company_id.ids)
        sortie.action_assign()
        stock = self.source_id.sudo().warehouse_id.lot_stock_id
        mis_de_cote = dict(self.env["chantrea.stock.reserve"]._par_lot(self.source_id))
        for mouvement in sortie.move_ids:
            produit = mouvement.product_id
            lignes = lignes_lot.filtered(lambda l: l.product_id == produit)
            if not lignes and not any(mis_de_cote.get(ml.lot_id.id) for ml in mouvement.move_line_ids):
                continue  # réservé par Odoo en FEFO, sans lot mis de côté
            mouvement._do_unreserve()
            # Jamais un lot périmé (la réservation d'Odoo les écarte aussi).
            quants = self.env["stock.quant"].sudo().search(
                [("product_id", "=", produit.id), ("location_id", "child_of", stock.id), ("quantity", ">", 0),
                 ("lot_id", "!=", False), "|", ("lot_id.expiration_date", "=", False),
                 ("lot_id.expiration_date", ">", fields.Datetime.now())]).sorted(
                lambda q: (q.lot_id.expiration_date or datetime.max, q.lot_id.id, q.id))
            libre = {quant: quant.quantity - quant.reserved_quantity for quant in quants}
            for quant in quants:
                pris = min(max(libre[quant], 0.0), mis_de_cote.get(quant.lot_id.id, 0.0))
                if pris > 0:
                    libre[quant] -= pris
                    mis_de_cote[quant.lot_id.id] -= pris
            valeurs = []

            def prendre(choix, quantite):
                for quant in choix:
                    prise = min(quantite, libre[quant])
                    if prise <= 0:
                        continue
                    valeurs.append({"move_id": mouvement.id, "picking_id": mouvement.picking_id.id,
                                    "product_id": produit.id, "product_uom_id": produit.uom_id.id,
                                    "lot_id": quant.lot_id.id, "location_id": quant.location_id.id,
                                    "location_dest_id": mouvement.location_dest_id.id, "quantity": prise})
                    libre[quant] -= prise
                    quantite -= prise
                    if quantite <= 0:
                        break
                return quantite

            demande = mouvement.product_qty
            for ligne in lignes:
                demande -= ligne.quantite - prendre(quants.filtered(lambda q: q.lot_id == ligne.lot_id), ligne.quantite)
            if demande > 0:
                prendre(quants, demande)  # le reste en FEFO
            self.env["stock.move.line"].sudo().create(valeurs)

    # ------------------------------------------------------------------
    # Suivi : réception et gains (D127)
    # ------------------------------------------------------------------
    def _chantrea_suivre(self):
        """Quantités reçues, état, péremption évitée (lot vendu là-bas après la réception) et achats évités ; seulement
        pour un transfert validé (une proposition en attente ou refusée n'a pas de transfert à suivre)."""
        for proposition in self.sudo().filtered(lambda p: p.state in ("validee", "recue")):
            destination = proposition.destination_id
            receptions = proposition.picking_ids.filtered(lambda p: p.company_id == destination.company_id)
            faites = receptions.filtered(lambda p: p.state == "done")
            if proposition.picking_ids and all(p.state == "cancel" for p in proposition.picking_ids):
                proposition.state = "annulee"
                continue
            if not faites:
                continue
            recu = defaultdict(float)  # (produit, lot) → quantité reçue
            for ligne_mvt in faites.move_line_ids:
                recu[(ligne_mvt.product_id, ligne_mvt.lot_id)] += ligne_mvt.quantity
            date_recue = max(faites.mapped("date_done"))
            vendu_lot = proposition._chantrea_vendu_depuis(date_recue)
            for produit, lignes in proposition.ligne_ids.grouped("product_id").items():
                total = sum(q for (p, _lot), q in recu.items() if p == produit)
                for ligne in lignes.sorted(lambda l: not l.lot_id):  # les lots imposés d'abord
                    if ligne.lot_id:
                        quantite = min(recu.get((produit, ligne.lot_id), 0.0), ligne.quantite)
                    else:
                        quantite = min(total, ligne.quantite)
                    total -= quantite
                    vendu = min(vendu_lot.get(ligne.lot_id, 0.0), quantite) if ligne.lot_id else 0.0
                    ligne.write({
                        "quantite_recue": quantite,
                        "achat_evite": quantite * ligne.cout if ligne.motif != "peremption" else 0.0,
                        "perte_evitee": vendu * ligne.cout if ligne.motif == "peremption" else 0.0,
                    })
            valeurs = {"date_recue": date_recue}
            if all(p.state in ("done", "cancel") for p in receptions):
                valeurs["state"] = "recue"
            proposition.write(valeurs)

    def _chantrea_vendu_depuis(self, date):
        """{lot: quantité vendue par la destination depuis la date}, retours déduits."""
        self.ensure_one()
        lots = self.ligne_ids.lot_id
        if not lots:
            return {}
        stock = self.destination_id.sudo().warehouse_id.lot_stock_id
        Ligne = self.env["stock.move.line"].sudo()
        vendu = defaultdict(float)
        for ligne in Ligne.search([("lot_id", "in", lots.ids), ("state", "=", "done"), ("date", ">=", date),
                                   ("location_id", "child_of", stock.id), ("location_dest_id.usage", "=", "customer")]):
            vendu[ligne.lot_id] += ligne.quantity
        for ligne in Ligne.search([("lot_id", "in", lots.ids), ("state", "=", "done"), ("date", ">=", date),
                                   ("location_id.usage", "=", "customer"), ("location_dest_id", "child_of", stock.id)]):
            vendu[ligne.lot_id] -= ligne.quantity
        return vendu


class ChantreaEquilibrageLigne(models.Model):
    _name = "chantrea.equilibrage.ligne"
    _description = "Stock balancing: medicine"
    _order = "equilibrage_id, motif, product_id"

    equilibrage_id = fields.Many2one("chantrea.equilibrage", string="Proposal", required=True, ondelete="cascade",
                                     index=True)
    state = fields.Selection(related="equilibrage_id.state", store=True)
    source_id = fields.Many2one(related="equilibrage_id.source_id", store=True)
    destination_id = fields.Many2one(related="equilibrage_id.destination_id", store=True)
    source_company_id = fields.Many2one(related="equilibrage_id.source_company_id", store=True)
    destination_company_id = fields.Many2one(related="equilibrage_id.destination_company_id", store=True)
    date_recue = fields.Datetime(related="equilibrage_id.date_recue", store=True)
    motif = fields.Selection(MOTIFS, string="Reason", required=True, readonly=True)
    product_id = fields.Many2one("product.product", string="Medicine", required=True, readonly=True)
    uom_id = fields.Many2one(related="product_id.uom_id", string="Unit")
    lot_id = fields.Many2one("stock.lot", string="Lot", readonly=True,
                             help="Lot that would expire unsold here: it is the one sent.")
    expiration_date = fields.Datetime(related="lot_id.expiration_date", string="Expiry")
    chaine_froid = fields.Boolean(related="product_id.product_tmpl_id.chantrea_chaine_froid", string="Cold chain")
    quantite_proposee = fields.Float(string="Proposed", digits="Product Unit", readonly=True)
    quantite = fields.Float(string="Quantity", digits="Product Unit",
                            help="Quantity to send, in the unit of the medicine. 0: not sent.")
    cout = fields.Float(string="Unit cost", digits="Product Price", readonly=True,
                        help="Cost of the medicine in the sending pharmacy.")
    currency_id = fields.Many2one(related="equilibrage_id.currency_id")
    valeur = fields.Monetary(string="Value at cost", compute="_compute_valeur", store=True)
    stock_source = fields.Float(string="Sender stock", digits="Product Unit", readonly=True,
                                help="Sellable stock of the sending pharmacy when computed.")
    vendu_jour_source = fields.Float(string="Sender sales/day", digits=(16, 2), readonly=True)
    stock_destination = fields.Float(string="Receiver stock", digits="Product Unit", readonly=True,
                                     help="Sellable stock of the receiving pharmacy when computed.")
    vendu_jour_destination = fields.Float(string="Receiver sales/day", digits=(16, 2), readonly=True)
    quantite_recue = fields.Float(string="Received", digits="Product Unit", readonly=True)
    perte_evitee = fields.Monetary(string="Saved from expiry", readonly=True,
                                   help="Value at cost of the lot sold by the receiving pharmacy after the transfer.")
    achat_evite = fields.Monetary(string="Purchases avoided", readonly=True,
                                  help="Value at cost of the medicines received instead of being bought.")
    gain = fields.Monetary(string="Gain", compute="_compute_gain", store=True)

    @api.depends("quantite", "cout")
    def _compute_valeur(self):
        for ligne in self:
            ligne.valeur = ligne.quantite * ligne.cout

    @api.depends("perte_evitee", "achat_evite")
    def _compute_gain(self):
        for ligne in self:
            ligne.gain = ligne.perte_evitee + ligne.achat_evite

    @api.constrains("quantite", "quantite_proposee", "lot_id")
    def _check_quantite(self):
        for ligne in self:
            if ligne.quantite < 0:
                raise UserError(self.env._("A quantity cannot be negative."))
            if ligne.lot_id and ligne.quantite > ligne.quantite_proposee:
                raise UserError(self.env._("Lot %s: no more than the quantity at risk can be sent.", ligne.lot_id.name))
            if ligne.quantite > ligne.quantite_proposee:  # la garde de la source (D126, audit du lot 31)
                raise UserError(self.env._(
                    "%(product)s: no more than the proposed quantity (%(quantity)s) can be sent, the sending pharmacy "
                    "keeps its days of sales.", product=ligne.product_id.display_name,
                    quantity=ligne.quantite_proposee))

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("Stock balancing lines are computed by the application."))
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, [nom for nom in self._fields if nom != "quantite"])
        if "quantite" in vals and not self.env.su:
            if any(ligne.state != "proposee" for ligne in self):
                raise UserError(self.env._("The quantities can only change before the validation."))
            self.equilibrage_id._chantrea_verifier_manager()
        return super().write(vals)


class StockPicking(models.Model):
    _inherit = "stock.picking"

    chantrea_equilibrage_id = fields.Many2one("chantrea.equilibrage", string="Stock balancing", readonly=True,
                                              index="btree_not_null", ondelete="set null", copy=False)

    # Posé par l'application seulement (audit du lot 31) : un transfert rattaché à la main annulait une proposition ou
    # la faisait passer pour reçue, avec ses gains. Pas recopié (un retour n'est pas une réception), sauf sur un
    # reliquat.
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, ("chantrea_equilibrage_id",))
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, ("chantrea_equilibrage_id",))
        return super().write(vals)

    def _create_backorder(self, backorder_moves=None):
        reliquats = super()._create_backorder(backorder_moves=backorder_moves)
        for reliquat in reliquats.sudo().filtered(lambda p: p.backorder_id.chantrea_equilibrage_id):
            reliquat.chantrea_equilibrage_id = reliquat.backorder_id.chantrea_equilibrage_id
        return reliquats

    def _action_done(self):
        resultat = super()._action_done()
        self.sudo().chantrea_equilibrage_id._chantrea_suivre()
        return resultat

    def action_cancel(self):
        resultat = super().action_cancel()
        self.sudo().chantrea_equilibrage_id._chantrea_suivre()
        return resultat
