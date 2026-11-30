from odoo import api, fields, models


def _normaliser(texte):
    return " ".join((texte or "").split()).casefold()


class ChantreaDelivrance(models.Model):
    _inherit = "chantrea.delivrance"

    ordonnance_id = fields.Many2one("chantrea.ordonnance", string="Prescription", index="btree_not_null",
                                    ondelete="set null", readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        delivrances = super().create(vals_list)
        delivrances._chantrea_rattacher_ordonnance()
        return delivrances

    def write(self, vals):
        resultat = super().write(vals)
        if {"numero_ordonnance", "prescripteur_nom", "date_ordonnance", "type", "order_id"} & set(vals):
            self.filtered(lambda d: not d.ordonnance_id)._chantrea_rattacher_ordonnance()
        return resultat

    def _chantrea_rattacher_ordonnance(self):
        """Ordonnance de chaque délivrance : retrouvée (même pharmacie, n°, prescripteur, date) ou
        créée. Les caissiers n'ont pas accès aux ordonnances : opération faite par le système."""
        Ordonnance = self.env["chantrea.ordonnance"].sudo()
        for delivrance in self.sudo().filtered(
                lambda d: d.type == "ordonnance" and not d.ordonnance_id and d.pharmacie_id):
            candidates = Ordonnance.search([
                ("pharmacie_id", "=", delivrance.pharmacie_id.id),
                ("date", "=", delivrance.date_ordonnance),
                ("numero", "=ilike", (delivrance.numero_ordonnance or "").strip()),
            ]) if delivrance.numero_ordonnance else Ordonnance
            ordonnance = candidates.filtered(
                lambda o: _normaliser(o.prescripteur_nom) == _normaliser(delivrance.prescripteur_nom))[:1]
            if not ordonnance:
                ordonnance = Ordonnance.create({
                    "numero": (delivrance.numero_ordonnance or "").strip() or False,
                    "date": delivrance.date_ordonnance,
                    "patient_nom": delivrance.patient_nom,
                    "patient_age": delivrance.patient_age,
                    "patient_telephone": delivrance.patient_telephone,
                    "prescripteur_nom": delivrance.prescripteur_nom,
                    "prescripteur_etablissement": delivrance.prescripteur_etablissement,
                    "pharmacie_id": delivrance.pharmacie_id.id,
                    "photo": delivrance.photo,
                })
            elif delivrance.photo and not ordonnance.photo:
                ordonnance.photo = delivrance.photo
            delivrance.ordonnance_id = ordonnance
