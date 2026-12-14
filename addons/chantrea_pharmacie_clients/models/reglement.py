"""Règlement des dettes des clients pros à la caisse (lot 30, D134 à D137).

Un règlement est une vente sans article, payée par le client (espèces, KHQR) et compensée par un paiement négatif
sur le « Customer Account » : à la clôture de la session, Odoo en fait un crédit au compte du client (lignes
« pay later » par client), lettré ici sur les factures choisies à la caisse. Les ventes à crédit pas encore
facturées (facturation mensuelle) réglées d'avance laissent un crédit au compte, lettré sur leur facture.
"""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie_pos.models.chantrea_delivrance import SYNCHRONISATION_CAISSE
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart

_logger = logging.getLogger(__name__)

NON_FACTURE = 0  # identifiant, dans le choix de la caisse, des ventes à crédit pas encore facturées
CHAMPS_REGLEMENT = ("chantrea_reglement", "chantrea_reglement_factures", "chantrea_reglement_recu")


def repartir(entrees, montant):
    """Répartit un montant sur des entrées [(clé, reste)] dans leur ordre : {clé: payé}. La dernière payée peut
    l'être en partie ; un reste du montant (au-delà du dû) n'est pas réparti."""
    parts = {}
    for cle, reste in entrees:
        if montant <= 0.005:
            break
        paye = min(reste, montant)
        if paye > 0:
            parts[cle] = round(paye, 2)
            montant -= paye
    return parts


