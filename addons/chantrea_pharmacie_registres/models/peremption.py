import logging
from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)


class ChantreaAlertePeremption(models.Model):
    """Rappel de péremption déjà envoyé : un seul par lot, pharmacie et seuil (0 = périmé)."""
    _name = "chantrea.alerte.peremption"
    _description = "Expiry reminder sent"
    _order = "id desc"

    lot_id = fields.Many2one("stock.lot", string="Lot", required=True, ondelete="cascade", index=True)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    seuil = fields.Integer(string="Days before expiry", required=True)

    _unique_alerte = models.Constraint("unique(lot_id, pharmacie_id, seuil)", "Reminder already sent.")


class StockQuant(models.Model):
    _inherit = "stock.quant"

    chantrea_pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", compute="_compute_chantrea_pharmacie_id", store=True, index=True)
    chantrea_en_quarantaine = fields.Boolean(
        string="In quarantine", compute="_compute_chantrea_pharmacie_id", store=True)
    chantrea_jours_restants = fields.Integer(string="Days left", compute="_compute_chantrea_jours_restants")

    @api.depends("location_id.warehouse_id")
    def _compute_chantrea_pharmacie_id(self):
        pharmacies = self.env["chantrea.pharmacie"].sudo().with_context(active_test=False).search(
            [("warehouse_id", "in", self.location_id.warehouse_id.ids)])
        par_entrepot = {pharmacie.warehouse_id.id: pharmacie.id for pharmacie in pharmacies}
        quarantaines = pharmacies.quarantaine_location_id
        for quant in self:
            quant.chantrea_pharmacie_id = par_entrepot.get(quant.location_id.warehouse_id.id, False)
            quant.chantrea_en_quarantaine = quant.location_id in quarantaines

    @api.depends("expiration_date")
    def _compute_chantrea_jours_restants(self):
        aujourd_hui = fields.Date.context_today(self)
        for quant in self:
            quant.chantrea_jours_restants = (
                (quant.expiration_date.date() - aujourd_hui).days if quant.expiration_date else 0)

    @api.model
    def _chantrea_action_peremption(self, quoi):
        """Stock des pharmacies « bientôt périmé » (premier seuil) ou « périmé », hors quarantaine."""
        maintenant = fields.Datetime.now()
        domaine = [("chantrea_pharmacie_id", "!=", False), ("location_id.usage", "=", "internal"),
                   ("quantity", ">", 0), ("expiration_date", "!=", False)]
        if quoi == "perimes":
            domaine.append(("expiration_date", "<", maintenant))
            nom = self.env._("Expired")
        else:
            # Réglage de la société mère : lu sans droits (un pharmacien d'une seule branche ne lit pas la mère).
            jours = self.env.company.sudo().root_id.chantrea_peremption_seuil_1 or 90
            domaine += [("expiration_date", ">=", maintenant),
                        ("expiration_date", "<", fields.Datetime.add(maintenant, days=jours))]
            nom = self.env._("Expiring within %s days", jours)
        return {
            "type": "ir.actions.act_window",
            "name": nom,
            "res_model": "stock.quant",
            "view_mode": "list",
            "views": [(self.env.ref("chantrea_pharmacie_registres.quant_peremption_view_list").id, "list")],
            "search_view_id": self.env.ref("chantrea_pharmacie_registres.quant_peremption_view_search").id,
            "domain": domaine,
            "context": {"search_default_groupby_pharmacie": 1, "search_default_hors_quarantaine": 1},
        }

    def action_chantrea_quarantaine(self):
        """Déplace ces quantités vers l'emplacement de quarantaine de leur pharmacie (transfert validé).
        Réservé aux pharmaciens : le transfert est fait par le système, et un lot en quarantaine
        n'est plus vendu."""
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can move lots to quarantine."))
        self.check_access("read")
        transferts = self.env["stock.picking"]
        for pharmacie, quants in self.filtered(lambda q: q.quantity > 0 and q.chantrea_pharmacie_id).grouped(
                "chantrea_pharmacie_id").items():
            quants = quants.filtered(lambda q: q.location_id != pharmacie.quarantaine_location_id)
            if quants:
                transferts |= pharmacie._chantrea_mettre_en_quarantaine(quants)
        return transferts


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    nb_lots_bientot_perimes = fields.Integer(compute="_compute_peremptions", string="Lots expiring soon")
    nb_lots_perimes = fields.Integer(compute="_compute_peremptions", string="Expired lots in stock")

    def _compute_peremptions(self):
        maintenant = fields.Datetime.now()
        Quant = self.env["stock.quant"].sudo()
        for pharmacie in self:
            jours = pharmacie.company_id.chantrea_peremption_seuil_1 or 90
            base = [("chantrea_pharmacie_id", "=", pharmacie.id), ("location_id.usage", "=", "internal"),
                    ("location_id", "!=", pharmacie.quarantaine_location_id.id), ("quantity", ">", 0)]
            pharmacie.nb_lots_perimes = len(Quant.search(base + [("expiration_date", "<", maintenant)]).lot_id)
            pharmacie.nb_lots_bientot_perimes = len(Quant.search(base + [
                ("expiration_date", ">=", maintenant),
                ("expiration_date", "<", fields.Datetime.add(maintenant, days=jours))]).lot_id)

    def _chantrea_mettre_en_quarantaine(self, quants, origine=None):
        """Transfert interne validé, du stock de la pharmacie vers sa quarantaine (origine : lots
        périmés, ou le numéro d'un rappel)."""
        self.ensure_one()
        entrepot = self.warehouse_id.sudo()
        transfert = self.env["stock.picking"].sudo().with_company(self.company_id).create({
            "picking_type_id": entrepot.int_type_id.id,
            "location_id": entrepot.lot_stock_id.id,
            "location_dest_id": self.quarantaine_location_id.id,
            "origin": origine or self.env._("Expired lots"),
            "move_ids": [(0, 0, {
                "product_id": produit.id,
                "product_uom_qty": sum(lignes.mapped("quantity")),
                "product_uom": produit.uom_id.id,
                "location_id": entrepot.lot_stock_id.id,
                "location_dest_id": self.quarantaine_location_id.id,
            }) for produit, lignes in quants.grouped("product_id").items()],
        })
        transfert.action_confirm()
        for mouvement in transfert.move_ids:
            mouvement.move_line_ids.unlink()
            self.env["stock.move.line"].sudo().create([{
                "move_id": mouvement.id, "picking_id": transfert.id, "product_id": quant.product_id.id,
                "product_uom_id": quant.product_id.uom_id.id, "lot_id": quant.lot_id.id,
                "location_id": quant.location_id.id, "location_dest_id": self.quarantaine_location_id.id,
                "quantity": quant.quantity,
            } for quant in quants.filtered(lambda q: q.product_id == mouvement.product_id)])
            mouvement.picked = True
        # Lots périmés : c'est le but du transfert, pas d'écran de confirmation (product_expiry).
        transfert.with_context(skip_expired=True).button_validate()
        _logger.info("Pharmacie %s : %d lot(s) mis en quarantaine (%s).", self.name, len(quants.lot_id), transfert.name)
        return transfert

    # ------------------------------------------------------------------
    # Tâche quotidienne : rappels de péremption, quarantaine automatique
    # ------------------------------------------------------------------
    @api.model
    def _cron_peremptions(self):
        aujourd_hui = fields.Date.context_today(self)
        Alerte = self.env["chantrea.alerte.peremption"].sudo()  # registre interne des rappels envoyés
        type_activite = self.env.ref("mail.mail_activity_data_todo")
        for pharmacie in self.search([]):
            societe = pharmacie.company_id
            seuils = sorted({s for s in (societe.chantrea_peremption_seuil_1, societe.chantrea_peremption_seuil_2) if s})
            quants = self.env["stock.quant"].search([
                ("chantrea_pharmacie_id", "=", pharmacie.id), ("location_id.usage", "=", "internal"),
                ("location_id", "!=", pharmacie.quarantaine_location_id.id),
                ("quantity", ">", 0), ("expiration_date", "!=", False)])
            quantites = defaultdict(float)
            for quant in quants:
                quantites[quant.lot_id] += quant.quantity
            deja = {(a.lot_id.id, a.seuil) for a in Alerte.search([("pharmacie_id", "=", pharmacie.id)])}
            for lot, quantite in quantites.items():
                restant = (lot.expiration_date.date() - aujourd_hui).days
                seuil = 0 if restant < 0 else next((s for s in seuils if restant <= s), None)
                if seuil is None or (lot.id, seuil) in deja:
                    continue
                if seuil == 0:
                    resume = self.env._("Expired: %(product)s, lot %(lot)s (%(pharmacy)s)",
                                        product=lot.product_id.display_name, lot=lot.name, pharmacy=pharmacie.name)
                    note = self.env._("%(qty)s in stock. Move it to quarantine; it can no longer be sold.",
                                      qty=quantite)
                else:
                    resume = self.env._("Expires in %(days)s days: %(product)s, lot %(lot)s (%(pharmacy)s)",
                                        days=restant, product=lot.product_id.display_name, lot=lot.name,
                                        pharmacy=pharmacie.name)
                    note = self.env._("%(qty)s in stock, expires on %(date)s.", qty=quantite,
                                      date=lot.expiration_date.strftime("%d/%m/%Y"))
                lot.activity_schedule(activity_type_id=type_activite.id, summary=resume, note=note,
                                      user_id=pharmacie._destinataire_des_rappels().id,
                                      date_deadline=max(lot.expiration_date.date(), aujourd_hui))
                Alerte.create({"lot_id": lot.id, "pharmacie_id": pharmacie.id, "seuil": seuil})
            if societe.chantrea_quarantaine_auto:
                perimes = quants.filtered(lambda q: q.expiration_date and q.expiration_date.date() < aujourd_hui)
                if perimes:
                    pharmacie._chantrea_mettre_en_quarantaine(perimes)
        self.env["chantrea.risque.peremption"]._chantrea_recalculer()
        try:  # lot 26 : d'après le risque tout juste calculé ; un échec n'annule pas les péremptions (audit du lot 31)
            with self.env.cr.savepoint():
                self.env["chantrea.equilibrage"]._chantrea_recalculer()
        except Exception:  # noqa: BLE001
            _logger.exception("Équilibrage du stock : calcul de la nuit en échec.")
