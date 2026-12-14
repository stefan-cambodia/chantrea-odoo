"""Écarts aux règles de la pharmacie relevés par le serveur sur une vente, avec leur cause (lot 25, D119)."""
from odoo import fields, models

CAUSES = [
    ("delivrance", "Dispensing"),
    ("lot", "Lot"),
    ("remise", "Discount or refund"),
    ("tarif", "Professional pricelist"),
    ("credit", "Customer credit"),
    ("pharmacien", "No pharmacist checked in"),
    ("tiers", "Third-party payer"),
    ("distance", "Remote order"),
    ("fidelite", "Loyalty"),
    ("conseil", "Counter advice"),
    ("autre", "Other"),
]


class Ecart(str):
    """Texte d'un écart qui garde sa cause. Reste une chaîne : les extensions qui ajoutent des textes simples
    continuent de marcher (cause « autre »)."""
    cause = "autre"

    def __new__(cls, cause, texte):
        objet = super().__new__(cls, texte)
        objet.cause = cause
        return objet


def ecart(cause, texte):
    return Ecart(cause, texte)


class ChantreaVenteEcart(models.Model):
    """Un écart d'une vente de caisse : la liste de contrôle « Sales to check » est regroupée par cause."""
    _name = "chantrea.vente.ecart"
    _description = "Sale to check: reason"
    _order = "date desc, id"
    _rec_name = "texte"

    order_id = fields.Many2one("pos.order", string="Sale", required=True, ondelete="cascade", index=True,
                               readonly=True)
    cause = fields.Selection(CAUSES, string="Reason", required=True, default="autre", readonly=True, index=True)
    texte = fields.Char(string="Detail", readonly=True)
    date = fields.Datetime(related="order_id.date_order", store=True, string="Date")
    pharmacie_id = fields.Many2one(related="order_id.chantrea_pharmacie_id", store=True, index=True)
    company_id = fields.Many2one(related="order_id.company_id", store=True, index=True)
    employe_id = fields.Many2one(related="order_id.employee_id", string="Employee")
    montant = fields.Monetary(related="order_id.amount_total", string="Total")
    currency_id = fields.Many2one(related="order_id.currency_id")
    verifiee = fields.Boolean(related="order_id.chantrea_verifiee", store=True, string="Checked")
    en_retard = fields.Boolean(related="order_id.chantrea_en_retard", string="Late")
    conclusion = fields.Selection(related="order_id.chantrea_conclusion")

    def action_verifier(self):
        return self.order_id.action_chantrea_verifier()


def ajouter_ecart(anomalies, cause, texte):
    """Pour les extensions de `pos.order._chantrea_anomalies` : ajoute un écart avec sa cause."""
    anomalies.append(ecart(cause, texte))
