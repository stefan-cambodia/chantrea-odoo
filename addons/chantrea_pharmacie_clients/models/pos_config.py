from odoo import fields, models

from odoo.addons.chantrea_pharmacie.models.outils import nommer_dans_les_langues


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Lus par la caisse : délai de retard au-delà duquel le crédit demande un accord (D68), facturation (D69).
    chantrea_credit_retard_max = fields.Integer(string="Overdue invoices: approval after (days)",
                                                compute="_compute_chantrea_credit_reglages")
    chantrea_credit_facturation = fields.Char(string="Invoicing of credit sales",
                                              compute="_compute_chantrea_credit_reglages")

    def _compute_chantrea_credit_reglages(self):
        for config in self:
            racine = config.company_id.sudo().root_id
            config.chantrea_credit_retard_max = racine.chantrea_credit_retard_max
            config.chantrea_credit_facturation = racine.chantrea_credit_facturation

    def chantrea_instantane_hors_ligne(self, demande):
        """Crédit encore disponible des clients pros chargés par la caisse (lot 37, D158), jamais affiché."""
        resultat = super().chantrea_instantane_hors_ligne(demande)
        ids = [int(p) for p in (demande or {}).get("clients") or [] if str(p).isdigit()]
        clients = self.env["res.partner"].browse(ids).exists()._filtered_access("read")
        situations = clients.commercial_partner_id.sudo()._chantrea_situations()
        retard_max = self.company_id.sudo().root_id.chantrea_credit_retard_max
        resultat["chantrea_credits"] = {
            str(client.id): client._chantrea_credit_pour_caisse(dette, retard, retard_max)
            for client, (dette, retard) in situations.items()}
        return resultat

    def _get_available_pricelists(self):
        """Les tarifs des clients pros sont chargés par les caisses des pharmacies (D67) ; la caisse ne les
        applique qu'au client pro qui les a (ils ne sont pas dans la liste des tarifs au choix)."""
        listes = super()._get_available_pricelists()
        if self.chantrea_pharmacie_id:
            listes |= self.env["product.pricelist"].search([
                ("chantrea_tarif_pro", "=", True), ("company_id", "in", [False, *self.company_id.sudo().parent_ids.ids]),
                ("currency_id", "=", self.currency_id.id)])
        return listes

    def _chantrea_assurer_compte_client(self):
        """Moyen « Customer Account » (vente à crédit, D67) sur chaque caisse de pharmacie : Odoo ne le met
        que sur la première caisse d'une société. Une caisse ouverte le reçoit à la session suivante."""
        for config in self.sudo().filtered(lambda c: c.chantrea_pharmacie_id and not c.current_session_id):
            if config.payment_method_ids.filtered(lambda m: m._chantrea_est_credit()):
                continue
            Methode = self.env["pos.payment.method"].sudo().with_company(config.company_id)
            methode = Methode.search([("company_id", "=", config.company_id.id), ("split_transactions", "=", True),
                                      ("journal_id", "=", False)]).filtered(lambda m: m._chantrea_est_credit())[:1]
            if not methode:
                methode = Methode.create({"name": "Customer Account", "split_transactions": True,
                                          "company_id": config.company_id.id})
                nommer_dans_les_langues(methode, "name", lambda env: env._("Customer Account"))
            config.payment_method_ids |= methode
