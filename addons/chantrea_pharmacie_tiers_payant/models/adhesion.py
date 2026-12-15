"""Adhésions des patients à un organisme de tiers payant (lot 17, D84) et calcul de la part du tiers (D85)."""
import logging
from datetime import date

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
MANAGERS = "chantrea_pharmacie.groupe_manager"
# Prises en charge qui comptent dans le plafond annuel : toutes, sauf celles refusées par l'organisme.
ETATS_CONSOMMES = ("a_facturer", "facture", "paye")
# Ce qui identifie la carte et sa validité : changé par une pharmacie quand une autre s'en sert, c'est signalé (R11).
CHAMPS_IDENTITE = ("partner_id", "tiers_id", "numero", "assure_principal", "date_debut", "date_fin")


class ChantreaAdhesion(models.Model):
    _name = "chantrea.adhesion"
    _description = "Third-party payer card"
    _inherit = ["mail.thread"]
    _order = "partner_id, date_fin desc"
    _rec_name = "numero"

    partner_id = fields.Many2one("res.partner", string="Patient", required=True, index=True, ondelete="cascade",
                                 tracking=True)
    tiers_id = fields.Many2one("chantrea.tiers.payant", string="Third-party payer", required=True, index=True,
                               ondelete="restrict", tracking=True)
    numero = fields.Char(string="Card number", required=True, tracking=True)
    assure_principal = fields.Char(
        string="Main member", tracking=True,
        help="For a dependant (spouse, child): name of the member whose card or contract covers them.")
    date_debut = fields.Date(string="Valid from", tracking=True)
    date_fin = fields.Date(string="Valid until", tracking=True, help="Empty: no end date.")
    plafond_annuel = fields.Float(string="Yearly limit", digits=(12, 2), tracking=True,
                                  help="Own limit of this card for the calendar year, set by a manager, never above "
                                       "the limit of the third party. 0: the limit of the third party.")
    # Photo et montants : pharmaciens seulement (audit du lot 20, T8 ; la caisse lit les cartes valides).
    photo = fields.Image(string="Photo of the card", max_width=1600, max_height=1600, groups=PHARMACIENS)
    active = fields.Boolean(default=True)
    note = fields.Char(string="Notes")
    consomme_annee = fields.Float(string="Used this year", digits=(12, 2), compute="_compute_consomme",
                                  groups=PHARMACIENS,
                                  help="Third-party part of the sales of this calendar year, refusals excluded.")
    reste_annee = fields.Float(string="Left this year", digits=(12, 2), compute="_compute_consomme",
                               groups=PHARMACIENS, help="Empty: no yearly limit.")
    signalement = fields.Char(
        string="Changed elsewhere", readonly=True,
        help="Set when a pharmacy changes the card while another pharmacy uses it: the next sale with the card is "
             "flagged for checking, then this is cleared.")

    _numero_unique = models.Constraint("UNIQUE(tiers_id, numero, partner_id)",
                                       "This card is already recorded for this patient.")

    @api.constrains("date_debut", "date_fin", "plafond_annuel")
    def _check_dates(self):
        for adhesion in self:
            if adhesion.date_debut and adhesion.date_fin and adhesion.date_fin < adhesion.date_debut:
                raise ValidationError(self.env._("The card ends before it starts."))
            if adhesion.plafond_annuel < 0:
                raise ValidationError(self.env._("The yearly limit cannot be negative."))
            plafond_tiers = adhesion.tiers_id.plafond_annuel
            if plafond_tiers and adhesion.plafond_annuel > plafond_tiers:
                raise ValidationError(self.env._("The yearly limit of a card cannot be above the limit of %(payer)s "
                                                 "(%(limit)s).", payer=adhesion.tiers_id.name, limit=plafond_tiers))

    @api.depends("partner_id", "numero", "tiers_id")
    def _compute_display_name(self):
        for adhesion in self:
            adhesion.display_name = f"{adhesion.tiers_id.name or ''} {adhesion.numero or ''}".strip()

    def _plafond(self):
        self.ensure_one()
        plafonds = [p for p in (self.plafond_annuel, self.tiers_id.plafond_annuel) if p]
        return min(plafonds) if plafonds else 0.0

    def _meme_carte(self):
        """Cartes du même patient (ou du même numéro) chez le même organisme, archivées comprises : une carte
        refaite ou doublée ne remet pas le plafond annuel à zéro (audit du lot 20, T3)."""
        self.ensure_one()
        return self.sudo().with_context(active_test=False).search([
            ("tiers_id", "=", self.tiers_id.id), "|", ("partner_id", "=", self.partner_id.id),
            ("numero", "=", self.numero)])

    def _consomme(self, annee, sauf_commande=None):
        """Part du tiers déjà prise sur l'année civile (lu sans droits : toutes les pharmacies du client)."""
        self.ensure_one()
        domaine = ["|", ("adhesion_id", "in", self._meme_carte().ids),
                   "&", ("tiers_id", "=", self.tiers_id.id), ("numero", "=", self.numero),
                   ("state", "in", ETATS_CONSOMMES), ("date", ">=", date(annee, 1, 1)), ("date", "<=", date(annee, 12, 31))]
        if sauf_commande:
            domaine.append(("order_id", "!=", sauf_commande.id))
        return sum(self.env["chantrea.prise.en.charge"].sudo().search(domaine).mapped("montant_tiers"))

    @api.depends_context("uid")
    def _compute_consomme(self):
        annee = fields.Date.context_today(self).year
        for adhesion in self:
            consomme = adhesion._consomme(annee) if adhesion.id else 0.0
            plafond = adhesion._plafond()
            adhesion.consomme_annee = consomme
            adhesion.reste_annee = max(plafond - consomme, 0.0) if plafond else 0.0

    def _reste_pour_caisse(self, annee):
        """Reste du plafond annuel gardé par la caisse pour une coupure (lot 37, D157) : jamais affiché au caissier,
        None sans plafond."""
        self.ensure_one()
        plafond = self._plafond()
        return round(max(plafond - self._consomme(annee), 0.0), 2) if plafond else None

    def _valide_le(self, jour):
        self.ensure_one()
        return (self.active and self.tiers_id.active and (not self.date_debut or self.date_debut <= jour)
                and (not self.date_fin or jour <= self.date_fin))

    # Les cartes sont saisies par un pharmacien (D84) ; la caisse les lit.
    def _verifier_pharmacien(self):
        if not (self.env.su or self.env.user.has_group(PHARMACIENS)):
            raise AccessError(self.env._("Only a pharmacist can record a third-party payer card."))

    def _verifier_plafond(self, vals):
        if "plafond_annuel" in vals and not (self.env.su or self.env.user.has_group(MANAGERS)) \
                and any(vals["plafond_annuel"] != adhesion.plafond_annuel for adhesion in self or [self]):
            raise AccessError(self.env._("Only a pharmacies manager can set the own yearly limit of a card."))

    @api.model_create_multi
    def create(self, vals_list):
        self._verifier_pharmacien()
        for vals in vals_list:
            if vals.get("plafond_annuel"):
                self.browse()._verifier_plafond(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._verifier_pharmacien()
        self._verifier_plafond(vals)
        refuser_champs_serveur(self, vals, ("signalement",))
        changees = self.browse()
        if not self.env.su and not set(CHAMPS_IDENTITE).isdisjoint(vals):
            changees = self.filtered(lambda a: any(a._differe(c, vals[c]) for c in CHAMPS_IDENTITE if c in vals))
        resultat = super().write(vals)
        if changees:
            changees._signaler_changement(sorted(c for c in CHAMPS_IDENTITE if c in vals))
        return resultat

    def _differe(self, champ, valeur):
        actuelle = self[champ]
        if isinstance(actuelle, models.BaseModel):
            return actuelle.id != (valeur or False)
        if self._fields[champ].type == "date":
            return actuelle != fields.Date.to_date(valeur)
        return (actuelle or False) != (valeur or False)

    def _signaler_changement(self, champs):
        """R11 (audit du lot 20) : la carte est celle du patient, commune aux pharmacies ; changée par un pharmacien
        quand une autre pharmacie s'en sert, les managers de cette pharmacie sont prévenus et la prochaine vente avec
        la carte est à vérifier."""
        mes_pharmacies = self.env["chantrea.pharmacie"].sudo().search(
            [("company_id", "in", self.env.user.company_ids.ids)])
        managers = self.env.ref(MANAGERS).sudo().all_user_ids.filtered(lambda u: u.active and not u.share)
        for adhesion in self.sudo():
            autres = self.env["chantrea.prise.en.charge"].sudo().search(
                [("adhesion_id", "in", adhesion._meme_carte().ids)]).pharmacie_id - mes_pharmacies
            if not autres:
                continue
            libelles = ", ".join(adhesion._fields[c].get_description(self.env)["string"] for c in champs)
            adhesion.signalement = self.env._(
                "Card %(card)s changed (%(fields)s) by %(user)s on %(date)s, while %(pharmacies)s use it.",
                card=adhesion.numero, fields=libelles, user=self.env.user.name,
                date=fields.Date.context_today(self), pharmacies=", ".join(autres.mapped("name")))
            adhesion.message_post(body=adhesion.signalement)
            for pharmacie in autres:
                for manager in managers.filtered(lambda u: pharmacie.company_id in u.company_ids):
                    langue = self.with_context(lang=manager.lang or self.env.lang)
                    pharmacie.activity_schedule(
                        "mail.mail_activity_data_todo", user_id=manager.id,
                        summary=langue.env._("Third-party card changed by another pharmacy"),
                        note=Markup("%s<p>%s</p>") % (adhesion._get_html_link(), adhesion.signalement))
            _logger.info("Carte %s changée par %s alors que %s s'en servent.", adhesion.numero, self.env.user.login,
                         ", ".join(autres.mapped("name")))

    def unlink(self):
        # Une carte qui a servi s'archive : supprimée, ses ventes perdraient leur carte (plafond remis à zéro).
        if not self.env.su and self.env["chantrea.prise.en.charge"].sudo().search_count(
                [("adhesion_id", "in", self.ids)], limit=1):
            raise UserError(self.env._("This card was used for sales: archive it instead of deleting it."))
        return super().unlink()

    # ------------------------------------------------------------------
    # Part du tiers (D85)
    # ------------------------------------------------------------------
    def _calculer_part(self, lignes, jour, devise, sauf_commande=None):
        """Part du tiers d'une vente. « lignes » : [(produit, montant TTC, délivrée sur ordonnance)].
        Rend {"montant", "base", "taux", "motifs": [phrases], "reste": reste du plafond annuel ou None}."""
        self.ensure_one()
        tiers = self.tiers_id
        motifs = []
        if not self._valide_le(jour):
            return {"montant": 0.0, "base": 0.0, "taux": tiers.taux, "reste": None,
                    "motifs": [self.env._("Card %(card)s of %(payer)s is not valid on %(date)s.", card=self.numero,
                                          payer=tiers.name, date=jour)]}
        base = sum(montant for produit, montant, ordonnance in lignes
                   if montant > 0 and tiers._ligne_couverte(produit, ordonnance))
        montant = base * tiers.taux / 100.0
        if tiers.plafond_vente and montant > tiers.plafond_vente:
            montant = tiers.plafond_vente
            motifs.append(self.env._("Limit per sale: %s.", tiers.plafond_vente))
        reste = None
        plafond = self._plafond()
        if plafond:
            reste = max(plafond - self._consomme(jour.year, sauf_commande), 0.0)
            if montant > reste:
                montant = reste
                motifs.append(self.env._("Yearly limit reached: %s left.", round(reste, 2)))
        return {"montant": devise.round(montant), "base": devise.round(base), "taux": tiers.taux,
                "reste": reste, "motifs": motifs}

    def chantrea_part_tiers(self, lignes, config_id):
        """Appelé par la caisse, avant le paiement : part du tiers de la vente en cours.
        « lignes » : [{"product_id", "montant" (TTC), "ordonnance" (bool)}]."""
        self.ensure_one()
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users can compute a third-party part."))
        self.check_access("read")
        config = self.env["pos.config"].browse(int(config_id)).exists()
        config.check_access("read")
        produits = self.env["product.product"].browse(
            [int(l["product_id"]) for l in lignes if l.get("product_id")]).exists()
        par_id = {p.id: p for p in produits}
        donnees = [(par_id[int(l["product_id"])], float(l.get("montant") or 0.0), bool(l.get("ordonnance")))
                   for l in lignes if int(l.get("product_id") or 0) in par_id]
        jour = fields.Date.context_today(self)
        resultat = self.sudo()._calculer_part(donnees, jour, config.currency_id)
        # Le reste du plafond annuel (dépenses de santé du patient) n'est pas renvoyé à la caisse (T8).
        return {"montant": resultat["montant"], "taux": resultat["taux"], "motifs": resultat["motifs"]}


class ResPartner(models.Model):
    _inherit = "res.partner"

    chantrea_adhesion_ids = fields.One2many("chantrea.adhesion", "partner_id", string="Third-party payer cards")
    chantrea_adhesions_pos = fields.Json(
        string="Cards (till)", compute="_compute_chantrea_adhesions_pos", groups="point_of_sale.group_pos_user",
        help="Valid cards of the patient, for the till.")

    @api.depends("chantrea_adhesion_ids.numero", "chantrea_adhesion_ids.date_fin", "chantrea_adhesion_ids.active")
    def _compute_chantrea_adhesions_pos(self):
        jour = fields.Date.context_today(self)
        for patient in self:
            cartes = patient.sudo().chantrea_adhesion_ids.filtered(lambda a: a._valide_le(jour))
            # « reste » : plafond annuel restant, pour la caisse hors ligne seulement (D157, S61 affaibli, accepté).
            patient.chantrea_adhesions_pos = [{
                "id": a.id, "tiers_id": a.tiers_id.id, "tiers": a.tiers_id.name, "numero": a.numero,
                "fin": fields.Date.to_string(a.date_fin) if a.date_fin else False,
                "reste": a._reste_pour_caisse(jour.year)} for a in cartes] or False

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_adhesions_pos"]
