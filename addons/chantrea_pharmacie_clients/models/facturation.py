"""Facturation des ventes à crédit, relevé de compte et relances des clients pros (D69)."""
import logging
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _chantrea_credits_a_facturer(self, avant=None, partenaires=None):
        """Ventes à crédit des pharmacies pas encore facturées (avant une date, de certains clients)."""
        domaine = [("chantrea_credit", ">", 0), ("account_move", "=", False), ("state", "in", ("paid", "done")),
                   ("config_id.chantrea_pharmacie_id", "!=", False), ("partner_id", "!=", False)]
        if avant:
            domaine.append(("date_order", "<", avant))
        if partenaires:
            domaine.append(("partner_id", "child_of", partenaires.ids))
        return self.sudo().search(domaine, order="date_order")

    def _chantrea_facturer_credits(self):
        """Une facture par client et par caisse (facturation native de plusieurs ventes de caisse, qui annule
        leur part de l'écriture de clôture). Rend les factures faites ; une facture impossible (taux du jour
        manquant…) est signalée au pharmacien responsable, les autres continuent."""
        factures = self.env["account.move"]
        groupes = self.grouped(lambda c: (c.company_id, c.config_id, c.partner_id, c.fiscal_position_id))
        for (societe, caisse, client, _position), commandes in groupes.items():
            try:
                with self.env.cr.savepoint():
                    commandes.write({"to_invoice": True})
                    facture = commandes.with_company(societe).with_context(
                        generate_pdf=False)._generate_pos_order_invoice()
                factures |= facture
                _logger.info("Pharmacie %s : facture %s de %d vente(s) à crédit pour %s.",
                             caisse.chantrea_pharmacie_id.name, facture.name, len(commandes), client.display_name)
            except UserError as erreur:
                pharmacie = caisse.chantrea_pharmacie_id
                pharmacie.sudo().activity_schedule(
                    "mail.mail_activity_data_todo", user_id=pharmacie._destinataire_des_rappels().id,
                    summary=self.env._("Credit sales of %s not invoiced", client.display_name),
                    note=Markup("<p>%s</p>") % str(erreur))
                _logger.warning("Pharmacie %s : ventes à crédit de %s non facturées : %s",
                                caisse.chantrea_pharmacie_id.name, client.display_name, erreur)
        # Ventes réglées à la caisse avant d'être facturées : le crédit du règlement est lettré sur la facture (D136).
        self.env["account.move.line"]._chantrea_lettrer_credits_reglements(factures)
        return factures

    @api.model
    def _cron_chantrea_facturation_mensuelle(self):
        """Le 1er du mois (D69) : ventes à crédit du mois passé, en facturation mensuelle."""
        racine = self.env.company.root_id
        if racine.chantrea_credit_facturation != "mensuelle":
            return
        debut_du_mois = fields.Date.context_today(self).replace(day=1)
        self._chantrea_credits_a_facturer(avant=fields.Datetime.to_datetime(debut_du_mois))._chantrea_facturer_credits()