class ResPartner(models.Model):
    _inherit = "res.partner"

    def _chantrea_dettes(self, sauf_commandes=None):
        """Ce que le client pro doit, détaillé pour le règlement (D134) : factures impayées de toutes les pharmacies
        (les plus anciennes d'abord) et ventes à crédit pas encore facturées, déduction faite des règlements pas
        encore lettrés (sessions ouvertes ou crédit au compte). Lu sans droits : les appelants contrôlent l'accès."""
        self.ensure_one()
        client = self.commercial_partner_id.sudo()
        aujourdhui = fields.Date.context_today(self)
        factures = self.env["account.move"].sudo().search([
            ("partner_id", "child_of", client.id), ("move_type", "=", "out_invoice"), ("state", "=", "posted"),
            ("payment_state", "in", ("not_paid", "partial")), ("amount_residual", ">", 0)],
            order="invoice_date_due, invoice_date, id")
        restes = {facture.id: facture.amount_residual for facture in factures}
        non_facture = sum(self.env["pos.order"]._chantrea_credits_a_facturer(partenaires=client).mapped(
            "chantrea_credit"))
        # Avoirs non lettrés et règlements déjà comptabilisés mais pas lettrés (ventes pas encore facturées) : ils
        # couvrent d'abord les ventes pas encore facturées, puis les factures les plus anciennes.
        credits = -sum(self.env["account.move.line"].sudo().search([
            ("partner_id", "child_of", client.id), ("account_id.account_type", "=", "asset_receivable"),
            ("parent_state", "=", "posted"), ("reconciled", "=", False), ("amount_residual", "<", 0)]).mapped(
            "amount_residual"))
        # Règlements des sessions ouvertes, répartis comme ils le seront à la clôture.
        reglements = self.env["pos.order"].sudo().search([
            ("chantrea_reglement", "=", True), ("partner_id", "child_of", client.id),
            ("session_id.state", "!=", "closed"), ("state", "in", ("paid", "done"))], order="date_order, id")
        if sauf_commandes:
            reglements -= sauf_commandes
        for reglement in reglements:
            choix = reglement._chantrea_choix()
            entrees = [(f, restes[f]) for f in factures.ids if f in choix] + (
                [(NON_FACTURE, non_facture)] if NON_FACTURE in choix else [])
            parts = repartir(entrees, reglement.chantrea_reglement_montant)
            for cle, paye in parts.items():
                if cle == NON_FACTURE:
                    non_facture -= paye
                else:
                    restes[cle] -= paye
            credits += reglement.chantrea_reglement_montant - sum(parts.values())
        couvert = min(credits, non_facture)
        non_facture -= couvert
        credits -= couvert
        lignes = []
        for facture in factures:
            reste = restes[facture.id]
            if credits > 0.005:
                couvert = min(credits, reste)
                reste -= couvert
                credits -= couvert
            if reste <= 0.005:
                continue
            echeance = facture.invoice_date_due or facture.invoice_date
            pharmacie = self.env["chantrea.pharmacie"].sudo().search([("company_id", "=", facture.company_id.id)],
                                                                     limit=1)
            lignes.append({"id": facture.id, "nom": facture.name, "pharmacie": pharmacie.name or facture.company_id.name,
                           "date": fields.Date.to_string(facture.invoice_date), "echeance": fields.Date.to_string(echeance),
                           "retard": max((aujourdhui - echeance).days, 0) if echeance else 0,
                           "reste": round(reste, 2)})
        if non_facture > 0.005:
            lignes.append({"id": NON_FACTURE, "nom": self.env._("Credit sales not yet invoiced"), "pharmacie": "",
                           "date": False, "echeance": False, "retard": 0, "reste": round(non_facture, 2)})
        return {"lignes": lignes, "total": round(sum(ligne["reste"] for ligne in lignes), 2)}

    def chantrea_dettes_a_regler(self, config_id):
        """Pour la caisse (D134) : factures et ventes à crédit que ce client pro peut régler. Le client est au
        comptoir et demande à payer : ses factures sont montrées au caissier qui encaisse (choix de l'utilisateur,
        lot 30), ses plafond et retard restent réservés aux pharmaciens (R8)."""
        self.ensure_one()
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users can settle a customer's debt."))
        config = self.env["pos.config"].browse(int(config_id)).exists()
        if not config or not config.chantrea_pharmacie_id or config.company_id not in self.env.user.company_ids:
            raise AccessError(self.env._("This till is not one of your pharmacies."))
        client = self.commercial_partner_id.sudo()
        if not client.chantrea_client_pro:
            raise UserError(self.env._("%s is not a professional customer: there is no debt to settle at the till.",
                                       client.name))
        return client._chantrea_dettes()


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_reglement = fields.Boolean(
        string="Debt payment", readonly=True, copy=False, index="btree_not_null",
        help="Payment, at the till, of invoices or credit sales of a professional customer: no item sold.")
    chantrea_reglement_factures = fields.Char(
        string="Debts chosen at the till", readonly=True, copy=False,
        help="Invoices chosen at the till, oldest first (0: credit sales not yet invoiced).")
    chantrea_reglement_recu = fields.Text(string="Debt payment receipt", readonly=True, copy=False)
    chantrea_reglement_facture_ids = fields.Many2many(
        "account.move", "chantrea_reglement_facture_rel", "order_id", "move_id", string="Invoices paid",
        compute="_compute_chantrea_reglement", store=True, compute_sudo=True)
    chantrea_reglement_montant = fields.Float(
        string="Amount paid on the debt", compute="_compute_chantrea_reglement", store=True, digits=(12, 2))

    @api.model
    def _load_pos_data_fields(self, config):
        """La caisse charge tous les champs d'une vente ; pas les factures réglées, qu'elle chercherait à lire (factures
        d'autres pharmacies, caissier sans droit sur la comptabilité) : le serveur seul s'en sert."""
        # Sans liste, la caisse lit tous les champs que l'utilisateur peut lire (comme ``read()`` sans champs).
        champs = super()._load_pos_data_fields(config) or [
            nom for nom in self.fields_get(attributes=()) if not self._fields[nom].manual]
        return [champ for champ in champs if champ != "chantrea_reglement_facture_ids"]

    def _chantrea_choix(self):
        """Identifiants choisis à la caisse, dans leur ordre (0 : ventes pas encore facturées)."""
        self.ensure_one()
        try:
            return [int(i) for i in (self.chantrea_reglement_factures or "").split(",") if i.strip()]
        except ValueError:
            return []

    @api.depends("chantrea_reglement", "chantrea_reglement_factures", "partner_id", "payment_ids.amount")
    def _compute_chantrea_reglement(self):
        for commande in self:
            if not commande.chantrea_reglement:
                commande.chantrea_reglement_facture_ids = False
                commande.chantrea_reglement_montant = 0.0
                continue
            client = commande.partner_id.commercial_partner_id
            # Seulement des factures de ce client : un identifiant d'une autre facture est ignoré (et signalé).
            commande.chantrea_reglement_facture_ids = self.env["account.move"].browse(
                [i for i in commande._chantrea_choix() if i]).exists().filtered(
                lambda f: f.move_type == "out_invoice" and f.state == "posted"
                and f.commercial_partner_id == client and client)
            commande.chantrea_reglement_montant = -commande.chantrea_credit

    @api.model
    def _process_order(self, order, existing_order):
        # Un règlement n'est jamais facturé (ni à la vente, ni le 1er du mois) : ce n'est pas une vente.
        if order.get("chantrea_reglement"):
            order["to_invoice"] = False
        return super()._process_order(order, existing_order)

    @api.model
    def _chantrea_facturer_credit(self, order, session):
        return False if order.get("chantrea_reglement") else super()._chantrea_facturer_credit(order, session)

    def write(self, vals):
        if any(champ in vals for champ in CHAMPS_REGLEMENT) and not (self.env.su or SYNCHRONISATION_CAISSE.get()) \
                and any(commande.state != "draft" for commande in self):
            raise AccessError(self.env._("A debt payment is kept as the till sent it."))
        return super().write(vals)

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        _ = self.env._
        client = self.partner_id.commercial_partner_id
        if not self.chantrea_reglement:
            if self.chantrea_credit < -0.005:
                ajouter_ecart(anomalies, "credit", _(
                    "%(amount)s taken off the account of %(customer)s in a sale that is not a debt payment.",
                    amount=-self.chantrea_credit, customer=self.partner_id.display_name or "?"))
            return anomalies
        if self.lines:
            ajouter_ecart(anomalies, "credit", _("Debt payment with items sold: a debt payment sells nothing."))
        if not client.sudo().chantrea_client_pro:
            ajouter_ecart(anomalies, "credit", _("Debt payment for %s, who is not a professional customer.",
                                                 self.partner_id.display_name or "?"))
            return anomalies
        if self.chantrea_reglement_montant <= 0:
            ajouter_ecart(anomalies, "credit", _("Debt payment of no amount."))
            return anomalies
        choisies = [i for i in self._chantrea_choix() if i]
        if len(choisies) != len(self.chantrea_reglement_facture_ids):
            ajouter_ecart(anomalies, "credit", _("Debt payment naming invoices that are not unpaid invoices of %s.",
                                                 client.display_name))
        du = client._chantrea_dettes(sauf_commandes=self)["total"]
        if self.chantrea_reglement_montant > du + 0.01:
            ajouter_ecart(anomalies, "credit", _(
                "Debt payment of %(amount)s while %(customer)s owed %(owed)s: the rest stays on their account.",
                amount=self.chantrea_reglement_montant, customer=client.display_name, owed=du))
        return anomalies

    def _chantrea_lettrer_reglement(self, ligne):
        """Lettre le crédit d'un règlement sur les factures choisies, de la plus ancienne à la plus récente (la
        dernière en partie) ; le reste demeure au crédit du compte (ventes pas encore facturées, avance)."""
        self.ensure_one()
        factures = self.chantrea_reglement_facture_ids.sorted(lambda f: (f.invoice_date_due or f.invoice_date, f.id))
        for facture in factures:
            if ligne.reconciled or ligne.amount_residual >= -0.005:
                break
            debits = facture.line_ids.filtered(
                lambda l: l.account_id == ligne.account_id and not l.reconciled and l.amount_residual > 0)
            if debits:
                (ligne | debits).reconcile()
        _logger.info("Règlement %s de %s : lettré sur %s, reste au compte %.2f.", self.name,
                     self.partner_id.display_name, ", ".join(factures.mapped("name")) or "-", -ligne.amount_residual)


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    chantrea_reglement_commande_id = fields.Many2one(
        "pos.order", string="Debt payment at the till", readonly=True, copy=False, index="btree_not_null")

    def _chantrea_lettrer_credits_reglements(self, factures):
        """Crédits de règlements encore ouverts du client lettrés sur ses nouvelles factures (ventes à crédit
        réglées avant d'être facturées, D136)."""
        for facture in factures.filtered(lambda f: f.move_type == "out_invoice" and f.state == "posted"):
            credits = self.sudo().search([
                ("partner_id", "child_of", facture.commercial_partner_id.id), ("reconciled", "=", False),
                ("chantrea_reglement_commande_id", "!=", False), ("parent_state", "=", "posted"),
                ("amount_residual", "<", 0)], order="date, id")
            for credit in credits:
                debits = facture.line_ids.filtered(
                    lambda l: l.account_id == credit.account_id and not l.reconciled and l.amount_residual > 0)
                if not debits:
                    break
                (credit | debits).reconcile()


