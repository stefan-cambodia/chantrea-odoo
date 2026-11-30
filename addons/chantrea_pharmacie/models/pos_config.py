from odoo import api, fields, models
from odoo.exceptions import ValidationError

from .outils import nommer_dans_les_langues


class PosConfig(models.Model):
    _inherit = "pos.config"

    # Une branche = une pharmacie : la pharmacie d'une caisse découle de sa société, sans saisie
    # possible d'une mauvaise pharmacie (docs/pharmacy/DECISIONS.md, D23).
    chantrea_pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", compute="_compute_chantrea_pharmacie_id", store=True,
        index=True, help="Pharmacy of the branch this till belongs to.")

    def _chantrea_assurer_especes(self):
        """Chaque caisse a son tiroir : Odoo ne crée un moyen « Espèces » (et son journal) que pour la
        première caisse d'une société ; les suivantes d'une même pharmacie en reçoivent un ici."""
        for config in self.filtered(lambda c: not c.payment_method_ids.filtered("is_cash_count")):
            Caisse = config.with_company(config.company_id)
            codes = set(self.env["account.journal"].sudo().search(
                [("company_id", "=", config.company_id.id)]).mapped("code"))
            code = next(f"CSH{n}" for n in range(1, 100) if f"CSH{n}" not in codes)
            especes = Caisse._create_cash_payment_method({"name": self.env._("Cash %s", config.name), "code": code})
            config.payment_method_ids |= especes
            nommer_dans_les_langues(especes, "name", lambda env, nom=config.name: env._("Cash %s", nom))

    @api.depends("company_id")
    def _compute_chantrea_pharmacie_id(self):
        pharmacies = self.env["chantrea.pharmacie"].sudo().with_context(active_test=False).search(
            [("company_id", "in", self.company_id.ids)])
        par_societe = {pharmacie.company_id.id: pharmacie.id for pharmacie in pharmacies}
        for config in self:
            config.chantrea_pharmacie_id = par_societe.get(config.company_id.id, False)

    @api.constrains("chantrea_pharmacie_id", "picking_type_id")
    def _check_chantrea_entrepot(self):
        for config in self.filtered("chantrea_pharmacie_id"):
            entrepot = config.chantrea_pharmacie_id.sudo().warehouse_id
            if config.picking_type_id.warehouse_id != entrepot:
                raise ValidationError(self.env._(
                    "The till %(till)s must sell from the warehouse of %(pharmacy)s (%(warehouse)s).",
                    till=config.name, pharmacy=config.chantrea_pharmacie_id.name, warehouse=entrepot.name))
