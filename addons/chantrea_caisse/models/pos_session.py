import logging

from markupsafe import Markup

from odoo import fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)


class PosSession(models.Model):
    _inherit = "pos.session"

    # Fond de caisse et comptage du tiroir par devise (D58). Odoo garde son total en dollars
    # (fond, attendu, compté, écart) ; ces champs disent ce qu'il y avait de chaque billet.
    chantrea_fond_usd = fields.Monetary(string="Opening float in dollars", readonly=True, copy=False)
    chantrea_fond_khr = fields.Integer(string="Opening float in riels", readonly=True, copy=False)
    chantrea_fond_taux = fields.Float(string="Rate of the opening float", digits=(12, 2), readonly=True, copy=False)
    chantrea_comptage_fait = fields.Boolean(string="Counted in dollars and riels", readonly=True, copy=False)
    chantrea_attendu_usd = fields.Monetary(string="Dollars expected", readonly=True, copy=False)
    chantrea_attendu_khr = fields.Integer(string="Riels expected", readonly=True, copy=False)
    chantrea_compte_usd = fields.Monetary(string="Dollars counted", readonly=True, copy=False)
    chantrea_compte_khr = fields.Integer(string="Riels counted", readonly=True, copy=False)
    chantrea_ecart_usd = fields.Monetary(string="Difference in dollars", readonly=True, copy=False)
    chantrea_ecart_khr = fields.Integer(string="Difference in riels", readonly=True, copy=False)
    chantrea_ecart_valeur = fields.Monetary(
        string="Cash difference", readonly=True, copy=False,
        help="Dollars and riels counted minus expected, valued in dollars. Negative: money is missing.")
    chantrea_ecart_absolu = fields.Monetary(
        string="Absolute difference", readonly=True, copy=False,
        help="Size of the difference, missing or extra: added up, shortages and surpluses do not cancel out.")
    chantrea_ecart_signale = fields.Boolean(
        string="Difference to explain", readonly=True, copy=False, index=True,
        help="The cash difference is above the threshold of the till: the closing note explains it.")

    def write(self, vals):
        """Fond, comptage et écart : écrits par les méthodes de la caisse, qui les calculent (audit du lot 16)."""
        if not self.env.su and any(champ.startswith("chantrea_") for champ in vals):
            raise AccessError(self.env._("The cash count of a session is recorded by the till."))
        return super().write(vals)

    def _chantrea_riels_du_tiroir(self):
        """Dollars et riels entrés et sortis du tiroir pendant la session.

        Odoo compte le tiroir en dollars. Les billets en dollars sont comptés tels quels
        (dollars reçus − dollars rendus) ; les riels valent le reste, ce qui comprend les
        arrondis de chaque vente. Compter exactement les billets attendus ne crée donc aucun écart.
        Le fond de caisse est compté avec les dollars."""
        self.ensure_one()
        especes = self.payment_method_ids.filtered(lambda pm: pm.type == "cash")[:1]
        commandes = self._get_closed_orders()
        paiements = commandes.payment_ids.filtered(lambda p: p.payment_method_id == especes)
        recus = paiements.filtered(lambda p: not p.is_change)
        riels_recus = sum(recus.mapped("chantrea_montant_khr"))
        riels_rendus = sum(commandes.mapped("chantrea_rendu_khr"))
        dollars_recus = sum(p.chantrea_especes_usd if p.chantrea_montant_khr else p.amount for p in recus)
        dollars_rendus = 0.0
        for commande in commandes:
            if commande.chantrea_taux:
                dollars_rendus += commande.chantrea_rendu_usd
            else:
                # Vente enregistrée sans la caisse en riels : la monnaie a été rendue en dollars.
                dollars_rendus -= sum(paiements.filtered(
                    lambda p: p.is_change and p.pos_order_id == commande).mapped("amount"))
        return {
            "recus": riels_recus,
            "rendus": riels_rendus,
            "net": riels_recus - riels_rendus,
            "dollars_session": self.currency_id.round(dollars_recus - dollars_rendus),
        }

    def _chantrea_donnees_cloture(self):
        """Chiffres du rapport de clôture (D58) : ventes, retours, remises, paiements par moyen, tiroir."""
        self.ensure_one()
        commandes = self._get_closed_orders()
        retours = commandes.filtered(lambda c: c.is_refund or c.amount_total < 0)
        ventes = commandes - retours
        lignes = ventes.lines.filtered(lambda l: l.qty > 0 and l.discount)
        paiements = []
        for methode in self.payment_method_ids:
            lignes_paiement = commandes.payment_ids.filtered(lambda p: p.payment_method_id == methode)
            if lignes_paiement:
                paiements.append({"methode": methode, "montant": sum(lignes_paiement.mapped("amount")),
                                  "nombre": len(lignes_paiement.filtered(lambda p: not p.is_change))})
        return {
            "nb_ventes": len(ventes), "total_ventes": sum(ventes.mapped("amount_total")),
            "nb_retours": len(retours), "total_retours": -sum(retours.mapped("amount_total")),
            "remises": self.currency_id.round(sum(l.price_unit * l.qty * l.discount / 100 for l in lignes)),
            "nb_remises": len(lignes),
            "paiements": paiements,
            "riels": self._chantrea_riels_du_tiroir() if self.cash_journal_id else {},
        }

    def action_chantrea_imprimer_cloture(self):
        return self.env.ref("chantrea_caisse.action_rapport_cloture").report_action(self)

    def get_closing_control_data(self):
        donnees = super().get_closing_control_data()
        details = donnees.get("default_cash_details")
        if details:
            riels = self._chantrea_riels_du_tiroir()
            valeur = self.currency_id.round(details["payment_amount"] - riels["dollars_session"])
            riels["valeur_usd"] = valeur
            # Riels du fond de caisse, comptés dans le fond d'Odoo à leur valeur du jour d'ouverture.
            valeur_fond = (self.chantrea_fond_khr / self.chantrea_fond_taux) if self.chantrea_fond_taux else 0.0
            riels["fond_khr"] = self.chantrea_fond_khr
            riels["attendus_khr"] = self.chantrea_fond_khr + riels["net"]
            riels["dollars_attendus"] = self.currency_id.round(details["amount"] - valeur - valeur_fond)
            # Taux qui ramène les riels attendus à leur valeur ; sans riels, le taux de la caisse.
            riels["taux"] = (riels["net"] / valeur) if riels["net"] and valeur else self.config_id.chantrea_taux_caisse
            riels["ecart_signale"] = self.config_id.chantrea_ecart_signale
            details["chantrea_riels"] = riels
        return donnees

    # ------------------------------------------------------------------
    # Fond et comptage en dollars et en riels (D58), appelés par la caisse
    # ------------------------------------------------------------------
    def chantrea_enregistrer_fond(self, usd, khr):
        """Fond de caisse compté à l'ouverture : rend sa valeur en dollars, celle qu'Odoo enregistre."""
        self.ensure_one()
        if self.state != "opening_control":
            raise UserError(self.env._("This session is already open."))
        self.check_access("write")
        taux = self.config_id.chantrea_taux_caisse
        usd, khr = max(float(usd or 0), 0.0), max(int(khr or 0), 0)
        self.sudo().write({"chantrea_fond_usd": usd, "chantrea_fond_khr": khr, "chantrea_fond_taux": taux})
        return self.currency_id.round(usd + (khr / taux if taux else 0.0))

    def chantrea_enregistrer_comptage(self, usd, khr):
        """Comptage du tiroir à la clôture : attendu et écart dans chaque devise, calculés ici."""
        self.ensure_one()
        if self.state not in ("opened", "closing_control"):
            raise UserError(self.env._("This session is already closed."))
        self.check_access("write")
        details = self.get_closing_control_data().get("default_cash_details")
        if not details:
            return {}
        riels = details["chantrea_riels"]
        usd, khr = float(usd or 0), int(khr or 0)
        ecart_usd = self.currency_id.round(usd - riels["dollars_attendus"])
        ecart_khr = khr - int(round(riels["attendus_khr"]))
        valeur = self.currency_id.round(ecart_usd + (ecart_khr / riels["taux"] if riels["taux"] else 0.0))
        seuil = self.config_id.chantrea_ecart_signale
        self.sudo().write({
            "chantrea_comptage_fait": True, "chantrea_compte_usd": usd, "chantrea_compte_khr": khr,
            "chantrea_attendu_usd": riels["dollars_attendus"], "chantrea_attendu_khr": int(round(riels["attendus_khr"])),
            "chantrea_ecart_usd": ecart_usd, "chantrea_ecart_khr": ecart_khr, "chantrea_ecart_valeur": valeur,
            "chantrea_ecart_absolu": abs(valeur),
            "chantrea_ecart_signale": bool(seuil and abs(valeur) > seuil),
        })
        return {"ecart_usd": ecart_usd, "ecart_khr": ecart_khr, "ecart_valeur": valeur,
                "ecart_signale": self.chantrea_ecart_signale}

    def update_closing_control_state_session(self, notes):
        resultat = super().update_closing_control_state_session(notes)
        self._chantrea_controler_comptage()
        if self.chantrea_ecart_signale:
            self._chantrea_signaler_ecart(notes)
        return resultat

    def close_session_from_ui(self, bank_payment_method_diff_pairs=None):
        signale = self.chantrea_ecart_signale
        self._chantrea_controler_comptage()
        if self.chantrea_ecart_signale and not signale:
            self._chantrea_signaler_ecart(self.closing_notes)
        return super().close_session_from_ui(bank_payment_method_diff_pairs)

    def _chantrea_controler_comptage(self):
        """Le comptage en dollars et en riels doit donner le total compté qu'Odoo enregistre (et comptabilise) :
        sans comptage par devise, ou avec un comptage qui ne correspond pas, l'écart d'Odoo fait foi et un
        comptage différent est toujours signalé (audit du lot 16)."""
        for session in self.sudo().filtered(lambda s: s.cash_journal_id and s.config_id.cash_control):
            natif = session.cash_register_difference
            if session.chantrea_comptage_fait and abs(session.chantrea_ecart_valeur - natif) <= 0.10:
                continue
            seuil = session.config_id.chantrea_ecart_signale
            session.write({
                "chantrea_ecart_valeur": natif, "chantrea_ecart_absolu": abs(natif),
                "chantrea_ecart_signale": session.chantrea_comptage_fait or bool(seuil and abs(natif) > seuil)})
            if session.chantrea_comptage_fait:
                session.message_post(body=Markup("<p>%s</p>") % self.env._(
                    "The count in dollars and riels does not match the total counted (difference %s).", natif))

    def _chantrea_signaler_ecart(self, notes):
        """Écart de caisse au-delà du seuil : noté sur la session (les pharmacies préviennent aussi
        le pharmacien responsable)."""
        self.ensure_one()
        texte = self.env._(
            "Cash difference of %(value)s: %(usd)s in dollars, %(khr)s riels. Reason: %(reason)s",
            value=self.chantrea_ecart_valeur, usd=self.chantrea_ecart_usd, khr=self.chantrea_ecart_khr,
            reason=notes or "-")
        self.message_post(body=Markup("<p>%s</p>") % texte)
        _logger.info("Session %s : écart de caisse %.2f (%.2f $, %d ៛).", self.name, self.chantrea_ecart_valeur,
                     self.chantrea_ecart_usd, self.chantrea_ecart_khr)
