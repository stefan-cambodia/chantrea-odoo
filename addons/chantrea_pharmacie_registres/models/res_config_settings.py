from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_peremption_seuil_1 = fields.Integer(related="company_id.root_id.chantrea_peremption_seuil_1",
                                                 readonly=False)
    chantrea_peremption_seuil_2 = fields.Integer(related="company_id.root_id.chantrea_peremption_seuil_2",
                                                 readonly=False)
    chantrea_reappro_delai = fields.Integer(related="company_id.root_id.chantrea_reappro_delai", readonly=False)
    chantrea_reappro_couverture = fields.Integer(related="company_id.root_id.chantrea_reappro_couverture",
                                                 readonly=False)
    chantrea_reception_duree_min = fields.Integer(related="company_id.root_id.chantrea_reception_duree_min",
                                                  readonly=False)
    chantrea_inventaire_seuil = fields.Float(related="company_id.root_id.chantrea_inventaire_seuil", readonly=False)
    chantrea_inventaire_frequence_a = fields.Integer(related="company_id.root_id.chantrea_inventaire_frequence_a",
                                                     readonly=False)
    chantrea_inventaire_frequence_b = fields.Integer(related="company_id.root_id.chantrea_inventaire_frequence_b",
                                                     readonly=False)
    chantrea_inventaire_frequence_c = fields.Integer(related="company_id.root_id.chantrea_inventaire_frequence_c",
                                                     readonly=False)
    chantrea_inventaire_produits_par_feuille = fields.Integer(
        related="company_id.root_id.chantrea_inventaire_produits_par_feuille", readonly=False)
    chantrea_quarantaine_auto = fields.Boolean(related="company_id.root_id.chantrea_quarantaine_auto",
                                               readonly=False)
    chantrea_depots_depuis = fields.Date(related="company_id.root_id.chantrea_depots_depuis", readonly=False)
    chantrea_depot_seuil = fields.Float(related="company_id.root_id.chantrea_depot_seuil", readonly=False)
    chantrea_equilibrage_garde = fields.Integer(related="company_id.root_id.chantrea_equilibrage_garde",
                                                readonly=False)
    chantrea_equilibrage_seuil = fields.Float(related="company_id.root_id.chantrea_equilibrage_seuil",
                                              readonly=False)
