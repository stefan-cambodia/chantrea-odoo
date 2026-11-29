"""Noms des données chargés dans la caisse pour le ticket du client.

La caisse charge les noms dans la langue de la caissière (français) ; le ticket du client
écrit les données dans sa seconde langue, comme les documents imprimés : la langue du client
(français, russe, chinois), sinon l'anglais (chantrea_base/libelles_documents.py).
- chantrea_nom_en : nom anglais ;
- chantrea_noms : {"en": …, "fr": …, "ru": …, "zh": …}, pour les langues installées
  (un nom non traduit reste l'anglais).
"""
from odoo import api, fields, models

from odoo.addons.chantrea_base.libelles_documents import CODES_ODOO


def _calculer_noms(enregistrements, champ="name"):
    installees = {code for code, _nom in enregistrements.env["res.lang"].get_installed()}
    traduits = {
        langue: enregistrements.with_context(lang=code)
        for langue, code in CODES_ODOO.items() if code == "en_US" or code in installees
    }
    for i, enregistrement in enumerate(enregistrements):
        anglais = traduits["en"][i][champ] or ""
        enregistrement.chantrea_nom_en = anglais
        enregistrement.chantrea_noms = {langue: (lot[i][champ] or anglais) for langue, lot in traduits.items()}


class ProductTemplate(models.Model):
    _inherit = "product.template"

    chantrea_nom_en = fields.Char(string="English name", compute="_compute_chantrea_nom_en")
    chantrea_noms = fields.Json(string="Receipt names", compute="_compute_chantrea_nom_en")

    @api.depends("name")
    def _compute_chantrea_nom_en(self):
        _calculer_noms(self)

    @api.model
    def _load_pos_data_fields(self, config_id):
        return super()._load_pos_data_fields(config_id) + ["chantrea_nom_en", "chantrea_noms"]


class UomUom(models.Model):
    _inherit = "uom.uom"

    chantrea_nom_en = fields.Char(string="English name", compute="_compute_chantrea_nom_en")
    chantrea_noms = fields.Json(string="Receipt names", compute="_compute_chantrea_nom_en")

    @api.depends("name")
    def _compute_chantrea_nom_en(self):
        _calculer_noms(self)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_nom_en", "chantrea_noms"]


class AccountTaxGroup(models.Model):
    _inherit = "account.tax.group"

    chantrea_nom_en = fields.Char(string="English name", compute="_compute_chantrea_nom_en")
    chantrea_noms = fields.Json(string="Receipt names", compute="_compute_chantrea_nom_en")

    @api.depends("name")
    def _compute_chantrea_nom_en(self):
        _calculer_noms(self)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_nom_en", "chantrea_noms"]


class PosPaymentMethod(models.Model):
    _inherit = "pos.payment.method"

    chantrea_nom_en = fields.Char(string="English name", compute="_compute_chantrea_nom_en")
    chantrea_noms = fields.Json(string="Receipt names", compute="_compute_chantrea_nom_en")

    @api.depends("name")
    def _compute_chantrea_nom_en(self):
        _calculer_noms(self)
