"""Paiements KHQR confirmés par Bakong au serveur (audit du lot 16).

La caisse demande au serveur si le QR code a été payé (``chantrea_verifier_khqr``) ; quand Bakong répond
« payé », le serveur le note ici. Un paiement de caisse n'est « vérifié par Bakong » que s'il trouve sa
vérification (même empreinte, montant couvert) et qu'elle n'a servi à aucun autre paiement : l'état envoyé
par la caisse n'est jamais cru, et un paiement réel ne couvre pas deux ventes.
"""
from odoo import fields, models


class ChantreaKhqrVerification(models.Model):
    _name = "chantrea.khqr.verification"
    _description = "KHQR payment confirmed by Bakong"
    _order = "id desc"

    md5 = fields.Char(string="KHQR fingerprint", required=True, readonly=True)
    hash = fields.Char(string="Bakong reference", readonly=True)
    montant = fields.Float(string="Amount", readonly=True)
    devise_id = fields.Many2one("res.currency", string="Currency", readonly=True)
    payeur = fields.Char(string="Paid from", readonly=True)
    methode_id = fields.Many2one("pos.payment.method", string="Payment method", readonly=True, ondelete="cascade")
    paiement_id = fields.Many2one("pos.payment", string="Payment", readonly=True, ondelete="set null", index=True)

    _md5_unique = models.Constraint("UNIQUE(md5)", "A KHQR code is confirmed once.")

    def _noter(self, methode, md5, resultat, montant, devise_id):
        """Vérification réussie à la caisse : notée une fois par QR code."""
        if not self.sudo().search_count([("md5", "=", md5)]):
            self.sudo().create({"md5": md5, "hash": resultat.get("hash"), "payeur": resultat.get("payeur"),
                                "montant": float(montant), "devise_id": devise_id, "methode_id": methode.id})
