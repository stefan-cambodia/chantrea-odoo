"""Interactions entre médicaments (lot 12, D66) : liste tenue par les pharmaciens, alertes à la caisse.

Aucune donnée clinique n'est fournie avec le module : le contenu relève du pharmacien responsable
(choix de l'utilisateur). Chaque côté d'une interaction est un nom générique ou une classe
thérapeutique (ses sous-classes comprises)."""
from odoo import api, fields, models
from odoo.exceptions import ValidationError

GRAVITES = [("precaution", "Precaution"), ("eviter", "Avoid"), ("contre_indique", "Contraindicated")]


class ChantreaInteraction(models.Model):
    _name = "chantrea.interaction"
    _description = "Drug interaction"
    _inherit = ["pos.load.mixin"]
    _order = "rang desc, name"

    name = fields.Char(string="Interaction", compute="_compute_name", store=True)
    a_dci = fields.Char(string="Generic name A", help="e.g. Warfarin. Empty: use the class.")
    a_classe_id = fields.Many2one("chantrea.pharmacie.classe", string="Class A", ondelete="restrict")
    b_dci = fields.Char(string="Generic name B")
    b_classe_id = fields.Many2one("chantrea.pharmacie.classe", string="Class B", ondelete="restrict")
    gravite = fields.Selection(GRAVITES, string="Seriousness", required=True, default="eviter")
    rang = fields.Integer(string="Rank", compute="_compute_rang", store=True,
                          help="Order of the list: contraindicated first, then avoid, then precaution.")
    conseil_en = fields.Char(string="Advice (English)", required=True)
    conseil_km = fields.Char(string="Advice (Khmer)")
    active = fields.Boolean(default=True)

    @api.depends("gravite")
    def _compute_rang(self):
        rangs = {"contre_indique": 3, "eviter": 2, "precaution": 1}
        for interaction in self:
            interaction.rang = rangs.get(interaction.gravite, 0)

    @api.depends("a_dci", "a_classe_id", "b_dci", "b_classe_id")
    def _compute_name(self):
        for interaction in self:
            interaction.name = " + ".join(
                filter(None, [interaction.a_dci or interaction.a_classe_id.complete_name,
                              interaction.b_dci or interaction.b_classe_id.complete_name]))

    @api.constrains("a_dci", "a_classe_id", "b_dci", "b_classe_id")
    def _check_cotes(self):
        for interaction in self:
            if not (interaction.a_dci or interaction.a_classe_id) or not (interaction.b_dci or interaction.b_classe_id):
                raise ValidationError(self.env._("Each side of an interaction needs a generic name or a class."))

    # --- Caisse : toutes les interactions actives, hors ligne compris ---------------------------
    @api.model
    def _load_pos_data_domain(self, data, config):
        return [("active", "=", True)] if config.chantrea_pharmacie_id else [("id", "=", False)]

    @api.model
    def _load_pos_data_fields(self, config):
        return ["id", "name", "a_dci", "a_classe_id", "b_dci", "b_classe_id", "gravite", "conseil_en", "conseil_km"]
