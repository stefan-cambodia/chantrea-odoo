"""Cartes de fidélité modifiées par les managers seulement (lot 33, R17, choix de l'utilisateur : R7 revu).

pos_loyalty donne aux utilisateurs de la caisse l'écriture des cartes, de leur historique et de l'assistant « Update
balance » : un caissier se créditait des points à la main (ou à un ami), ou réécrivait l'historique qui en garde la
trace. Hors de la vente (``confirm_coupon_programs``, dont les points sont plafonnés par le serveur), seuls un manager
des pharmacies ou le serveur changent les points, le titulaire ou le programme d'une carte ; chaque changement de
points par un manager est noté dans l'historique de la carte, avec son auteur."""
from contextvars import ContextVar

from odoo import api, models
from odoo.exceptions import AccessError

MANAGERS = "chantrea_pharmacie.groupe_manager"
# Posée par le serveur pendant la confirmation des points d'une vente ; jamais par le client (pas le contexte).
POINTS_DE_LA_VENTE = ContextVar("chantrea_points_de_la_vente", default=False)
ASSISTANT_SOLDE = ContextVar("chantrea_assistant_solde", default=False)
CHAMPS_CARTE = ("points", "partner_id", "program_id", "code", "expiration_date", "active")


def _verifier(env):
    if not (env.su or POINTS_DE_LA_VENTE.get() or env.user.has_group(MANAGERS)):
        raise AccessError(env._("Only a pharmacies manager changes the points of a loyalty card by hand."))


class LoyaltyCard(models.Model):
    _inherit = "loyalty.card"

    @api.model_create_multi
    def create(self, vals_list):
        # Une carte créée avec des points par un caissier vaut une modification à la main ; la caisse crée les cartes
        # de ses clients sans points (puis la vente les crédite) ou par le serveur.
        if any(vals.get("points") for vals in vals_list):
            _verifier(self.env)
        return super().create(vals_list)

    def write(self, vals):
        if not set(vals) & set(CHAMPS_CARTE):
            return super().write(vals)
        _verifier(self.env)
        noter = "points" in vals and not (self.env.su or POINTS_DE_LA_VENTE.get() or ASSISTANT_SOLDE.get())
        avant = {carte.id: carte.points for carte in self} if noter else {}
        resultat = super().write(vals)
        lignes = []
        for carte in self.filtered(lambda c: c.id in avant and c.points != avant[c.id]):
            ecart = carte.points - avant[carte.id]
            lignes.append({"card_id": carte.id, "issued": max(ecart, 0.0), "used": max(-ecart, 0.0),
                           "description": self.env._("Changed by hand by %s", self.env.user.name)})
        if lignes:
            self.env["loyalty.history"].sudo().create(lignes)
        return resultat


class LoyaltyHistory(models.Model):
    _inherit = "loyalty.history"

    @api.model_create_multi
    def create(self, vals_list):
        _verifier(self.env)
        return super().create(vals_list)

    def write(self, vals):
        _verifier(self.env)
        return super().write(vals)

    def unlink(self):
        _verifier(self.env)
        return super().unlink()


class LoyaltyCardUpdateBalance(models.TransientModel):
    _inherit = "loyalty.card.update.balance"

    def action_update_card_point(self):
        _verifier(self.env)
        jeton = ASSISTANT_SOLDE.set(True)  # l'assistant note lui-même la ligne d'historique (motif saisi)
        try:
            return super().action_update_card_point()
        finally:
            ASSISTANT_SOLDE.reset(jeton)
