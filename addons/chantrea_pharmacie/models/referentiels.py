"""Listes configurables des fiches médicaments (données initiales modifiables)."""
from odoo import api, fields, models


class ChantreaPharmacieForme(models.Model):
    _name = "chantrea.pharmacie.forme"
    _description = "Dosage form"
    _order = "sequence, name"

    name = fields.Char(string="Dosage form", required=True, translate=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)


class ChantreaPharmacieVoie(models.Model):
    _name = "chantrea.pharmacie.voie"
    _description = "Route of administration"
    _order = "sequence, name"

    name = fields.Char(string="Route of administration", required=True, translate=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)


class ChantreaPharmacieClasse(models.Model):
    """Classe thérapeutique, hiérarchique ; code ATC (OMS) facultatif."""
    _name = "chantrea.pharmacie.classe"
    _description = "Therapeutic class"
    _parent_store = True
    _rec_name = "complete_name"
    _rec_names_search = ["complete_name", "code"]
    _order = "code, complete_name"

    name = fields.Char(string="Therapeutic class", required=True, translate=True)
    code = fields.Char(string="ATC code", help="WHO Anatomical Therapeutic Chemical code, e.g. J01.")
    parent_id = fields.Many2one("chantrea.pharmacie.classe", string="Parent class", index=True,
                                ondelete="cascade")
    parent_path = fields.Char(index=True)
    complete_name = fields.Char(string="Full name", compute="_compute_complete_name", recursive=True,
                                store=True)
    active = fields.Boolean(default=True)

    @api.depends("name", "code", "parent_id.complete_name")
    def _compute_complete_name(self):
        for classe in self:
            libelle = f"{classe.code} {classe.name}" if classe.code else classe.name
            classe.complete_name = (f"{classe.parent_id.complete_name} / {libelle}"
                                    if classe.parent_id else libelle)
