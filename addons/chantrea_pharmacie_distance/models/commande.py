"""Commandes à distance des pharmacies (lot 19, D95 à D100).

Une commande naît d'une conversation Telegram ou d'une saisie du personnel. Elle est préparée à la caisse (tous les
contrôles du comptoir), puis « prête » : la préparation (lignes, lots, prix) est enregistrée ici et le ticket vidé,
car un ticket en brouillon bloquerait la clôture de la session. Le patient reçoit le montant et un QR KHQR ; la
tâche de chaque minute demande à Bakong s'il a payé. À la remise, la caisse recharge la préparation en ticket et
l'encaisse (en reprenant le paiement KHQR vérifié).
"""
import base64
import logging
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models, modules
from odoo.exceptions import AccessError, UserError, ValidationError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur, verifier_pharmacie_accessible

from .client_telegram import ClientTelegram, ErreurTelegram

_logger = logging.getLogger(__name__)

ETATS = [
    ("nouvelle", "New"),
    ("preparation", "Being prepared"),
    ("prete", "Ready"),
    ("en_route", "Out for delivery"),
    ("remise", "Handed over"),
    ("annulee", "Cancelled"),
]
MODES = [("retrait", "Pick-up"), ("livraison", "Delivery by the pharmacy"), ("coursier", "Courier service")]
OUVERTES = ("nouvelle", "preparation", "prete", "en_route")
MAX_OUVERTES = 5  # commandes ouvertes par patient (D96)
# Écrits par les étapes, la caisse, le bot et les tâches seulement (audit du lot 20, D1 et D2) : une ordonnance
# « vérifiée » ou un paiement « reçu » écrits à la main, une conversation Telegram d'un autre patient rattachée…
CHAMPS_SERVEUR = ("name", "state", "canal", "conversation_id", "ordonnance_verifiee", "ordonnance_verifiee_par",
                  "ligne_ids", "prepare_par", "prete_le", "montant_lignes", "khqr_methode_id", "khqr_md5",
                  "khqr_montant", "khqr_image", "paye", "paye_le", "paiement_verifie", "pos_order_id", "remise_le",
                  "relance_le", "annulation_proposee", "motif_annulation")
# Fixés une fois la commande en préparation (pharmacie, patient) ou prête (remise, zone, frais : le montant demandé
# au patient ne bouge plus).
FIGES_PREPARATION = ("pharmacie_id", "partner_id")
FIGES_PRETE = ("mode_remise", "zone_id", "frais")
# Posologie d'une ligne préparée : seules ces valeurs sont recopiées sur le ticket à la remise (D6).
CHAMPS_POSOLOGIE = ("chantrea_poso_quantite", "chantrea_poso_unite", "chantrea_poso_matin", "chantrea_poso_midi",
                    "chantrea_poso_soir", "chantrea_poso_coucher", "chantrea_poso_repas", "chantrea_poso_duree",
                    "chantrea_poso_note")


def posologie_sure(valeurs):
    """Garde les clés de posologie et des valeurs simples (jamais un prix ni un autre champ de la ligne)."""
    if not isinstance(valeurs, dict):
        return False
    propre = {cle: (valeur[:500] if isinstance(valeur, str) else valeur) for cle, valeur in valeurs.items()
              if cle in CHAMPS_POSOLOGIE and (valeur is None or isinstance(valeur, (str, int, float, bool)))}
    return propre or False


def textes(env):
    """Messages au patient, dans la langue de `env` (khmer ou anglais, D96)."""
    _ = env._
    return {
        "recue": _("We have received your order %(name)s. A pharmacist will prepare it."),
        "preparation": _("Your order %(name)s is being prepared."),
        "a_payer": _("Your order %(name)s is ready: %(lines)s\nTotal: %(amount)s.\nPay with the KHQR code below "
                     "(any Cambodian banking app), or at %(handover)s."),
        "a_payer_sans_qr": _("Your order %(name)s is ready: %(lines)s\nTotal: %(amount)s, to pay at %(handover)s."),
        "payee_retrait": _("Payment received for %(name)s, thank you. Your order is waiting for you at %(pharmacy)s."),
        "payee_livraison": _("Payment received for %(name)s, thank you. We will deliver it soon."),
        "en_route": _("Your order %(name)s is on its way."),
        "remise": _("Order %(name)s handed over. Get well soon!"),
        "annulee": _("Your order %(name)s has been cancelled. %(reason)s"),
        "relance": _("Your order %(name)s is still waiting for you at %(pharmacy)s."),
        "ordonnance": _("Please show the original prescription when you receive the medicines."),
        "remise_retrait": _("the pharmacy (pick-up)"),
        "remise_livraison": _("delivery"),
    }


