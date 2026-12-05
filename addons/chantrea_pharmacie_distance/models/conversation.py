"""Bot Telegram des pharmacies (lot 19, D96).

Une conversation par discussion privée. Étapes : langue → téléphone partagé (fiche patient retrouvée par le numéro,
sinon créée) → pharmacie → mode de remise → zone et adresse (livraison) → commande : textes, photos et PDF reçus
vont dans la commande ouverte (créée au premier envoi, avec les choix déjà faits). /start recommence les choix,
/cancel annule une commande pas encore préparée. Limites : 30 messages par heure, 10 Mo par fichier, 5 commandes
ouvertes par patient. Tout ce que le patient envoie est une donnée, jamais une instruction.
"""
import base64
import logging
import re
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models, modules
from odoo.exceptions import AccessError, UserError

from .client_telegram import PARAM_DECALAGE, ClientTelegram, ErreurTelegram
from .commande import MAX_OUVERTES, OUVERTES

_logger = logging.getLogger(__name__)

MESSAGES_PAR_HEURE = 30
FICHIERS_PAR_JOUR = 20  # par conversation : 200 Mo par jour au plus (audit du lot 20)
LANGUES = [("km_KH", "ភាសាខ្មែរ"), ("en_US", "English")]
TYPES_ACCEPTES = ("image/jpeg", "image/png", "image/webp", "application/pdf")
ETAPES = [
    ("langue", "Language"),
    ("telephone", "Phone number"),
    ("pharmacie", "Pharmacy"),
    ("remise", "Handover"),
    ("zone", "Delivery zone"),
    ("adresse", "Address"),
    ("commande", "Order"),
]


def textes_bot(env):
    _ = env._
    return {
        "langue": "សូមជ្រើសរើសភាសា / Please choose your language",
        "telephone": _("Please share your phone number with the button below, so that the pharmacy can find your "
                       "patient record and call you if needed."),
        "bouton_telephone": _("Share my phone number"),
        "pas_le_votre": _("Please share your own phone number with the button below."),
        "pharmacie": _("Which pharmacy?"),
        "remise": _("How do you want to receive your order?"),
        "zone": _("Delivery zone?"),
        "adresse": _("Send your delivery address (text), or share your location."),
        "pret": _("Send your order: the medicines you need (text) and/or a photo of your prescription. "
                  "The pharmacy answers here."),
        "nouvelle": _("New order %(name)s for %(pharmacy)s (%(handover)s). Send /start to change these choices."),
        "ajoute": _("Added to your order %(name)s."),
        "fichier_refuse": _("Only photos and PDF files of 10 MB at most are accepted."),
        "trop_fichiers": _("You have sent many files today: please wait until tomorrow, or call the pharmacy."),
        "trop": _("Too many messages: please wait a little, the pharmacy will answer you."),
        "trop_commandes": _("You already have %s orders under way: please wait until they are ready.",
                            MAX_OUVERTES),
        "annulee": _("Your order %s is cancelled."),
        "pas_annulable": _("Your order %s is already being prepared: call the pharmacy to cancel it."),
        "rien": _("You have no order under way."),
        "aucune_pharmacie": _("Remote orders are not open yet. Please call the pharmacy."),
        "modes": {"retrait": _("Pick-up at the pharmacy"), "livraison": _("Delivery"),
                  "coursier": _("Delivery by courier (Grab, Nham24…)")},
    }


def numero_national(numero):
    """+855 12 345 678 / 012345678 / 85512345678 → 12345678 (pour comparer des numéros cambodgiens)."""
    chiffres = re.sub(r"\D", "", numero or "")
    if chiffres.startswith("855"):
        chiffres = chiffres[3:]
    return chiffres.lstrip("0")


