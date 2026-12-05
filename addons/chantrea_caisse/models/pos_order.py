import logging
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

ETATS_KHQR = [
    ("bakong", "Checked by Bakong"),
    ("manuel", "Confirmed by the cashier"),
    ("introuvable", "Not found at Bakong"),
    ("ecart", "Does not match the QR code"),
]

MODES_RENDU = [
    ("mixte", "Dollars + riels"),
    ("riels", "All in riels"),
    ("dollars", "All in dollars"),
]


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_taux = fields.Float(
        string="Till rate", digits=(12, 2), readonly=True,
        help="Riels for 1 US dollar, used by the till for this order.")
    chantrea_mode_rendu = fields.Selection(
        MODES_RENDU, string="Change given in", default="mixte", readonly=True,
        help="Dollars + riels: whole dollars in notes, the cents in riels (US coins do not circulate).")
    chantrea_rendu_usd = fields.Float(string="Change in dollars", digits=(12, 2), readonly=True)
    chantrea_rendu_khr = fields.Float(string="Change in riels", digits=(12, 0), readonly=True)


class PosPayment(models.Model):
    _inherit = "pos.payment"

    chantrea_especes_usd = fields.Float(
        string="Dollars received", digits=(12, 2), readonly=True,
        help="Cash: dollar notes handed over by the customer.")
    chantrea_montant_khr = fields.Float(
        string="Riels", digits=(12, 0), readonly=True,
        help="Cash: riel notes handed over by the customer. KHQR in riels: amount of the QR code.")
    # KHQR vérifié (D60) : vérifié par Bakong à la caisse, ou confirmé par la caissière puis revérifié la nuit.
    chantrea_khqr_md5 = fields.Char(string="KHQR fingerprint", readonly=True, copy=False,
                                    help="MD5 fingerprint of the KHQR code shown to the customer, to find the payment at Bakong.")
    chantrea_khqr_payeur = fields.Char(string="Paid from", readonly=True, copy=False,
                                       help="Bakong account of the customer, as reported by Bakong.")
    chantrea_khqr_etat = fields.Selection(ETATS_KHQR, string="KHQR check", readonly=True, copy=False, index=True)
    chantrea_khqr_verifie_le = fields.Datetime(string="Checked at Bakong on", readonly=True, copy=False)

    def _chantrea_est_khqr(self):
        self.ensure_one()
        methode = self.payment_method_id
        return methode.payment_method_type == "qr_code" and methode.qr_code_method == "emv_qr" and not self.is_change

    # Écrits par le serveur seulement (vérification Bakong) : jamais crus de la caisse (audit du lot 16).
    _CHANTREA_CHAMPS_KHQR = ("chantrea_khqr_etat", "chantrea_khqr_payeur", "chantrea_khqr_verifie_le")

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            for vals in vals_list:
                for champ in self._CHANTREA_CHAMPS_KHQR:
                    vals.pop(champ, None)
        paiements = super().create(vals_list)
        for paiement in paiements.filtered(lambda p: p._chantrea_est_khqr() and not p.chantrea_khqr_etat):
            paiement._chantrea_rattacher_verification()
        return paiements

    def write(self, vals):
        # La caisse renvoie tous les champs d'un paiement : l'état de la vérification venu d'elle est ignoré, et
        # l'empreinte d'un paiement KHQR déjà enregistré ne change plus (il resterait sans revérification).
        if not self.env.su:
            vals = {champ: valeur for champ, valeur in vals.items() if champ not in self._CHANTREA_CHAMPS_KHQR}
            if "chantrea_khqr_md5" in vals and self.filtered("chantrea_khqr_etat"):
                vals.pop("chantrea_khqr_md5")
        return super().write(vals)

    def _chantrea_montant_couvert(self, montant, devise):
        """Le montant payé à Bakong couvre-t-il ce paiement ? En riels : au taux de la caisse, 2 % de marge."""
        self.ensure_one()
        if devise == self.currency_id:
            return self.currency_id.compare_amounts(montant, self.amount) >= 0
        taux = self.pos_order_id.config_id.chantrea_taux_caisse or self.pos_order_id.chantrea_taux
        return bool(taux) and montant >= self.amount * taux * 0.98

    def _chantrea_rattacher_verification(self):
        """« Vérifié par Bakong » seulement avec une vérification du serveur pour ce QR code, qui couvre le
        montant et n'a servi à aucun autre paiement ; sinon « confirmé par la caissière », revérifié la nuit."""
        self.ensure_one()
        verification = self.env["chantrea.khqr.verification"].sudo().search(
            [("md5", "=", self.chantrea_khqr_md5 or "-"), ("paiement_id", "=", False)], limit=1)
        if verification and self._chantrea_montant_couvert(verification.montant, verification.devise_id):
            verification.paiement_id = self
            self.sudo().write({"chantrea_khqr_etat": "bakong", "transaction_id": verification.hash,
                               "chantrea_khqr_payeur": verification.payeur,
                               "chantrea_khqr_verifie_le": verification.create_date})
        else:
            self.sudo().chantrea_khqr_etat = "manuel"

    @api.model
    def _cron_chantrea_reverifier_khqr(self, heures_min=2, jours_max=3):
        """Chaque nuit : les paiements KHQR confirmés à la main sont redemandés à Bakong. Trouvés, ils
        passent « vérifiés » ; absents ou non conformes, ils sont signalés. Sans jeton, rien à faire."""
        jeton, _url = self.env["pos.payment.method"]._chantrea_bakong()
        if not jeton:
            return
        maintenant = fields.Datetime.now()
        paiements = self.search([
            ("chantrea_khqr_etat", "=", "manuel"), ("chantrea_khqr_md5", "!=", False),
            ("create_date", "<", maintenant - timedelta(hours=heures_min)),
            ("create_date", ">", maintenant - timedelta(days=jours_max))], limit=500)
        a_signaler = self.browse()
        khr = self.env.ref("base.KHR")
        for paiement in paiements:
            methode = paiement.payment_method_id
            en_riels = methode.chantrea_khqr_riels
            resultat = methode.chantrea_verifier_khqr(
                paiement.chantrea_khqr_md5, paiement.chantrea_montant_khr if en_riels else paiement.amount,
                khr.id if en_riels else paiement.currency_id.id)
            etat = resultat.get("etat")
            if etat == "paye" and (
                    self.search_count([("id", "!=", paiement.id), ("chantrea_khqr_etat", "=", "bakong"), "|",
                                       ("chantrea_khqr_md5", "=", paiement.chantrea_khqr_md5),
                                       ("transaction_id", "=", resultat.get("hash") or "-")])
                    or (en_riels and not paiement._chantrea_montant_couvert(
                        paiement.chantrea_montant_khr, khr))):
                # Paiement Bakong déjà compté pour une autre vente, ou QR code en riels trop petit pour la vente.
                etat = "ecart"
            if etat == "paye":
                paiement.write({"chantrea_khqr_etat": "bakong", "transaction_id": resultat.get("hash"),
                                "chantrea_khqr_payeur": resultat.get("payeur"), "chantrea_khqr_verifie_le": maintenant})
            elif etat in ("attente", "ecart"):
                paiement.write({"chantrea_khqr_etat": "introuvable" if etat == "attente" else "ecart",
                                "chantrea_khqr_verifie_le": maintenant})
                a_signaler |= paiement
        if a_signaler:
            a_signaler._chantrea_signaler_khqr()
        _logger.info("KHQR revérifiés : %d, signalés : %d.", len(paiements), len(a_signaler))

    def _chantrea_signaler_khqr(self):
        """Paiements KHQR introuvables ou non conformes : notés sur leur commande (les pharmacies
        préviennent aussi le pharmacien responsable)."""
        for paiement in self:
            paiement.pos_order_id.message_post(body=Markup("<p>%s</p>") % self.env._(
                "KHQR payment of %(amount)s confirmed by the cashier: %(state)s. Check it in the banking app.",
                amount=paiement.amount, state=dict(ETATS_KHQR)[paiement.chantrea_khqr_etat]))