class ResPartner(models.Model):
    _inherit = "res.partner"

    chantrea_relance_niveau = fields.Integer(
        string="Reminder level", readonly=True, copy=False, tracking=True,
        help="Payment reminders sent for the current overdue invoices (0: none).")
    chantrea_relance_date = fields.Date(string="Last reminder", readonly=True, copy=False)

    def action_chantrea_facturer_credits(self):
        """Bouton de la fiche : facturer tout de suite les ventes à crédit du client (fin de contrat…)."""
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can invoice the credit sales."))
        commandes = self.env["pos.order"]._chantrea_credits_a_facturer(partenaires=self.commercial_partner_id)
        if not commandes:
            raise UserError(self.env._("No credit sale to invoice."))
        factures = commandes._chantrea_facturer_credits()
        return {"type": "ir.actions.act_window", "res_model": "account.move", "name": self.env._("Invoices"),
                "view_mode": "list,form", "domain": [("id", "in", factures.ids)]}

    def action_chantrea_imprimer_releve(self):
        return self.env.ref("chantrea_pharmacie_clients.action_rapport_releve").report_action(self)

    def _chantrea_releve(self):
        """Relevé de compte (D69) : factures impayées, ventes à crédit pas encore facturées, solde."""
        self.ensure_one()
        client = self.commercial_partner_id
        aujourdhui = fields.Date.context_today(self)
        factures = self.env["account.move"].sudo().search([
            ("partner_id", "child_of", client.id), ("move_type", "in", ("out_invoice", "out_refund")),
            ("state", "=", "posted"), ("payment_state", "in", ("not_paid", "partial"))], order="invoice_date, id")
        lignes = []
        for facture in factures:
            signe = -1 if facture.move_type == "out_refund" else 1
            echeance = facture.invoice_date_due or facture.invoice_date
            lignes.append({"numero": facture.name, "date": facture.invoice_date, "echeance": echeance,
                           "montant": signe * facture.amount_total, "reste": signe * facture.amount_residual,
                           "retard": max((aujourdhui - echeance).days, 0) if echeance else 0})
        ventes = self.env["pos.order"]._chantrea_credits_a_facturer(partenaires=client)
        # Règlements reçus aux caisses ces 60 derniers jours (D137) ; le total dû en tient compte, lettrés ou non.
        reglements = self.env["pos.order"].sudo().search([
            ("chantrea_reglement", "=", True), ("partner_id", "child_of", client.id),
            ("state", "in", ("paid", "done", "invoiced")),
            ("date_order", ">=", fields.Datetime.subtract(fields.Datetime.now(), days=60))], order="date_order")
        return {
            "client": client, "date": aujourdhui, "factures": lignes,
            "ventes": [{"numero": v.pos_reference or v.name, "date": v.date_order, "pharmacie": v.chantrea_pharmacie_id.name,
                        "montant": v.chantrea_credit} for v in ventes],
            "reglements": [{"numero": r.pos_reference or r.name, "date": r.date_order,
                            "pharmacie": r.chantrea_pharmacie_id.name, "montant": r.chantrea_reglement_montant,
                            "factures": ", ".join(r.chantrea_reglement_facture_ids.mapped("name"))}
                           for r in reglements],
            "total": client._chantrea_dettes()["total"],
            "en_retard": round(sum(l["reste"] for l in lignes if l["retard"] > 0), 2),
            "devise": self.env.company.currency_id,
        }

    @api.model
    def _cron_chantrea_relances(self):
        """Chaque jour (D69) : relance d'un client pro dont une facture est en retard de 15, 30, 60 jours
        (réglages) ; courriel avec le relevé, activité au pharmacien responsable. Payé : niveau remis à 0."""
        racine = self.env.company.root_id
        seuils = [s for s in (racine.chantrea_relance_1, racine.chantrea_relance_2, racine.chantrea_relance_3) if s]
        clients = self.search([("chantrea_client_pro", "!=", False), ("parent_id", "=", False)])
        situations = clients._chantrea_situations()
        modele = self.env.ref("chantrea_pharmacie_clients.mail_releve_relance")
        for client in clients:
            _dette, retard = situations.get(client, (0.0, 0))
            if not retard:
                if client.chantrea_relance_niveau:
                    client.chantrea_relance_niveau = 0
                continue
            niveau = sum(1 for seuil in seuils if retard >= seuil)
            if niveau <= client.chantrea_relance_niveau:
                continue
            client.write({"chantrea_relance_niveau": niveau, "chantrea_relance_date": fields.Date.context_today(self)})
            if client.email:
                modele.send_mail(client.id, email_layout_xmlid="mail.mail_notification_light")
            facture = self.env["account.move"].sudo().search([
                ("partner_id", "child_of", client.id), ("move_type", "=", "out_invoice"), ("state", "=", "posted"),
                ("payment_state", "in", ("not_paid", "partial"))], order="invoice_date_due", limit=1)
            pharmacie = self.env["chantrea.pharmacie"].sudo().search([("company_id", "=", facture.company_id.id)],
                                                                      limit=1)
            if pharmacie:
                destinataire = pharmacie._destinataire_des_rappels()
                langue = self.with_context(lang=destinataire.lang or self.env.lang)
                client.activity_schedule(
                    "mail.mail_activity_data_todo", user_id=destinataire.id,
                    date_deadline=fields.Date.context_today(self) + timedelta(days=3),
                    summary=langue.env._("Payment reminder %(level)s: %(customer)s", level=niveau,
                                         customer=client.name),
                    note=Markup("<p>%s</p>") % langue.env._(
                        "Invoice overdue by %(days)s days. Statement %(sent)s; call the customer.", days=retard,
                        sent=langue.env._("sent by email") if client.email else langue.env._("not sent (no email)")))
            _logger.info("Client pro %s : relance %d (retard %d jours).", client.name, niveau, retard)
