"""Tiers payant à la caisse (lot 17, D85) et à la clôture des sessions (D86)."""
import logging

from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie.models.outils import nommer_dans_les_langues

_logger = logging.getLogger(__name__)


class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    chantrea_tiers_payant = fields.Boolean(
        string="Third-party payer", readonly=True, copy=False,
        help="Part of the sale paid by the insurer, employer or NGO of the patient's card: a receivable on the "
             "third party, not on the patient.")

    def _chantrea_est_credit(self):
        return super()._chantrea_est_credit() and not self.chantrea_tiers_payant

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_tiers_payant"]


class PosConfig(models.Model):
    _inherit = "pos.config"

    def _chantrea_assurer_tiers_payant(self):
        """Moyen « Tiers payant » (compte client détaillé par vente) sur chaque caisse de pharmacie ; une caisse
        ouverte le reçoit à la session suivante."""
        for config in self.sudo().filtered(lambda c: c.chantrea_pharmacie_id and not c.current_session_id):
            if config.payment_method_ids.filtered("chantrea_tiers_payant"):
                continue
            Methode = self.env["pos.payment.method"].sudo().with_company(config.company_id)
            methode = Methode.search([("company_id", "=", config.company_id.id), ("chantrea_tiers_payant", "=", True)],
                                     limit=1)
            if not methode:
                methode = Methode.create({"name": "Third-party payer", "split_transactions": True,
                                          "chantrea_tiers_payant": True, "company_id": config.company_id.id})
                nommer_dans_les_langues(methode, "name", lambda env: env._("Third-party payer"))
            config.payment_method_ids |= methode


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    def action_nouvelle_caisse(self):
        action = super().action_nouvelle_caisse()
        self.env["pos.config"].browse(action["res_id"])._chantrea_assurer_tiers_payant()
        return action


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_adhesion_id = fields.Many2one("chantrea.adhesion", string="Third-party payer card", readonly=True,
                                           index="btree_not_null")
    # Réservé aux pharmaciens (droits de lecture des prises en charge) : la caisse relit la commande d'un caissier.
    chantrea_prise_ids = fields.One2many("chantrea.prise.en.charge", "order_id", string="Third-party claim",
                                         groups="chantrea_pharmacie.groupe_pharmacien")
    # Carte choisie à la caisse (identifiant) : le serveur en fait chantrea_adhesion_id et la vérifie.
    chantrea_carte = fields.Integer(string="Card chosen at the till", copy=False)

    def _chantrea_paiements_tiers(self):
        self.ensure_one()
        return self.payment_ids.filtered(lambda p: p.payment_method_id.chantrea_tiers_payant)

    def _chantrea_part_attendue(self):
        """Part du tiers recalculée par le serveur (D85), à la date de la vente."""
        self.ensure_one()
        adhesion = self.chantrea_adhesion_id.sudo()
        if not adhesion:
            return {"montant": 0.0, "base": 0.0, "motifs": []}
        lignes = [(l.product_id, l.price_subtotal_incl, l.chantrea_delivrance_id.type == "ordonnance")
                  for l in self.lines if l.qty > 0]
        jour = fields.Date.context_today(self, self.date_order)
        return adhesion._calculer_part(lignes, jour, self.currency_id, sauf_commande=self)

    @api.model
    def _process_order(self, order, existing_order):
        # Vente en tiers payant : jamais facturée au patient (la créance du tiers naît à la clôture, D86).
        methodes = [c[2].get("payment_method_id") for c in order.get("payment_ids") or []
                    if len(c) == 3 and isinstance(c[2], dict)]
        if any(self.env["pos.payment.method"].browse(m for m in methodes if m).mapped("chantrea_tiers_payant")):
            order["to_invoice"] = False
        carte = order.get("chantrea_carte")
        order["chantrea_adhesion_id"] = (self.env["chantrea.adhesion"].sudo().browse(int(carte)).exists().id
                                         if carte else False)
        return super()._process_order(order, existing_order)

    def _process_saved_order(self, draft):
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self._chantrea_paiements_tiers():
            commande = self.sudo()
            self.env["chantrea.prise.en.charge"]._depuis_commande(commande, commande._chantrea_part_attendue())
        return resultat

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        paiements = self._chantrea_paiements_tiers()
        if not paiements:
            return anomalies
        montant = sum(paiements.mapped("amount"))
        adhesion = self.chantrea_adhesion_id.sudo()
        if not adhesion:
            anomalies.append(self.env._("Third-party payment of %s without a card.", montant))
            return anomalies
        if adhesion.partner_id.commercial_partner_id != self.partner_id.commercial_partner_id:
            anomalies.append(self.env._("Card %(card)s is not the card of %(patient)s.", card=adhesion.numero,
                                        patient=self.partner_id.display_name or "?"))
        attendu = self._chantrea_part_attendue()
        if montant > attendu["montant"] + 0.009:
            anomalies.append(self.env._(
                "Third-party part of %(paid)s, more than the %(covered)s covered by %(payer)s. %(reasons)s",
                paid=montant, covered=attendu["montant"], payer=adhesion.tiers_id.name,
                reasons=" ".join(attendu["motifs"])))
        return anomalies


class PosSession(models.Model):
    _inherit = "pos.session"

    @api.model
    def _load_pos_data_models(self, config):
        modeles = super()._load_pos_data_models(config)
        if config.chantrea_pharmacie_id:
            modeles += ["chantrea.tiers.payant"]
        return modeles

    def _get_split_receivable_vals(self, payment, amount, amount_converted):
        """Part du tiers : la créance est sur l'organisme (son compte client), pas sur le patient (D86)."""
        valeurs = super()._get_split_receivable_vals(payment, amount, amount_converted)
        if payment.payment_method_id.chantrea_tiers_payant:
            tiers = payment.pos_order_id.chantrea_adhesion_id.sudo().tiers_id
            payeur = tiers.partner_id.commercial_partner_id
            if payeur:
                valeurs.update(partner_id=payeur.id, account_id=payeur.with_company(
                    self.company_id).property_account_receivable_id.id)
        return valeurs

    def _validate_session(self, *args, **kwargs):
        resultat = super()._validate_session(*args, **kwargs)
        self._chantrea_rattacher_creances()
        return resultat

    def _chantrea_rattacher_creances(self):
        """Chaque prise en charge de la session retrouve sa ligne de créance dans l'écriture de clôture."""
        for session in self.sudo().filtered("move_id"):
            prises = self.env["chantrea.prise.en.charge"].sudo().search(
                [("session_id", "=", session.id), ("ligne_id", "=", False)])
            lignes_libres = session.move_id.line_ids
            for prise in prises:
                payeur = prise.tiers_id.partner_id.commercial_partner_id
                ligne = lignes_libres.filtered(
                    lambda l: l.partner_id == payeur and l.account_id.account_type == "asset_receivable"
                    and session.currency_id.compare_amounts(l.balance, prise.montant_tiers) == 0)[:1]
                if ligne:
                    prise.ligne_id = ligne
                    lignes_libres -= ligne
                else:
                    _logger.warning("Session %s : créance de la prise en charge %s introuvable.", session.name, prise.id)
