"""Tiers payant à la caisse (lot 17, D85) et à la clôture des sessions (D86)."""
import logging
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import nommer_dans_les_langues
from odoo.addons.chantrea_pharmacie_pos.models.chantrea_delivrance import SYNCHRONISATION_CAISSE
from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart, ecart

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

    def chantrea_instantane_hors_ligne(self, demande):
        """Reste du plafond annuel des cartes des patients chargés par la caisse (lot 37, D157), jamais affiché."""
        resultat = super().chantrea_instantane_hors_ligne(demande)
        ids = [int(p) for p in (demande or {}).get("patients") or [] if str(p).isdigit()]
        patients = self.env["res.partner"].browse(ids).exists()._filtered_access("read")
        jour = fields.Date.context_today(self)
        resultat["chantrea_restes_tiers"] = {
            str(carte.id): carte._reste_pour_caisse(jour.year)
            for carte in patients.sudo().chantrea_adhesion_ids if carte._valide_le(jour)}
        return resultat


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

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._chantrea_verifier_carte(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._chantrea_verifier_carte(vals)
        return super().write(vals)

    def _chantrea_verifier_carte(self, vals):
        """La carte d'une vente n'est posée que par la synchronisation de la caisse (audit du lot 20, T4) : changée
        après coup, la créance partirait sur un autre organisme, ou sur le patient."""
        if "chantrea_adhesion_id" in vals and not (self.env.su or SYNCHRONISATION_CAISSE.get()) \
                and any(vals["chantrea_adhesion_id"] != commande.chantrea_adhesion_id.id for commande in self or [self]):
            raise AccessError(self.env._("The third-party payer card of a sale is set by the till only."))

    def _chantrea_paiements_tiers(self):
        self.ensure_one()
        return self.payment_ids.filtered(lambda p: p.payment_method_id.chantrea_tiers_payant)

    def _chantrea_moment_tiers(self):
        """Moment de la vente pour la carte et le plafond : sa date, sauf si elle sort de sa session (date de caisse
        antidatée pour une carte expirée ou le plafond d'une autre année, T1) — alors le moment de la réception."""
        self.ensure_one()
        maintenant = fields.Datetime.now()
        debut = self.session_id.start_at
        marge = timedelta(minutes=10)
        if self.date_order and (not debut or debut - marge <= self.date_order) and self.date_order <= maintenant + marge:
            return self.date_order, []
        return maintenant, [self.env._("The date of the sale (%s) is outside its session: the card was checked "
                                       "at the date it was received.", self.date_order)]

    def _chantrea_part_attendue(self):
        """Part du tiers recalculée par le serveur (D85), à la date de la vente ; « alertes » : ce qui demande une
        vérification de la prise en charge."""
        self.ensure_one()
        adhesion = self.chantrea_adhesion_id.sudo()
        if not adhesion:
            return {"montant": 0.0, "base": 0.0, "motifs": [], "alertes": [], "jour": False}
        moment, alertes = self._chantrea_moment_tiers()
        lignes = [(l.product_id, l.price_subtotal_incl, l.chantrea_delivrance_id.type == "ordonnance")
                  for l in self.lines if l.qty > 0]
        jour = fields.Date.context_today(self, moment)
        resultat = adhesion._calculer_part(lignes, jour, self.currency_id, sauf_commande=self)
        # Jamais plus que la vente elle-même (échange : +100 et -100 de retour, T5).
        total = max(self.amount_total, 0.0)
        if resultat["montant"] > total:
            resultat["montant"] = self.currency_id.round(total)
            resultat["motifs"].append(self.env._("Never more than the sale total (%s).", total))
        if adhesion.signalement:  # R11 : carte changée par une autre pharmacie depuis la dernière vente
            alertes.append(adhesion.signalement)
        if adhesion.partner_id.commercial_partner_id != self.partner_id.commercial_partner_id:
            alertes.append(self.env._("Card %(card)s is not the card of %(patient)s.", card=adhesion.numero,
                                      patient=self.partner_id.display_name or "?"))
        plafond_vente = adhesion.tiers_id.plafond_vente
        if plafond_vente:
            # Une vente coupée en plusieurs pour contourner le plafond par vente.
            meme_jour = sum(self.env["chantrea.prise.en.charge"].sudo().search([
                ("adhesion_id", "in", adhesion._meme_carte().ids), ("date", "=", jour),
                ("order_id", "!=", self.id), ("state", "!=", "refuse_perte")]).mapped("montant_tiers"))
            paye = sum(self._chantrea_paiements_tiers().mapped("amount"))
            if meme_jour and meme_jour + paye > plafond_vente + 0.009:
                alertes.append(self.env._(
                    "Several third-party sales on %(date)s for card %(card)s: %(amount)s in all, above the limit per "
                    "sale (%(limit)s).", date=jour, card=adhesion.numero, amount=round(meme_jour + paye, 2),
                    limit=plafond_vente))
        resultat.update(alertes=alertes, jour=jour)
        return resultat

    def _chantrea_ventes_tiers_rendues(self):
        """Ventes en tiers payant dont ce ticket rend des articles (T2)."""
        self.ensure_one()
        return self.sudo().lines.refunded_orderline_id.order_id.filtered("chantrea_prise_ids")

    @api.model
    def _process_order(self, order, existing_order):
        # Vente en tiers payant : jamais facturée au patient (la créance du tiers naît à la clôture, D86).
        methodes = [c[2].get("payment_method_id") for c in order.get("payment_ids") or []
                    if len(c) == 3 and isinstance(c[2], dict)]
        tiers = any(self.env["pos.payment.method"].browse(m for m in methodes if m).mapped("chantrea_tiers_payant"))
        if tiers:
            order["to_invoice"] = False
        carte = order.get("chantrea_carte")
        order["chantrea_adhesion_id"] = (self.env["chantrea.adhesion"].sudo().browse(int(carte)).exists().id
                                         if carte else False)
        if tiers and order.get("state") == "paid" and not order["chantrea_adhesion_id"] \
                and not order.get("partner_id"):
            # Ni carte ni patient : la clôture de la session serait bloquée (créance sans client).
            raise UserError(self.env._("A third-party payment needs the patient and their card."))
        return super()._process_order(order, existing_order)

    @api.model
    def _chantrea_facturer_credit(self, order, session):
        # Vente en tiers payant et à crédit : jamais facturée au patient (la facture lui réclamerait aussi la part
        # de l'organisme) ; sa part à crédit reste une créance sur lui.
        methodes = self.env["pos.payment.method"].browse(
            c[2].get("payment_method_id") for c in order.get("payment_ids") or []
            if len(c) == 3 and isinstance(c[2], dict) and c[2].get("payment_method_id"))
        if any(methodes.mapped("chantrea_tiers_payant")):
            return False
        return super()._chantrea_facturer_credit(order, session)

    def _process_saved_order(self, draft):
        if not draft and self.state != "cancel" and self.chantrea_adhesion_id and self._chantrea_paiements_tiers():
            # Deux caisses, même carte, même instant : la seconde est rejouée et voit la première (T7).
            cartes = self.chantrea_adhesion_id.sudo()._meme_carte()
            self.env.cr.execute("UPDATE chantrea_adhesion SET write_date = write_date WHERE id IN %s",
                                [tuple(cartes.ids)])
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self._chantrea_paiements_tiers():
            commande = self.sudo()
            self.env["chantrea.prise.en.charge"]._depuis_commande(commande, commande._chantrea_part_attendue())
            # R11 : le changement de la carte est signalé sur cette vente, plus sur les suivantes.
            commande.chantrea_adhesion_id._meme_carte().filtered("signalement").signalement = False
        if not draft and self.state != "cancel":
            for vente in self._chantrea_ventes_tiers_rendues():
                for prise in vente.sudo().chantrea_prise_ids:
                    prise.a_verifier = True
                    prise.message_post(body=self.env._("Items returned by %s: correct the claim (refusal or new "
                                                       "statement) before billing it.", self.name))
        return resultat

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        for vente in self._chantrea_ventes_tiers_rendues():
            ajouter_ecart(anomalies, "tiers", self.env._("Refund of third-party sale %s: its claim is held until it is corrected.",
                                        vente.name))
        paiements = self._chantrea_paiements_tiers()
        if not paiements:
            return anomalies
        montant = sum(paiements.mapped("amount"))
        adhesion = self.chantrea_adhesion_id.sudo()
        if not adhesion:
            ajouter_ecart(anomalies, "tiers", self.env._("Third-party payment of %s without a card.", montant))
            return anomalies
        attendu = self._chantrea_part_attendue()
        anomalies += [ecart("tiers", alerte) for alerte in attendu["alertes"]]
        if montant > attendu["montant"] + 0.009:
            ajouter_ecart(anomalies, "tiers", self.env._(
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
        if payment.payment_method_id.chantrea_tiers_payant:
            # L'organisme de la prise en charge enregistrée à la réception (pas la carte relue sur la vente, T4).
            prise = self.env["chantrea.prise.en.charge"].sudo().search(
                [("order_id", "=", payment.pos_order_id.id)], limit=1)
            tiers = prise.tiers_id or payment.pos_order_id.chantrea_adhesion_id.sudo().tiers_id
            payeur = tiers.partner_id.commercial_partner_id
            if payeur:
                return self._debit_amounts({
                    "account_id": payeur.with_company(self.company_id).property_account_receivable_id.id,
                    "move_id": self.move_id.id, "partner_id": payeur.id,
                    "name": "%s - %s" % (self.name, payment.payment_method_id.name),
                }, amount, amount_converted)
        return super()._get_split_receivable_vals(payment, amount, amount_converted)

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
                    # Sans créance, elle n'irait sur aucun bordereau ni ne pourrait être refusée : signalée.
                    _logger.warning("Session %s : créance de la prise en charge %s introuvable.", session.name, prise.id)
                    prise.a_verifier = True
                    prise.message_post(body=Markup("<p>%s</p>") % self.env._(
                        "No receivable on %(payer)s found in the closing entry of %(session)s: check the entry.",
                        payer=prise.tiers_id.name, session=session.name))