class PosSession(models.Model):
    _inherit = "pos.session"

    def _get_split_receivable_vals(self, payment, amount, amount_converted):
        vals = super()._get_split_receivable_vals(payment, amount, amount_converted)
        commande = payment.pos_order_id
        if commande.chantrea_reglement:
            vals["chantrea_reglement_commande_id"] = commande.id
            vals["name"] = "%s - %s" % (vals.get("name") or "", commande.pos_reference or commande.name)
        return vals

    def _reconcile_account_move_lines(self, data):
        data = super()._reconcile_account_move_lines(data)
        lignes = data.get("pay_later_move_lines")
        for ligne in (lignes or self.env["account.move.line"]).filtered("chantrea_reglement_commande_id"):
            ligne.chantrea_reglement_commande_id._chantrea_lettrer_reglement(ligne)
        return data

    def _chantrea_donnees_cloture(self):
        """Rapport de clôture (D137) : les règlements de dettes à part, pas comptés comme des ventes."""
        donnees = super()._chantrea_donnees_cloture()
        reglements = self._get_closed_orders().filtered("chantrea_reglement")
        donnees["nb_ventes"] -= len(reglements)
        donnees["nb_reglements"] = len(reglements)
        donnees["total_reglements"] = sum(reglements.mapped("chantrea_reglement_montant"))
        return donnees

