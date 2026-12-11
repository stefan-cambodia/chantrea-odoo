"""Médicaments réservés à la présence d'un pharmacien pointé (D104) : contrôle du serveur à la réception d'une vente."""
import hmac

from odoo import api, fields, models

from odoo.addons.chantrea_pharmacie_pos.models.ecart import ajouter_ecart

from .hr_employee import jeton_sans_pharmacien

# Classes de délivrance qui demandent un pharmacien dans la pharmacie (chantrea_pharmacie, DELIVRANCES).
DELIVRANCES_PHARMACIEN = ("conseil", "ordonnance", "stupefiant")


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_sans_pharmacien_employe_id = fields.Many2one(
        "hr.employee", string="Allowed without a pharmacist by", readonly=True, copy=False, index="btree_not_null",
        help="Pharmacies manager who allowed, with their validation code, this sale of medicines that need a "
             "pharmacist while none was checked in.")
    chantrea_sans_pharmacien_motif = fields.Char(string="Reason (no pharmacist)", readonly=True, copy=False)
    # Envoyés par la caisse, jamais conservés : le manager (identifiant : il n'est souvent pas parmi les employés
    # chargés par la caisse, rattaché à la société mère) et le jeton signé par le serveur.
    chantrea_sans_pharmacien_manager = fields.Integer(string="Manager (till)", copy=False)
    chantrea_sans_pharmacien_jeton = fields.Char(string="Manager approval token", copy=False)
    chantrea_sans_pharmacien_verifie = fields.Boolean(
        string="Manager approval checked by the server", readonly=True, copy=False)

    def _chantrea_sans_pharmacien_valide(self, jeton, uuid, employe_id):
        if not (jeton and uuid and employe_id):
            return False
        return hmac.compare_digest(str(jeton), jeton_sans_pharmacien(self.env, uuid, employe_id))

    def _chantrea_manager_de_la_caisse(self, vals):
        """Identifiant du manager envoyé par la caisse → champ employé (un identifiant inconnu est ignoré)."""
        manager = vals.pop("chantrea_sans_pharmacien_manager", None)
        if manager:
            employe = self.env["hr.employee"].sudo().browse(int(manager)).exists()
            vals["chantrea_sans_pharmacien_employe_id"] = employe.id or False

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._chantrea_manager_de_la_caisse(vals)
            jeton = vals.pop("chantrea_sans_pharmacien_jeton", None)
            # Jamais pris de la saisie : « vérifié » seulement avec un jeton du serveur.
            vals["chantrea_sans_pharmacien_verifie"] = self._chantrea_sans_pharmacien_valide(
                jeton, vals.get("uuid"), vals.get("chantrea_sans_pharmacien_employe_id"))
        return super().create(vals_list)

    def write(self, vals):
        vals = dict(vals)
        self._chantrea_manager_de_la_caisse(vals)
        vals.pop("chantrea_sans_pharmacien_verifie", None)
        jeton = vals.pop("chantrea_sans_pharmacien_jeton", None)
        if jeton is None and "chantrea_sans_pharmacien_employe_id" not in vals:
            return super().write(vals)
        resultat = True
        for commande in self:
            valeurs = dict(vals)
            valeurs["chantrea_sans_pharmacien_verifie"] = commande._chantrea_sans_pharmacien_valide(
                jeton, commande.uuid, vals.get("chantrea_sans_pharmacien_employe_id",
                                               commande.chantrea_sans_pharmacien_employe_id.id))
            resultat &= super(PosOrder, commande).write(valeurs)
        return resultat

    def _chantrea_moment_presence(self):
        """Heure de la vente pour la présence : celle de la caisse si elle est dans la session, sinon la réception
        (une vente datée d'un moment où un pharmacien était là ne passe pas pour autant)."""
        maintenant = fields.Datetime.now()
        debut = self.session_id.start_at
        if self.date_order and debut and debut <= self.date_order <= maintenant:
            return self.date_order
        return maintenant

    def _chantrea_lignes_sans_pharmacien(self):
        """Lignes de médicaments qui demandent un pharmacien, vendues alors qu'aucun n'était pointé (D104) ;
        vide si un pharmacien était là."""
        self.ensure_one()
        pharmacie = self.config_id.chantrea_pharmacie_id
        lignes = self.lines.filtered(lambda l: l.qty > 0 and l.product_id.chantrea_medicament
                                     and l.product_id.chantrea_delivrance in DELIVRANCES_PHARMACIEN)
        if not (pharmacie and lignes):
            return self.lines.browse()
        if self.env["hr.employee"]._chantrea_pharmacien_present(pharmacie, self._chantrea_moment_presence()):
            return self.lines.browse()
        return lignes

    def _chantrea_utilisateurs_impliques(self):
        return super()._chantrea_utilisateurs_impliques() | self.sudo().chantrea_sans_pharmacien_employe_id.user_id

    def _chantrea_anomalies(self):
        anomalies = super()._chantrea_anomalies()
        lignes = self._chantrea_lignes_sans_pharmacien()
        if not lignes:
            return anomalies
        produits = ", ".join(lignes.product_id.mapped("display_name"))
        manager = self.chantrea_sans_pharmacien_employe_id.sudo()
        if manager and self.chantrea_sans_pharmacien_verifie and manager.chantrea_manager_pharmacies:
            ajouter_ecart(anomalies, "pharmacien", self.env._(
                "Sold without a pharmacist checked in, allowed by %(manager)s (%(reason)s): %(products)s.",
                manager=manager.name, reason=self.chantrea_sans_pharmacien_motif or "?", products=produits))
        elif manager:
            ajouter_ecart(anomalies, "pharmacien", self.env._(
                "Sold without a pharmacist checked in, allowed by %(manager)s without the server checking their "
                "validation code (offline): %(products)s.", manager=manager.name, products=produits))
        else:
            ajouter_ecart(anomalies, "pharmacien", self.env._("Sold without a pharmacist checked in: %s.", produits))
        return anomalies
