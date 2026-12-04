"""Posologie structurée (lot 12, D63) : sur la fiche du médicament (posologie habituelle) et sur la
ligne de vente (celle donnée au patient). La caisse en fait des phrases fixes en khmer et en anglais
(chantrea_pharmacie_pos/static/src/js/regles.js)."""
from odoo import fields, models

UNITES_PRISE = [("tablet", "Tablet"), ("capsule", "Capsule"), ("ml", "ml"), ("sachet", "Sachet"),
                ("drop", "Drop"), ("puff", "Puff"), ("application", "Application"),
                ("suppository", "Suppository")]
REPAS = [("avant", "Before meals"), ("pendant", "With meals"), ("apres", "After meals")]
CHAMPS_POSOLOGIE = ["chantrea_poso_quantite", "chantrea_poso_unite", "chantrea_poso_matin", "chantrea_poso_midi",
                    "chantrea_poso_soir", "chantrea_poso_coucher", "chantrea_poso_repas", "chantrea_poso_duree",
                    "chantrea_poso_note"]


class ChantreaPosologieMixin(models.AbstractModel):
    _name = "chantrea.posologie.mixin"
    _description = "Dosage instructions"

    chantrea_poso_quantite = fields.Float(string="Dose per intake", digits=(6, 2),
                                          help="Quantity taken each time, e.g. 1 tablet, 5 ml.")
    chantrea_poso_unite = fields.Selection(UNITES_PRISE, string="Unit of the dose")
    chantrea_poso_matin = fields.Boolean(string="Morning")
    chantrea_poso_midi = fields.Boolean(string="Noon")
    chantrea_poso_soir = fields.Boolean(string="Evening")
    chantrea_poso_coucher = fields.Boolean(string="Bedtime")
    chantrea_poso_repas = fields.Selection(REPAS, string="Meals")
    chantrea_poso_duree = fields.Integer(string="Duration (days)", help="0: not given (long-term treatment).")
    chantrea_poso_note = fields.Char(string="Dosage note", help="Free advice, e.g. shake well, keep in the fridge.")
