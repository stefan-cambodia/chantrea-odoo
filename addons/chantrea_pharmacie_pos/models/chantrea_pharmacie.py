import re

from odoo import fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import nommer_dans_les_langues

MODES_TAUX = [("officiel", "Official rate of the day"), ("fixe", "Fixed till rate")]


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    # Riels à la caisse : réglés pour la pharmacie, repris par toutes ses caisses (modifiables une à une).
    chantrea_taux_mode = fields.Selection(
        MODES_TAUX, string="Riel rate", default="officiel", required=True,
        help="Official rate: the last USD/KHR rate published by the GDT (or NBC). "
             "Fixed rate: the rate posted in the pharmacy, for example 4,000 riels per dollar.")
    chantrea_taux_fixe = fields.Float(string="Fixed till rate", default=4000.0, digits=(12, 2),
                                      help="Riels for 1 US dollar when the rate is fixed.")
    chantrea_arrondi_khr = fields.Integer(
        string="Riel rounding", default=100,
        help="Smallest riel note given back: amounts to pay in riels are rounded up to it.")

    # KHQR (Bakong) de la pharmacie : son propre compte, sur toutes ses caisses (lot 4).
    chantrea_bakong_id = fields.Char(
        string="Bakong account ID", tracking=True,
        help="Bakong account of this pharmacy (e.g. pharmacy@aclb). « Set up KHQR » creates its bank "
             "journal and the KHQR payment methods (dollars and riels) of its tills.")
    chantrea_khqr_methode_ids = fields.Many2many(
        "pos.payment.method", string="KHQR payment methods", compute="_compute_chantrea_khqr_methode_ids")

    def _compute_chantrea_khqr_methode_ids(self):
        for pharmacie in self:
            pharmacie.chantrea_khqr_methode_ids = self.env["pos.payment.method"].sudo().search([
                ("company_id", "=", pharmacie.company_id.id), ("payment_method_type", "=", "qr_code"),
                ("qr_code_method", "=", "emv_qr")]).with_env(self.env)

    def _points_mise_en_service(self):
        points = super()._points_mise_en_service()
        if self.company_id.chantrea_validation_serveur != "non":
            sans_code = self.sudo().employee_ids.filtered(
                lambda e: e.chantrea_pharmacien and not e.chantrea_code_validation_defini)
            if sans_code:
                points.append(self.env._("Set a validation code for %s (employee form): approvals at the till are "
                                         "checked by the server.", ", ".join(sans_code.mapped("name"))))
        caisses = self.sudo().config_ids.filtered(lambda caisse: not caisse.module_pos_hr)
        if caisses:
            points.append(self.env._("Enable « Log in with Employees » on %s: the pharmacists approve "
                                     "prescriptions with their PIN.", ", ".join(caisses.mapped("name"))))
        return points

    def action_configurer_khqr(self):
        """Compte Bakong de la branche, journal de banque, moyens « KHQR en dollars » et « KHQR en
        riels » ajoutés à toutes les caisses de la pharmacie (sans session ouverte). Relançable.
        Réservé aux managers : comptes, journaux et moyens de paiement sont créés par le système."""
        self.ensure_one()
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can set up KHQR payments."))
        identifiant = (self.chantrea_bakong_id or "").strip()
        if not re.match(r"^[a-zA-Z0-9_].*@[a-zA-Z0-9_].*$", identifiant) or len(identifiant) > 32:
            raise UserError(self.env._("Enter the Bakong account ID of the pharmacy, e.g. pharmacy@aclb."))
        if not self.city:
            raise UserError(self.env._("Enter the city of the pharmacy: KHQR codes show it to the customer."))
        branche = self.company_id.sudo()
        Compte = self.env["res.partner.bank"].sudo().with_company(branche)
        compte = Compte.search([("partner_id", "=", branche.partner_id.id), ("proxy_type", "=", "bakong_id_solo")],
                               limit=1)
        valeurs = {"proxy_type": "bakong_id_solo", "proxy_value": identifiant, "include_reference": True}
        if compte:
            compte.write(valeurs)
        else:
            compte = Compte.create({"acc_number": f"KHQR {self.code}", "partner_id": branche.partner_id.id,
                                    "company_id": branche.id, **valeurs})
        Journal = self.env["account.journal"].sudo().with_company(branche)
        journal = Journal.search([("company_id", "=", branche.id), ("bank_account_id", "=", compte.id)], limit=1)
        if not journal:
            journal = Journal.create({"name": f"KHQR {self.name}", "type": "bank", "code": f"Q{self.code}"[:5],
                                      "company_id": branche.id, "bank_account_id": compte.id})
        Methode = self.env["pos.payment.method"].sudo().with_company(branche)
        methodes = Methode
        for libelle, riels in ((lambda env: env._("KHQR in dollars"), False), (lambda env: env._("KHQR in riels"), True)):
            methode = Methode.search([("journal_id", "=", journal.id), ("chantrea_khqr_riels", "=", riels)], limit=1)
            if not methode:
                methode = Methode.create({
                    "name": libelle(self.env), "journal_id": journal.id, "company_id": branche.id,
                    "payment_method_type": "qr_code", "qr_code_method": "emv_qr", "chantrea_khqr_riels": riels})
                nommer_dans_les_langues(methode, "name", libelle)
            methodes |= methode
        ouvertes = self.env["pos.config"]
        for caisse in self.sudo().config_ids:
            if caisse.current_session_id:
                ouvertes |= caisse
            elif methodes - caisse.payment_method_ids:
                caisse.payment_method_ids |= methodes
        if ouvertes:
            return {"type": "ir.actions.client", "tag": "display_notification", "params": {
                "type": "warning", "sticky": True,
                "message": self.env._("KHQR set up. Close the session of %s, then click again to add it to these tills.",
                                      ", ".join(ouvertes.mapped("name")))}}
        return {"type": "ir.actions.client", "tag": "display_notification", "params": {
            "type": "success", "message": self.env._("KHQR set up on the tills of %s.", self.name)}}

    _check_chantrea_taux_fixe = models.Constraint(
        "CHECK(chantrea_taux_mode != 'fixe' OR chantrea_taux_fixe > 0)",
        "The fixed till rate must be greater than zero.")
    _check_chantrea_arrondi_khr = models.Constraint(
        "CHECK(chantrea_arrondi_khr > 0)", "The riel rounding must be greater than zero.")

    def action_nouvelle_caisse(self):
        """Les caisses de pharmacie se connectent avec les employés (PIN) : un pharmacien doit
        pouvoir valider une ordonnance sur la caisse."""
        action = super().action_nouvelle_caisse()
        self.env["pos.config"].browse(action["res_id"]).module_pos_hr = True
        return action