class ChantreaTelegramConversation(models.Model):
    _name = "chantrea.telegram.conversation"
    _description = "Telegram conversation"
    _order = "write_date desc"

    chat_id = fields.Char(string="Telegram chat", required=True, readonly=True, index=True)
    nom_telegram = fields.Char(string="Telegram name", readonly=True)
    partner_id = fields.Many2one("res.partner", string="Patient", readonly=True, index=True)
    langue = fields.Selection(LANGUES, string="Language", readonly=True)
    etape = fields.Selection(ETAPES, string="Step", default="langue", readonly=True)
    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    mode_remise = fields.Selection([("retrait", "Pick-up"), ("livraison", "Delivery by the pharmacy"),
                                    ("coursier", "Courier service")], string="Handover", readonly=True)
    zone_id = fields.Many2one("chantrea.distance.zone", string="Delivery zone", readonly=True)
    adresse = fields.Text(string="Address", readonly=True)
    commande_ids = fields.One2many("chantrea.commande.distance", "conversation_id", string="Orders")
    fenetre_debut = fields.Datetime(string="Hour started on", readonly=True)
    nb_messages = fields.Integer(string="Messages this hour", readonly=True)
    bloquee = fields.Boolean(string="Blocked", help="Messages of a blocked conversation are ignored.")

    _chat_unique = models.Constraint("UNIQUE(chat_id)", "One conversation per Telegram chat.")

    def write(self, vals):
        # Seul le blocage se change à la main : discussion, patient, pharmacie… sont écrits par le bot (D8).
        if not self.env.su and set(vals) - {"bloquee"}:
            raise AccessError(self.env._("A Telegram conversation is written by the bot only (except « Blocked »)."))
        return super().write(vals)

    # ------------------------------------------------------------------
    @api.model
    def _relever(self):
        """Messages reçus depuis le dernier relevé ; chacun traité à part (une erreur n'arrête pas les autres)."""
        client = ClientTelegram(self.env)
        if not client.actif:
            return
        parametres = self.env["ir.config_parameter"].sudo()
        decalage = int(parametres.get_param(PARAM_DECALAGE) or 0)
        en_tache = bool(self.env.context.get("cron_id"))
        for nouvelle in client.nouvelles(decalage):
            # Décalage enregistré AVANT le traitement, et chaque message validé à part dans la tâche planifiée : un
            # message qui fait échouer ou tomber le processus n'est pas rejoué chaque minute (audit du lot 20, D3).
            decalage = max(decalage, int(nouvelle.get("update_id", 0)) + 1)
            parametres.set_param(PARAM_DECALAGE, str(decalage))
            if en_tache:
                self.env.cr.commit()
            try:
                with self.env.cr.savepoint():
                    self.sudo()._traiter(client, nouvelle)
            except (UserError, ErreurTelegram, ValueError, KeyError, TypeError) as erreur:
                _logger.warning("Message Telegram %s non traité : %s", nouvelle.get("update_id"), erreur)
            except Exception:
                if modules.module.current_test and not self.env.context.get("chantrea_essai_erreurs"):
                    raise
                _logger.exception("Message Telegram %s non traité", nouvelle.get("update_id"))
            if en_tache:
                self.env.cr.commit()

    @api.model
    def _traiter(self, client, nouvelle):
        message, bouton = nouvelle.get("message"), nouvelle.get("callback_query")
        source = message or (bouton or {}).get("message") or {}
        chat = source.get("chat") or {}
        if chat.get("type") != "private":
            return
        auteur = (message or bouton).get("from") or {}
        conversation = self.search([("chat_id", "=", str(chat["id"]))], limit=1)
        if not conversation:
            conversation = self.create({"chat_id": str(chat["id"]), "nom_telegram": " ".join(
                filter(None, [auteur.get("first_name"), auteur.get("last_name")]))[:100] or "Telegram"})
        if conversation.bloquee or not conversation._compter():
            return
        if bouton:
            client.repondre_bouton(bouton.get("id"))
            conversation._bouton(client, str(bouton.get("data") or ""))
        else:
            conversation._message(client, message, auteur)

    def _compter(self):
        """30 messages par heure au plus ; un seul avertissement au-delà."""
        maintenant = fields.Datetime.now()
        if not self.fenetre_debut or maintenant - self.fenetre_debut > timedelta(hours=1):
            self.write({"fenetre_debut": maintenant, "nb_messages": 1})
            return True
        self.nb_messages += 1
        if self.nb_messages == MESSAGES_PAR_HEURE + 1:
            self._dire(ClientTelegram(self.env), self._t()["trop"])
        return self.nb_messages <= MESSAGES_PAR_HEURE

    def _t(self):
        return textes_bot(self.with_context(lang=self.langue or "km_KH").env)

    def _dire(self, client, texte, **options):
        client.envoyer(self.chat_id, texte, **options)

    # ------------------------------------------------------------------
    # Étapes
    # ------------------------------------------------------------------
    def _demander(self, client, etape=None):
        """Pose la question de l'étape (ou passe à la suivante quand il n'y a pas de choix)."""
        etape = etape or self.etape
        self.etape = etape
        t = self._t()
        if etape == "langue":
            self._dire(client, t["langue"], boutons=[[(nom, f"langue:{code}") for code, nom in LANGUES]])
        elif etape == "telephone":
            self._dire(client, t["telephone"], clavier={"keyboard": [[{"text": t["bouton_telephone"],
                                                                        "request_contact": True}]],
                                                         "resize_keyboard": True, "one_time_keyboard": True})
        elif etape == "pharmacie":
            pharmacies = self.env["chantrea.pharmacie"].sudo().search([])
            if not pharmacies:
                self._dire(client, t["aucune_pharmacie"])
            elif len(pharmacies) == 1:
                self.pharmacie_id = pharmacies
                self._demander(client, "remise")
            else:
                self._dire(client, t["pharmacie"], boutons=[
                    [(p.nom_km if self.langue == "km_KH" and p.nom_km else p.name, f"pharmacie:{p.id}")]
                    for p in pharmacies])
        elif etape == "remise":
            modes = self.pharmacie_id.company_id._chantrea_distance_modes()
            if len(modes) == 1:
                self.mode_remise = modes[0]
                self._apres_remise(client)
            else:
                self._dire(client, t["remise"], boutons=[[(t["modes"][m], f"remise:{m}")] for m in modes])
        elif etape == "zone":
            zones = self.env["chantrea.distance.zone"].sudo().search([("pharmacie_id", "=", self.pharmacie_id.id)])
            if not zones:
                self.zone_id = False
                self._demander(client, "adresse")
            else:
                devise = self.pharmacie_id.currency_id
                self._dire(client, t["zone"], boutons=[[(f"{z.with_context(lang=self.langue).name} — "
                                                          f"{devise.symbol}{z.frais:,.2f}", f"zone:{z.id}")]
                                                        for z in zones])
        elif etape == "adresse":
            self._dire(client, t["adresse"])
        elif etape == "commande":
            self._dire(client, t["pret"], clavier=False)

    def _apres_remise(self, client):
        self._demander(client, "zone" if self.mode_remise == "livraison" else
                       "adresse" if self.mode_remise == "coursier" else "commande")

    def _bouton(self, client, donnee):
        cle, _sep, valeur = donnee.partition(":")
        if cle == "langue" and valeur in dict(LANGUES):
            self.langue = valeur
            if self.partner_id:
                self.partner_id.lang = self._langue_installee(valeur) or self.partner_id.lang
            self._demander(client, "pharmacie" if self.partner_id else "telephone")
        elif cle == "pharmacie" and self.etape == "pharmacie" and valeur.isdigit():
            # search et non browse().exists() : une pharmacie ou une zone archivée n'est jamais choisie (D10).
            pharmacie = self.env["chantrea.pharmacie"].sudo().search([("id", "=", int(valeur))])
            if pharmacie:
                self.pharmacie_id = pharmacie
                self._demander(client, "remise")
        elif cle == "remise" and self.etape == "remise" \
                and valeur in self.pharmacie_id.company_id._chantrea_distance_modes():
            self.mode_remise = valeur
            self._apres_remise(client)
        elif cle == "zone" and self.etape == "zone" and valeur.isdigit():
            zone = self.env["chantrea.distance.zone"].sudo().search([("id", "=", int(valeur))])
            if zone and zone.pharmacie_id == self.pharmacie_id:
                self.zone_id = zone
                self._demander(client, "adresse")

    def _message(self, client, message, auteur):
        texte = (message.get("text") or message.get("caption") or "").strip()
        if texte.startswith("/start"):
            self._demander(client, "langue")
            return
        if texte.startswith("/cancel"):
            self._annuler(client)
            return
        if self.etape == "telephone" and message.get("contact"):
            contact = message["contact"]
            if contact.get("user_id") != auteur.get("id"):
                self._dire(client, self._t()["pas_le_votre"])
                return
            self._rattacher_patient(contact.get("phone_number"), auteur)
            self._demander(client, "pharmacie")
        elif self.etape == "adresse" and (texte or message.get("location")):
            position = message.get("location")
            self.adresse = (texte[:500] if texte else
                            f"https://maps.google.com/?q={position.get('latitude')},{position.get('longitude')}")
            self._demander(client, "commande")
        elif self.etape == "commande" and self.partner_id and self.pharmacie_id and self.mode_remise:
            self._contenu(client, message, texte)
        else:
            self._demander(client)

    def _langue_installee(self, code):
        return code if self.env["res.lang"].sudo().search_count([("code", "=", code), ("active", "=", True)]) else False

    def _rattacher_patient(self, telephone, auteur):
        """Fiche du patient retrouvée par son numéro (le plus récent), sinon créée."""
        national = numero_national(telephone)
        if len(national) < 8:
            raise UserError(self.env._("Invalid phone number."))
        self.env["res.partner"].flush_model(["phone", "active"])
        patients = self._patients_du_numero(national)
        patient = patients[:1] or self.env["res.partner"].create({
            "name": self.nom_telegram or " ".join(filter(None, [auteur.get("first_name"), auteur.get("last_name")]))
                    or "Telegram",
            "phone": f"+855 {national}",
            "lang": self._langue_installee(self.langue or "km_KH") or False,
        })
        self.partner_id = patient

    def _patients_du_numero(self, national):
        """Fiches de patients avec ce numéro, la plus récente d'abord. Jamais la fiche d'un utilisateur ou d'un
        employé (un employé qui a donné son numéro professionnel ne reçoit pas les commandes d'un patient)."""
        self.env["res.partner"].flush_model(["phone", "active"])
        self.env["res.users"].flush_model(["partner_id"])
        self.env["hr.employee"].flush_model(["work_contact_id"])
        self.env.cr.execute("""
            SELECT id FROM res_partner p
             WHERE active AND NOT is_company
               AND regexp_replace(regexp_replace(COALESCE(phone, ''), '\\D', '', 'g'), '^(855)?0*', '') = %s
               AND NOT EXISTS (SELECT 1 FROM res_users u WHERE u.partner_id = p.id)
               AND NOT EXISTS (SELECT 1 FROM hr_employee e WHERE e.work_contact_id = p.id)
             ORDER BY id DESC""", [national])
        return self.env["res.partner"].browse([ligne[0] for ligne in self.env.cr.fetchall()])

    def _commande_ouverte(self):
        # Seulement une commande du bot pour CE patient : une commande saisie au comptoir n'attire jamais les
        # messages et les photos d'une conversation (audit du lot 20, D1).
        return self.commande_ids.filtered(
            lambda c: c.state in OUVERTES and c.canal == "telegram" and c.partner_id == self.partner_id
        ).sorted("id")[-1:]

    def _fichiers_du_jour(self):
        commandes = self.commande_ids.ids
        if not commandes:
            return 0
        return self.env["ir.attachment"].sudo().search_count([
            ("res_model", "=", "chantrea.commande.distance"), ("res_id", "in", commandes),
            ("create_date", ">", fields.Datetime.now() - timedelta(days=1))])

    def _contenu(self, client, message, texte):
        """Texte, photo ou PDF : ajoutés à la commande ouverte, sinon une nouvelle commande est créée."""
        t = self._t()
        piece = None
        if (message.get("photo") or message.get("document")) and self._fichiers_du_jour() >= FICHIERS_PAR_JOUR:
            self._dire(client, t["trop_fichiers"])
            if not texte:
                return
        else:
            piece = self._piece(client, message)
        if piece is False:
            self._dire(client, t["fichier_refuse"])
            if not texte:
                return
        commande = self._commande_ouverte()
        if not commande:
            if self.env["chantrea.commande.distance"].search_count(
                    [("partner_id", "=", self.partner_id.id), ("state", "in", OUVERTES)]) >= MAX_OUVERTES:
                self._dire(client, t["trop_commandes"])
                return
            commande = self.env["chantrea.commande.distance"].with_context(mail_create_nosubscribe=True).create({
                "pharmacie_id": self.pharmacie_id.id, "partner_id": self.partner_id.id, "canal": "telegram",
                "conversation_id": self.id, "mode_remise": self.mode_remise, "zone_id": self.zone_id.id,
                "adresse": self.adresse if self.mode_remise != "retrait" else False, "demande": texte or False,
            })
            self._dire(client, t["nouvelle"] % {"name": commande.name, "pharmacy": self.pharmacie_id.name,
                                                 "handover": t["modes"][self.mode_remise]})
            commande._envoyer_patient(commande._textes()["recue"] % {"name": commande.name})
            if len(self._patients_du_numero(numero_national(self.partner_id.phone))) > 1:
                commande.message_post(body=self.env._(
                    "Several patient records have this phone number: check that %s is the right patient.",
                    self.partner_id.name), message_type="comment", subtype_xmlid="mail.mt_note")
        else:
            if texte and commande.state == "nouvelle":
                commande.demande = "\n".join(filter(None, [commande.demande, texte]))
            self._dire(client, t["ajoute"] % {"name": commande.name})
        if texte:
            commande.message_post(body=Markup("<p>%s</p>") % texte, author_id=self.partner_id.id,
                                  message_type="comment", subtype_xmlid="mail.mt_note")
        if piece:
            piece.write({"res_model": commande._name, "res_id": commande.id})
            commande.piece_ids = [(4, piece.id)]
            commande.message_post(body=self.env._("Document sent by the patient: %s", piece.name),
                                  author_id=self.partner_id.id, attachment_ids=piece.ids,
                                  message_type="comment", subtype_xmlid="mail.mt_note")

    def _piece(self, client, message):
        """Pièce jointe du message : None s'il n'y en a pas, False si refusée (type ou taille)."""
        if message.get("photo"):
            photo = message["photo"][-1]  # la plus grande
            nom, type_mime, identifiant, taille = (f"photo_{message.get('message_id')}.jpg", "image/jpeg",
                                                   photo.get("file_id"), photo.get("file_size"))
        elif message.get("document"):
            document = message["document"]
            type_mime = document.get("mime_type") or ""
            if type_mime not in TYPES_ACCEPTES:
                return False
            nom, identifiant, taille = ((document.get("file_name") or "document")[:100], document.get("file_id"),
                                        document.get("file_size"))
        else:
            return None
        contenu = client.fichier(identifiant, taille or 0)
        if not contenu:
            return False
        return self.env["ir.attachment"].create({"name": nom, "datas": base64.b64encode(contenu),
                                                 "mimetype": type_mime, "res_model": "chantrea.commande.distance"})

    def _annuler(self, client):
        t = self._t()
        commande = self._commande_ouverte()
        if not commande:
            self._dire(client, t["rien"])
        elif commande.state != "nouvelle":
            self._dire(client, t["pas_annulable"] % commande.name)
        else:
            commande.write({"state": "annulee", "motif_annulation": self.env._("Cancelled by the patient")})
            self._dire(client, t["annulee"] % commande.name)