class ChantreaCommandeDistance(models.Model):
    _name = "chantrea.commande.distance"
    _description = "Remote order"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "create_date desc, id desc"

    name = fields.Char(string="Number", readonly=True, copy=False, default="/")
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, tracking=True, index=True,
                                   check_company=True)
    company_id = fields.Many2one("res.company", related="pharmacie_id.company_id", store=True, index=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    partner_id = fields.Many2one("res.partner", string="Patient", required=True, tracking=True, index=True)
    telephone = fields.Char(string="Phone", related="partner_id.phone", readonly=False)
    canal = fields.Selection([("telegram", "Telegram"), ("saisie", "Entered by the staff")], string="Channel",
                             required=True, default="saisie", readonly=True)
    conversation_id = fields.Many2one("chantrea.telegram.conversation", string="Telegram conversation",
                                      readonly=True, index="btree_not_null")
    demande = fields.Text(string="Request", help="What the patient asks for, in their words.")
    piece_ids = fields.Many2many("ir.attachment", string="Photos and documents",
                                 help="Prescription photos and other documents sent by the patient.")
    nb_pieces = fields.Integer(compute="_compute_nb_pieces", string="Documents")
    state = fields.Selection(ETATS, string="Status", default="nouvelle", required=True, tracking=True, index=True,
                             readonly=True)
    mode_remise = fields.Selection(MODES, string="Handover", required=True, default="retrait", tracking=True)
    zone_id = fields.Many2one("chantrea.distance.zone", string="Delivery zone",
                              domain="[('pharmacie_id', '=', pharmacie_id)]")
    adresse = fields.Text(string="Delivery address")
    frais = fields.Monetary(string="Delivery fee", compute="_compute_frais", store=True, readonly=False)
    coursier_reference = fields.Char(string="Courier booking", help="Service and booking number (Grab, Nham24…).")
    livreur_id = fields.Many2one("hr.employee", string="Delivered by", check_company=True)
    # Ordonnance vérifiée par un pharmacien sur la photo (règle « photo vérifiée », D98).
    ordonnance_verifiee = fields.Boolean(string="Prescription checked", readonly=True, tracking=True, copy=False)
    ordonnance_verifiee_par = fields.Many2one("res.users", string="Prescription checked by", readonly=True,
                                              copy=False, tracking=True)
    # Préparation enregistrée par la caisse (D97).
    ligne_ids = fields.One2many("chantrea.commande.distance.ligne", "commande_id", string="Prepared lines",
                                readonly=True)
    prepare_par = fields.Many2one("res.users", string="Prepared by", readonly=True, copy=False)
    prete_le = fields.Datetime(string="Ready on", readonly=True, copy=False)
    montant_lignes = fields.Monetary(string="Medicines", readonly=True, copy=False)
    montant = fields.Monetary(string="Total", compute="_compute_montant", store=True)
    # Paiement KHQR envoyé au patient (D99).
    khqr_methode_id = fields.Many2one("pos.payment.method", string="KHQR payment method", readonly=True, copy=False)
    khqr_md5 = fields.Char(string="KHQR fingerprint", readonly=True, copy=False, index="btree_not_null")
    khqr_montant = fields.Monetary(string="KHQR amount", readonly=True, copy=False)
    khqr_image = fields.Binary(string="KHQR code", readonly=True, copy=False, attachment=True)
    paye = fields.Boolean(string="Paid by KHQR", readonly=True, copy=False, tracking=True)
    paye_le = fields.Datetime(string="Paid on", readonly=True, copy=False)
    paiement_verifie = fields.Boolean(string="Checked by Bakong", readonly=True, copy=False,
                                      help="Unchecked: payment confirmed by the staff from the banking app "
                                           "(checked again at night).")
    pos_order_id = fields.Many2one("pos.order", string="Sale", readonly=True, copy=False)
    remise_le = fields.Datetime(string="Handed over on", readonly=True, copy=False)
    relance_le = fields.Datetime(string="Reminder sent on", readonly=True, copy=False)
    annulation_proposee = fields.Boolean(string="Cancellation proposed", readonly=True, copy=False)
    motif_annulation = fields.Char(string="Cancellation reason", readonly=True, copy=False)

    @api.depends("piece_ids")
    def _compute_nb_pieces(self):
        for commande in self:
            commande.nb_pieces = len(commande.piece_ids)

    @api.depends("mode_remise", "zone_id")
    def _compute_frais(self):
        for commande in self:
            if commande.mode_remise == "livraison":
                commande.frais = commande.zone_id.frais
            elif commande.mode_remise == "retrait":
                commande.frais = 0.0

    @api.depends("montant_lignes", "frais", "mode_remise")
    def _compute_montant(self):
        for commande in self:
            commande.montant = commande.montant_lignes + (commande.frais if commande.mode_remise != "retrait" else 0)

    @api.constrains("mode_remise", "pharmacie_id")
    def _check_mode_remise(self):
        for commande in self:
            if commande.mode_remise not in commande.company_id._chantrea_distance_modes():
                raise ValidationError(self.env._("This handover is not offered: see Pharmacies › Settings › "
                                                 "Remote orders."))

    @api.constrains("zone_id", "pharmacie_id")
    def _check_zone(self):
        for commande in self:
            if commande.zone_id and commande.zone_id.pharmacie_id != commande.pharmacie_id:
                raise ValidationError(self.env._("The delivery zone %s belongs to another pharmacy.",
                                                 commande.zone_id.name))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
            verifier_pharmacie_accessible(self, vals)
            if vals.get("name", "/") == "/":
                vals["name"] = self.env["ir.sequence"].sudo().next_by_code("chantrea.commande.distance") or "/"
        commandes = super().create(vals_list)
        for commande in commandes:
            ouvertes = self.sudo().search_count([("partner_id", "=", commande.partner_id.id),
                                                 ("state", "in", OUVERTES)])
            if ouvertes > MAX_OUVERTES:
                raise UserError(self.env._("%(patient)s already has %(count)s remote orders under way.",
                                           patient=commande.partner_id.name, count=MAX_OUVERTES))
            commande._rattacher_pieces()
        return commandes

    def write(self, vals):
        refuser_champs_serveur(self, vals, CHAMPS_SERVEUR)
        verifier_pharmacie_accessible(self, vals)
        if not self.env.su:
            for commande in self:
                figes = (FIGES_PREPARATION if commande.state != "nouvelle" else ()) + \
                    (FIGES_PRETE if commande.state not in ("nouvelle", "preparation") else ())
                if any(champ in vals and commande._fields[champ].convert_to_write(commande[champ], commande)
                       != vals[champ] for champ in figes):
                    raise UserError(self.env._("%s is already prepared: pharmacy, patient, handover and delivery "
                                               "fee can no longer change.", commande.name))
        resultat = super().write(vals)
        if "piece_ids" in vals:
            for commande in self:
                commande._rattacher_pieces()
        return resultat

    def _rattacher_pieces(self):
        """Pièces de la commande : celles qu'elle a déjà, ou des pièces nouvelles déposées pour elle (envoi d'une
        photo depuis l'écran, bot). Une pièce d'un autre document (ordonnance d'une délivrance, autre commande…) n'est
        jamais détachée de son enregistrement (audit du lot 20, D7)."""
        self.ensure_one()
        for piece in self.piece_ids.sudo():
            if piece.res_model == self._name and piece.res_id == self.id:
                continue
            if piece.res_model in (False, self._name) and not piece.res_id \
                    and (self.env.su or piece.create_uid.id == self.env.uid):
                piece.write({"res_model": self._name, "res_id": self.id})
                continue
            raise AccessError(self.env._("%(file)s belongs to another document: upload the file again on %(name)s.",
                                         file=piece.name, name=self.name))

    # ------------------------------------------------------------------
    # Messages au patient
    # ------------------------------------------------------------------
    def _langue(self):
        self.ensure_one()
        return self.conversation_id.langue or self.partner_id.lang or "km_KH"

    def _textes(self):
        return textes(self.with_context(lang=self._langue()).env)

    def _envoyer_patient(self, texte, image=None):
        """Envoyé par Telegram si la commande en vient ; toujours noté sur la commande (le personnel prévient
        lui-même un patient sans Telegram)."""
        self.ensure_one()
        envoye = False
        chat = self.conversation_id.sudo().chat_id
        client = ClientTelegram(self.env)
        if chat and client.actif:
            try:
                if image:
                    client.envoyer_image(chat, image, texte)
                else:
                    client.envoyer(chat, texte)
                envoye = True
            except ErreurTelegram as erreur:
                _logger.warning("Message Telegram de %s non envoyé : %s", self.name, erreur)
        entete = (self.env._("Sent to the patient by Telegram") if envoye
                  else self.env._("To tell the patient (phone, message)"))
        self.message_post(body=Markup("<p><b>%s</b></p><p>%s</p>") % (entete, texte),
                          message_type="comment", subtype_xmlid="mail.mt_note")
        return envoye

    def _texte_lignes(self):
        lignes = [f"\n- {l.product_id.display_name} × {l.quantite:g}" for l in self.ligne_ids]
        if self.mode_remise != "retrait" and self.frais:
            lignes.append(f"\n- {self.with_context(lang=self._langue()).env._('Delivery fee')}: "
                          f"{self._format(self.frais)}")
        return "".join(lignes)

    def _format(self, montant):
        return f"{self.currency_id.symbol}{montant:,.2f}" if self.currency_id.position == "before" \
            else f"{montant:,.2f} {self.currency_id.symbol}"

    # ------------------------------------------------------------------
    # Étapes
    # ------------------------------------------------------------------
    def _verifier_etat(self, *etats):
        for commande in self:
            if commande.state not in etats:
                raise UserError(self.env._("Remote order %(name)s is %(state)s: this step is not possible.",
                                           name=commande.name,
                                           state=dict(commande._fields["state"]._description_selection(
                                               self.env))[commande.state]))

    def action_preparer(self):
        self._verifier_etat("nouvelle", "preparation", "prete")
        for commande in self:
            if commande.paye:
                raise UserError(self.env._("%s is already paid: it cannot be prepared again.", commande.name))
            if commande.state == "nouvelle":
                commande._envoyer_patient(commande._textes()["preparation"] % {"name": commande.name})
            commande.sudo().write({"state": "preparation", "prepare_par": self.env.uid})
        return True

    def action_verifier_ordonnance(self):
        """Un pharmacien a regardé la photo de l'ordonnance (D98)."""
        if not self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien"):
            raise AccessError(self.env._("Only a pharmacist can check a prescription."))
        for commande in self:
            if not commande.piece_ids:
                raise UserError(self.env._("%s has no prescription photo.", commande.name))
            commande.check_access("write")
            commande.sudo().write({"ordonnance_verifiee": True, "ordonnance_verifiee_par": self.env.uid})
        return True

    def _regle_ordonnance(self, produits):
        """Règle des médicaments sous ordonnance commandés à distance (D98) : liste des refus."""
        self.ensure_one()
        regle = self.company_id.sudo().root_id.chantrea_distance_regle
        refus = []
        for produit in produits:
            classe = produit.product_tmpl_id.chantrea_delivrance
            if regle == "aucune" and classe in ("ordonnance", "stupefiant"):
                refus.append(self.env._("%s needs a prescription: not sold remotely.", produit.display_name))
            elif regle == "photo" and classe == "stupefiant":
                refus.append(self.env._("%s is a narcotic: never sold remotely, the patient must come in person.",
                                        produit.display_name))
            elif regle == "photo" and classe == "ordonnance" and not self.ordonnance_verifiee:
                refus.append(self.env._("%s needs a prescription: a pharmacist must first check the prescription "
                                        "photo of this order.", produit.display_name))
        return refus

    def chantrea_caisse_prete(self, lignes, config_id=False):
        """« Prête » à la caisse (D97) : lignes [{product_id, qty, price_unit, discount, lot, alertes,
        posologie}] revérifiées et enregistrées, montant calculé par le serveur, puis paiement demandé (D99)."""
        self.ensure_one()
        self.check_access("write")
        self._verifier_etat("preparation", "prete")
        if self.paye:
            raise UserError(self.env._("%s is already paid: it cannot be prepared again.", self.name))
        if not lignes:
            raise UserError(self.env._("The ticket is empty: add the medicines of the order first."))
        Produit = self.env["product.product"]
        valeurs, produits = [], Produit
        for ligne in lignes:
            produit = Produit.browse(int(ligne.get("product_id") or 0)).exists()
            quantite = float(ligne.get("qty") or 0)
            if not produit or quantite <= 0 or produit == self.env.ref(
                    "chantrea_pharmacie_distance.produit_frais_livraison"):
                continue
            produits |= produit
            valeurs.append({
                "product_id": produit.id, "quantite": quantite,
                "prix_unitaire": max(float(ligne.get("price_unit") or 0), 0.0),
                "remise": min(max(float(ligne.get("discount") or 0), 0.0), 100.0),
                "lot_nom": (ligne.get("lot") or "")[:64] or False,
                "alertes": (ligne.get("alertes") or "")[:2000] or False,
                "posologie": posologie_sure(ligne.get("posologie")),
            })
        if not valeurs:
            raise UserError(self.env._("The ticket is empty: add the medicines of the order first."))
        refus = self._regle_ordonnance(produits)
        if refus:
            raise UserError("\n".join(refus))
        moi = self.env.uid
        commande = self.sudo()
        commande.ligne_ids.unlink()
        commande.write({"ligne_ids": [(0, 0, v) for v in valeurs]})
        commande.write({"state": "prete", "prete_le": fields.Datetime.now(), "prepare_par": moi,
                        "montant_lignes": sum(commande.ligne_ids.mapped("sous_total")), "relance_le": False,
                        "annulation_proposee": False})
        commande._mettre_de_cote()
        config = self.env["pos.config"].browse(int(config_id or 0)).exists()
        self.sudo()._demander_paiement(config)
        return self._chantrea_pour_caisse()

    def _mettre_de_cote(self):
        """Lots de la préparation mis de côté jusqu'à la vente ou l'annulation (lot 34, D150) : la caisse ne les
        propose plus aux autres ventes, le stock disponible les déduit.

        Jamais plus que le stock du lot dans la pharmacie, moins ce qui est déjà mis de côté pour d'autres commandes :
        une quantité sans limite retirait le lot de toutes les caisses, du risque de péremption et de l'équilibrage,
        et rendait la couverture négative (audit du lot 36, S119)."""
        self.ensure_one()
        Lot = self.env["stock.lot"].sudo()
        Reserve = self.env["chantrea.stock.reserve"]
        stock = self.pharmacie_id.sudo().warehouse_id.lot_stock_id
        disponible = {}
        lignes = []
        for ligne in self.sudo().ligne_ids:
            lot = Lot.search([("product_id", "=", ligne.product_id.id), ("name", "=", ligne.lot_nom),
                              ("company_id", "in", [False, self.company_id.id])], limit=1) if ligne.lot_nom else Lot
            if not lot or not stock:
                continue  # sans lot, rien n'est déduit (la caisse propose des lots)
            if lot not in disponible:
                en_stock = sum(self.env["stock.quant"].sudo().search(
                    [("lot_id", "=", lot.id), ("location_id", "child_of", stock.id)]).mapped("quantity"))
                ailleurs = Reserve._quantites(self.pharmacie_id, lot, sauf=(self._name, self.id)).get(
                    (self.pharmacie_id.id, lot.id), 0.0)
                disponible[lot] = max(en_stock - ailleurs, 0.0)
            quantite = min(ligne.quantite, disponible[lot])
            disponible[lot] -= quantite
            lignes.append((ligne.product_id, lot, quantite))
        Reserve._reserver(self, self.pharmacie_id, lignes)

    def unlink(self):
        # Stock mis de côté d'une commande supprimée : remis en vente (audit du lot 36, S120).
        self.env["chantrea.stock.reserve"]._liberer(self)
        return super().unlink()

    def _methode_khqr(self, config=None):
        """Moyen « KHQR en dollars » de la pharmacie (sur la caisse donnée si possible)."""
        methodes = self.pharmacie_id.sudo().chantrea_khqr_methode_ids.filtered(lambda m: not m.chantrea_khqr_riels)
        if config:
            methodes = methodes.filtered(lambda m: m in config.payment_method_ids) or methodes
        return methodes[:1]

    def _demander_paiement(self, config=None):
        """Montant et QR KHQR envoyés au patient (D99) ; sans KHQR configuré, paiement à la remise."""
        self.ensure_one()
        t = self._textes()
        valeurs = {"name": self.name, "lines": self._texte_lignes(), "amount": self._format(self.montant),
                   "handover": t["remise_retrait"] if self.mode_remise == "retrait" else t["remise_livraison"]}
        methode = self._methode_khqr(config)
        image = None
        if methode and self.montant > 0:
            try:
                khqr = methode.chantrea_qr_khqr(self.montant, self.name, self.currency_id.id, self.partner_id.id)
                image = base64.b64decode(khqr["qr"].split(",", 1)[1])
                self.write({"khqr_methode_id": methode.id, "khqr_md5": khqr["md5"], "khqr_montant": self.montant,
                            "khqr_image": base64.b64encode(image)})
            except UserError as erreur:
                _logger.warning("QR KHQR de %s impossible : %s", self.name, erreur)
                image = None
        if not image:
            self.write({"khqr_methode_id": False, "khqr_md5": False, "khqr_montant": 0, "khqr_image": False})
        texte = (t["a_payer"] if image else t["a_payer_sans_qr"]) % valeurs
        if any(l.product_id.product_tmpl_id.chantrea_delivrance in ("ordonnance", "stupefiant")
               for l in self.ligne_ids):
            texte += "\n" + t["ordonnance"]
        self._envoyer_patient(texte, image)

    def _noter_paiement(self, verifie, hash_bakong=False):
        self.ensure_one()
        self.sudo().write({"paye": True, "paye_le": fields.Datetime.now(), "paiement_verifie": verifie})
        t = self._textes()
        cle = "payee_retrait" if self.mode_remise == "retrait" else "payee_livraison"
        self._envoyer_patient(t[cle] % {"name": self.name, "pharmacy": self.pharmacie_id.name})
        if hash_bakong:
            self.message_post(body=self.env._("KHQR payment checked by Bakong (%s).", hash_bakong))

    def action_confirmer_paiement(self):
        """Sans jeton Bakong : le personnel a vu le paiement dans l'application bancaire (revérifié la nuit
        quand la vente est encaissée, D60)."""
        if not self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien"):
            raise AccessError(self.env._("Only a pharmacist can confirm a payment."))
        for commande in self:
            commande._verifier_etat("prete", "en_route")
            if not commande.khqr_md5 or commande.paye:
                raise UserError(self.env._("%s has no KHQR payment waiting.", commande.name))
            commande._noter_paiement(False)
        return True

    def action_en_route(self):
        """Départ du livreur ou du coursier ; non payée, elle sera encaissée à son retour (D100)."""
        self._verifier_etat("prete")
        for commande in self:
            if commande.mode_remise == "retrait":
                raise UserError(self.env._("%s is a pick-up order.", commande.name))
            commande.sudo().state = "en_route"
            commande._envoyer_patient(commande._textes()["en_route"] % {"name": commande.name})
        return True

    def action_livree(self):
        """Livraison payée (ticket déjà encaissé au départ) : remise confirmée."""
        self._verifier_etat("en_route")
        for commande in self:
            if not commande.pos_order_id:
                raise UserError(self.env._("%s is not paid yet: cash it at the till when the driver comes back.",
                                           commande.name))
            commande._remettre()
        return True

    def _remettre(self):
        self.sudo().write({"state": "remise", "remise_le": fields.Datetime.now()})
        for commande in self:
            commande._envoyer_patient(commande._textes()["remise"] % {"name": commande.name})

    def _depuis_vente(self, vente):
        """Ticket encaissé à la caisse : livraison payée qui part, ou commande remise (D100)."""
        self.ensure_one()
        if self.state not in ("prete", "en_route"):
            return
        self.pos_order_id = vente
        self.env["chantrea.stock.reserve"]._liberer(self)  # la vente sort le stock (lot 34, D150)
        if self.state == "prete" and self.mode_remise != "retrait":
            self.state = "en_route"
            self._envoyer_patient(self._textes()["en_route"] % {"name": self.name})
        else:
            self._remettre()

    def action_annuler(self, motif=""):
        for commande in self:
            commande._verifier_etat(*OUVERTES)
            if commande.pos_order_id:
                raise UserError(self.env._("%s is already sold: make a refund at the till.", commande.name))
            commande.sudo().write({"state": "annulee", "motif_annulation": motif or False})
            self.env["chantrea.stock.reserve"]._liberer(commande)  # lots remis en vente (lot 34, D150)
            commande._envoyer_patient(commande._textes()["annulee"] % {"name": commande.name, "reason": motif or ""})
            if commande.paye:
                commande.activity_schedule(
                    "mail.mail_activity_data_todo", user_id=commande._responsable().id or self.env.uid,
                    summary=self.env._("Refund the KHQR payment of %s", commande.name),
                    note=self.env._("Paid %(amount)s by KHQR: refund the patient from the banking app.",
                                    amount=commande._format(commande.khqr_montant)))
        return True

    def action_ouvrir_annulation(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.distance.message", "view_mode": "form",
                "target": "new", "context": {"default_commande_id": self.id, "default_annulation": True}}

    def action_ouvrir_message(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.distance.message", "view_mode": "form",
                "target": "new", "context": {"default_commande_id": self.id}}

    def _responsable(self):
        self.ensure_one()
        return self.pharmacie_id.sudo().pharmacien_responsable_id.user_id

    # ------------------------------------------------------------------
    # Caisse (D97)
    # ------------------------------------------------------------------
    def _chantrea_pour_caisse(self):
        self.ensure_one()
        return {
            "id": self.id, "name": self.name, "state": self.state,
            "etat": dict(self._fields["state"]._description_selection(self.env))[self.state],
            "partner_id": self.partner_id.id, "patient": self.partner_id.name, "telephone": self.telephone or "",
            "canal": self.canal, "demande": self.demande or "", "mode": self.mode_remise,
            "mode_libelle": dict(self._fields["mode_remise"]._description_selection(self.env))[self.mode_remise],
            "zone": self.zone_id.name or "", "adresse": self.adresse or "", "frais": self.frais,
            "montant": self.montant, "paye": self.paye, "khqr_md5": self.khqr_md5 or "",
            "khqr_methode_id": self.khqr_methode_id.id, "khqr_montant": self.khqr_montant,
            "ordonnance_verifiee": self.ordonnance_verifiee,
            "pieces": [{"id": p.id, "name": p.name, "mimetype": p.mimetype} for p in self.piece_ids],
            "lignes": [{"product_id": l.product_id.id, "qty": l.quantite, "price_unit": l.prix_unitaire,
                        "discount": l.remise, "lot": l.lot_nom or "", "alertes": l.alertes or "",
                        "posologie": l.posologie or {}} for l in self.ligne_ids],
            "date": fields.Datetime.to_string(self.create_date),
        }

    @api.model
    def chantrea_caisse_liste(self, config_id):
        """Commandes en cours de la pharmacie de la caisse."""
        config = self.env["pos.config"].browse(int(config_id))
        config.check_access("read")
        pharmacie = config.chantrea_pharmacie_id
        if not pharmacie:
            return []
        commandes = self.search([("pharmacie_id", "=", pharmacie.id), ("state", "in", OUVERTES)],
                                order="create_date", limit=100)
        return [c._chantrea_pour_caisse() for c in commandes]

    @api.model
    def chantrea_caisse_compte(self, config_id):
        config = self.env["pos.config"].browse(int(config_id))
        config.check_access("read")
        return self.search_count([("pharmacie_id", "=", config.chantrea_pharmacie_id.id),
                                  ("state", "=", "nouvelle")]) if config.chantrea_pharmacie_id else 0

    def chantrea_caisse_preparer(self):
        self.ensure_one()
        self.check_access("write")
        self.action_preparer()
        return self._chantrea_pour_caisse()

    def chantrea_caisse_en_route(self):
        self.ensure_one()
        self.check_access("write")
        self.action_en_route()
        return self._chantrea_pour_caisse()

    def chantrea_caisse_livree(self):
        self.ensure_one()
        self.check_access("write")
        self.action_livree()
        return True

    # ------------------------------------------------------------------
    # Tâches planifiées
    # ------------------------------------------------------------------
    @api.model
    def _cron_chantrea_minute(self):
        """Chaque minute : messages Telegram reçus (D96), paiements KHQR relevés auprès de Bakong (D99). Une erreur
        de l'un n'empêche pas l'autre et n'annule pas ce qui est déjà fait (audit du lot 20, D3)."""
        try:
            self.env["chantrea.telegram.conversation"]._relever()
        except ErreurTelegram as erreur:
            _logger.warning("Telegram : %s", erreur)
        except Exception:
            if modules.module.current_test and not self.env.context.get("chantrea_essai_erreurs"):
                raise
            _logger.exception("Relevé Telegram interrompu")
            if self.env.context.get("cron_id"):
                self.env.cr.rollback()  # jusqu'au dernier message enregistré (chacun est validé à part)
        self._relever_paiements()

    @api.model
    def _relever_paiements(self):
        jeton, _url = self.env["pos.payment.method"]._chantrea_bakong()
        if not jeton:
            return
        commandes = self.sudo().search([
            ("state", "in", ("prete", "en_route")), ("paye", "=", False), ("khqr_md5", "!=", False),
            ("khqr_methode_id", "!=", False), ("prete_le", ">", fields.Datetime.now() - timedelta(days=10))],
            limit=200)
        for commande in commandes:
            try:
                with self.env.cr.savepoint():
                    resultat = commande.khqr_methode_id.chantrea_verifier_khqr(
                        commande.khqr_md5, commande.khqr_montant, commande.currency_id.id)
                    if resultat.get("etat") == "paye":
                        commande._noter_paiement(True, resultat.get("hash"))
                    elif resultat.get("etat") == "ecart":
                        commande.message_post(body=resultat.get("message"))
            except Exception:
                if modules.module.current_test and not self.env.context.get("chantrea_essai_erreurs"):
                    raise
                _logger.exception("Paiement KHQR de %s non relevé", commande.name)

    @api.model
    def _cron_chantrea_relances(self):
        """Chaque jour : commande prête non retirée ou non payée relancée après N jours ; annulation proposée au
        pharmacien responsable après M jours (D100)."""
        maintenant = fields.Datetime.now()
        for racine in self.env["res.company"].sudo().search([("parent_id", "=", False)]):
            commandes = self.sudo().search([("company_id", "child_of", racine.id), ("state", "=", "prete"),
                                            ("prete_le", "!=", False)])
            for commande in commandes:
                try:
                    with self.env.cr.savepoint():
                        commande._relancer(racine, maintenant)
                except Exception:
                    if modules.module.current_test and not self.env.context.get("chantrea_essai_erreurs"):
                        raise
                    _logger.exception("Relance de %s impossible", commande.name)

    def _relancer(self, racine, maintenant):
        age = maintenant - self.prete_le
        if age >= timedelta(days=racine.chantrea_distance_annulation_jours) and not self.annulation_proposee:
            self.activity_schedule(
                "mail.mail_activity_data_todo", user_id=self._responsable().id or self.env.uid,
                summary=self.env._("Cancel remote order %s?", self.name),
                note=self.env._("Ready for %s days and not collected.", age.days))
            self.annulation_proposee = True
        elif age >= timedelta(days=racine.chantrea_distance_relance_jours) and not self.relance_le:
            self._envoyer_patient(self._textes()["relance"] % {"name": self.name,
                                                                "pharmacy": self.pharmacie_id.name})
            self.relance_le = maintenant


class ChantreaCommandeDistanceLigne(models.Model):
    _name = "chantrea.commande.distance.ligne"
    _description = "Remote order line"

    commande_id = fields.Many2one("chantrea.commande.distance", string="Order", required=True, ondelete="cascade",
                                  index=True)
    currency_id = fields.Many2one(related="commande_id.currency_id")
    product_id = fields.Many2one("product.product", string="Product", required=True)
    quantite = fields.Float(string="Quantity", digits="Product Unit")
    prix_unitaire = fields.Float(string="Unit price", digits="Product Price")
    remise = fields.Float(string="Discount (%)")
    lot_nom = fields.Char(string="Lot")
    alertes = fields.Text(string="Checked warnings")
    posologie = fields.Json(string="Posology")
    sous_total = fields.Monetary(string="Total", compute="_compute_sous_total", store=True)

    @api.depends("product_id", "quantite", "prix_unitaire", "remise")
    def _compute_sous_total(self):
        for ligne in self:
            societe = ligne.commande_id.company_id
            taxes = ligne.product_id.taxes_id.filtered(lambda t: t.company_id in societe.parent_ids)
            prix = ligne.prix_unitaire * (1 - (ligne.remise or 0) / 100)
            ligne.sous_total = taxes.compute_all(prix, ligne.currency_id, ligne.quantite,
                                                 product=ligne.product_id)["total_included"] \
                if taxes else ligne.currency_id.round(prix * ligne.quantite)
