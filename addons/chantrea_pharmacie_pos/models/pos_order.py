import hmac
import json
import logging
from collections import defaultdict
from contextvars import ContextVar
from datetime import timedelta

from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.fields import Command, Domain

from odoo.addons.chantrea_pharmacie.models.posologie import CHAMPS_POSOLOGIE

from .chantrea_delivrance import SYNCHRONISATION_CAISSE
from .ecart import ecart
from .hr_employee import jeton_validation

_logger = logging.getLogger(__name__)

# Passage à « payée » par le chemin d'Odoo (action_pos_order_paid : caisse, ou assistant de paiement du back-office),
# reconnu par une variable du serveur que l'appelant ne fournit pas (audit du lot 31).
PAIEMENT_ODOO = ContextVar("chantrea_paiement_odoo", default=False)
# Champs d'une vente qui disent qui l'a faite, quand et ce qui a été effacé : figés une fois la vente sortie du
# brouillon, hors synchronisation de la caisse (audit du lot 31 : une vente « refaite » au nom d'un autre se
# vérifiait par celui qui l'avait faite ; un ticket abandonné s'effaçait).
CHAMPS_FIGES = ("employee_id", "user_id", "date_order", "chantrea_accord_employe_id", "chantrea_accord_plafond",
                "chantrea_accord_motif", "chantrea_lignes_effacees", "chantrea_abandon", "chantrea_abandon_le",
                # Audit du lot 33 : une vente payée changée de session (d'une caisse à l'autre) ou de montants.
                "session_id", "amount_total", "amount_paid", "amount_tax", "amount_return", "pricelist_id",
                "fiscal_position_id",
                # Lot 34 (D151) : accord d'un pharmacien pour un médicament contre-indiqué au patient.
                "chantrea_ci_employe_id", "chantrea_ci_produits", "chantrea_ci_motif")
ETATS_PAYES = ("paid", "done", "invoiced")

DELIVRANCES_CONTROLEES = ("ordonnance", "stupefiant")
# Conclusion de la vérification d'une vente (D120).
CONCLUSIONS = [
    ("justifiee", "Justified"),
    ("corrigee", "Corrected"),
    ("signalee", "Reported"),
]



class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_delivrance_ids = fields.One2many(
        "chantrea.delivrance", "order_id", string="Prescriptions and exceptions")
    chantrea_anomalie = fields.Text(
        string="Pharmacy check", readonly=True, copy=False,
        help="Pharmacy rules not met by this sale, found when it reached the server (for instance a "
             "sale made offline). The sale is kept; the responsible pharmacist is notified.")
    chantrea_a_verifier = fields.Boolean(string="To check", readonly=True, copy=False, index=True)
    # Vérification par le pharmacien responsable ou un manager (lot 25, D119 à D122).
    chantrea_ecart_ids = fields.One2many("chantrea.vente.ecart", "order_id", string="Reasons to check",
                                         readonly=True)
    chantrea_verifiee = fields.Boolean(string="Checked", readonly=True, copy=False, index=True)
    chantrea_verifie_le = fields.Datetime(string="Checked on", readonly=True, copy=False)
    chantrea_verifie_par_id = fields.Many2one("res.users", string="Checked by", readonly=True, copy=False)
    chantrea_conclusion = fields.Selection(CONCLUSIONS, string="Conclusion", readonly=True, copy=False)
    chantrea_verification_note = fields.Text(string="Check comment", readonly=True, copy=False)
    chantrea_impliques_ids = fields.Many2many(
        "res.users", "chantrea_pos_order_impliques_rel", "order_id", "user_id", string="Involved users",
        readonly=True, copy=False, groups="base.group_system",
        help="Users who made the sale or approved part of it, as the server saw them when it checked the sale: they "
             "do not check it.")
    chantrea_en_retard = fields.Boolean(
        string="Late", compute="_compute_chantrea_en_retard", search="_search_chantrea_en_retard",
        help="To check, and not checked after the number of days set in the settings.")
    chantrea_pharmacie_id = fields.Many2one(related="config_id.chantrea_pharmacie_id", store=True, index=True,
                                            string="Pharmacy")
    # Remises et retours approuvés par un pharmacien, lignes effacées (D61).
    chantrea_accord_employe_id = fields.Many2one(
        "hr.employee", string="Discount / refund approved by", readonly=True, copy=False, index="btree_not_null")
    chantrea_accord_motif = fields.Char(string="Reason for the discount / refund", readonly=True, copy=False)
    # Jeton signé par le serveur (D43) : reçu de la caisse, contrôlé, jamais conservé.
    chantrea_accord_jeton = fields.Char(string="Approval token", copy=False)
    chantrea_accord_plafond = fields.Char(
        string="Approved up to", readonly=True, copy=False,
        help="What the pharmacist approved: largest discount (%) and refunded amount (excl. tax), « discount|refund ».")
    chantrea_accord_verifie = fields.Boolean(
        string="Approval checked by the server", readonly=True, copy=False,
        help="The pharmacist's validation code was checked by the server. Not checked: approved offline with the till PIN.")
    # Médicament contre-indiqué pour l'âge, la grossesse ou l'allaitement du patient, vendu avec l'accord d'un
    # pharmacien (lot 34, D151) : même jeton signé que les remises, lié aux médicaments approuvés.
    chantrea_ci_employe_id = fields.Many2one(
        "hr.employee", string="Contraindication approved by", readonly=True, copy=False, index="btree_not_null")
    chantrea_ci_motif = fields.Char(string="Reason for selling despite the contraindication", readonly=True, copy=False)
    chantrea_ci_jeton = fields.Char(string="Contraindication approval token", copy=False)
    chantrea_ci_produits = fields.Char(
        string="Contraindicated medicines approved", readonly=True, copy=False,
        help="Product templates the pharmacist approved despite the patient's age, pregnancy or breastfeeding.")
    chantrea_ci_verifie = fields.Boolean(string="Contraindication approval checked by the server", readonly=True,
                                         copy=False)
    chantrea_remise_montant = fields.Float(
        string="Discount given", compute="_compute_chantrea_remises", store=True, digits=(12, 2),
        help="Price of the discounted lines before the discount, minus their price after it (without taxes).")
    chantrea_remise_max_ligne = fields.Float(string="Largest discount (%)", compute="_compute_chantrea_remises",
                                             store=True, digits=(5, 2))
    chantrea_est_retour = fields.Boolean(string="Refund", compute="_compute_chantrea_remises", store=True, index=True)
    chantrea_lignes_effacees = fields.Text(
        string="Lines deleted", readonly=True, copy=False,
        help="Lines entered then deleted before payment (product, quantity, price, time, employee).")
    # Ticket supprimé à la caisse avec des articles (lot 25, D123) : vente annulée gardée.
    chantrea_abandon = fields.Boolean(
        string="Abandoned ticket", readonly=True, copy=False, index="btree_not_null",
        help="Ticket deleted at the till with products on it (or lines already deleted): kept as a cancelled sale.")
    chantrea_abandon_le = fields.Datetime(string="Abandoned on", readonly=True, copy=False)
    chantrea_nb_lignes_effacees = fields.Integer(string="Deleted lines", compute="_compute_chantrea_lignes_effacees",
                                                 store=True)

    @api.depends("lines.discount", "lines.qty", "lines.price_unit", "amount_total")
    def _compute_chantrea_remises(self):
        # Remises données à la caisse (D61) : sans la part décidée ailleurs (déstockage du lot 32, validé par un
        # manager), voir pos.order.line._chantrea_remise_soumise_accord.
        for commande in self:
            remises = {ligne: ligne._chantrea_remise_soumise_accord()
                       for ligne in commande.lines.filtered(lambda l: l.qty > 0 and l.discount)}
            commande.chantrea_remise_montant = sum(l.price_unit * l.qty * r / 100 for l, r in remises.items())
            commande.chantrea_remise_max_ligne = max(remises.values(), default=0.0)
            commande.chantrea_est_retour = bool(commande.lines.filtered(lambda l: l.qty < 0)) or commande.amount_total < 0

    @api.depends("chantrea_lignes_effacees")
    def _compute_chantrea_lignes_effacees(self):
        for commande in self:
            try:
                lignes = json.loads(commande.chantrea_lignes_effacees or "[]")
            except ValueError:
                lignes = []
            commande.chantrea_nb_lignes_effacees = len(lignes) if isinstance(lignes, list) else 0

    @api.ondelete(at_uninstall=False)
    def _chantrea_garder_tickets_abandonnes(self):
        # Un ticket abandonné (D123) est la trace d'articles retirés avant paiement : gardé (audit du lot 31).
        if not self.env.su and self.filtered("chantrea_abandon"):
            raise UserError(self.env._("An abandoned ticket is kept: it shows products removed before payment."))

    def _chantrea_accord_valide(self, jeton, uuid, employe_id, objet, plafond):
        if not (jeton and uuid and employe_id):
            return False
        return hmac.compare_digest(str(jeton), jeton_validation(self.env, uuid, employe_id, objet, plafond or ""))

    # Accords d'un pharmacien : (champ employé, champ plafond, champ jeton, champ « vérifié », objet du jeton).
    _CHANTREA_ACCORDS = [("chantrea_accord_employe_id", "chantrea_accord_plafond", "chantrea_accord_jeton",
                          "chantrea_accord_verifie", "accord"),
                         ("chantrea_ci_employe_id", "chantrea_ci_produits", "chantrea_ci_jeton",
                          "chantrea_ci_verifie", "contre_indication")]
    # Écrits seulement par le contrôle du serveur (audit du lot 16). La caisse renvoie tous les champs de la
    # vente, ceux-ci compris : leur valeur venue d'ailleurs que du serveur est ignorée.
    _CHANTREA_CHAMPS_SERVEUR = ("chantrea_anomalie", "chantrea_a_verifier", "chantrea_ecart_ids", "chantrea_verifiee",
                                "chantrea_verifie_le", "chantrea_verifie_par_id", "chantrea_conclusion",
                                "chantrea_verification_note", "chantrea_impliques_ids")

    def _chantrea_ignorer_champs_serveur(self, vals, commandes=None):
        if not self.env.su:
            for champ in self._CHANTREA_CHAMPS_SERVEUR:
                vals.pop(champ, None)
        # « Ticket abandonné » seulement sur une vente annulée (D123) : jamais pour cacher une vente payée.
        if vals.get("chantrea_abandon"):
            etats = {vals["state"]} if "state" in vals else set((commandes or self.browse()).mapped("state")) or {"draft"}
            if etats != {"cancel"}:
                vals.pop("chantrea_abandon")
                vals.pop("chantrea_abandon_le", None)

    def _chantrea_hors_caisse(self):
        """Appel direct (RPC, écran) : ni le serveur (sudo), ni la synchronisation de la caisse."""
        return not (self.env.su or SYNCHRONISATION_CAISSE.get())

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            # Une vente « payée » créée à la main échappait à tous les contrôles (audit du lot 31).
            if self._chantrea_hors_caisse() and vals.get("state") in ETATS_PAYES:
                raise AccessError(self.env._("A sale is paid at the till or with the payment button, not created paid."))
            self._chantrea_ignorer_champs_serveur(vals)
            for employe, plafond, champ_jeton, verifie, objet in self._CHANTREA_ACCORDS:
                jeton = vals.pop(champ_jeton, None)
                # Jamais pris de la saisie : « vérifié » seulement avec un jeton du serveur.
                vals[verifie] = self._chantrea_accord_valide(jeton, vals.get("uuid"), vals.get(employe), objet,
                                                             vals.get(plafond))
        return super().create(vals_list)

    def write(self, vals):
        vals = dict(vals)
        if self._chantrea_hors_caisse():
            figes = sorted(set(vals) & set(CHAMPS_FIGES))
            if figes and any(commande.state != "draft" for commande in self):
                raise AccessError(self.env._(
                    "%(fields)s of a sale are kept as the till sent them.",
                    fields=", ".join(self._fields[nom].string for nom in figes)))
            # Client d'une vente payée : il peut être ajouté (pour la facturer), pas changé ; changé, une vente à
            # crédit (sa dette), un règlement ou des points passaient à un autre client (audit du lot 33).
            if "partner_id" in vals and any(commande.state != "draft" and commande.partner_id
                                            and commande.partner_id.id != vals["partner_id"] for commande in self):
                raise AccessError(self.env._("The customer of a paid sale cannot be changed: make a refund instead."))
            if (vals.get("state") in ETATS_PAYES and not PAIEMENT_ODOO.get()
                    and any(commande.state in ("draft", "cancel") for commande in self)):
                raise AccessError(self.env._("A sale is paid at the till or with the payment button."))
        self._chantrea_ignorer_champs_serveur(vals, self)
        jetons = {}
        for employe, plafond, champ_jeton, verifie, objet in self._CHANTREA_ACCORDS:
            vals.pop(verifie, None)
            jetons[verifie] = vals.pop(champ_jeton, None)
        a_verifier = [accord for accord in self._CHANTREA_ACCORDS
                      if jetons[accord[3]] is not None or {accord[0], accord[1]} & set(vals)]
        if not a_verifier:
            return super().write(vals)
        resultat = True
        for commande in self:
            # Approbateur ou plafond changé : le jeton doit correspondre de nouveau, sinon l'accord n'est plus vérifié.
            valeurs = dict(vals)
            for employe, plafond, _champ, verifie, objet in a_verifier:
                valeurs[verifie] = commande._chantrea_accord_valide(
                    jetons[verifie], commande.uuid, vals.get(employe, commande[employe].id), objet,
                    vals.get(plafond, commande[plafond]))
            resultat &= super(PosOrder, commande).write(valeurs)
        return resultat

    def _process_order(self, order, existing_order):
        # Commande brouillon déjà reçue : ses délivrances sont mises à jour, pas recréées
        # (même traitement qu'Odoo pour les lignes et les paiements, par uuid).
        if existing_order and order.get("chantrea_delivrance_ids"):
            existantes = {d.uuid: d.id for d in existing_order.chantrea_delivrance_ids}
            order["chantrea_delivrance_ids"] = [
                [Command.UPDATE, existantes[commande[2]["uuid"]], commande[2]]
                if len(commande) == 3 and commande[0] == Command.CREATE and commande[2].get("uuid") in existantes
                else commande
                for commande in order["chantrea_delivrance_ids"]
            ]
        if order.get("relations_uuid_mapping"):
            order["relations_uuid_mapping"] = self._chantrea_filtrer_correspondances(
                order, existing_order, order["relations_uuid_mapping"])
        jeton = SYNCHRONISATION_CAISSE.set(True)
        try:
            return super()._process_order(order, existing_order)
        finally:
            SYNCHRONISATION_CAISSE.reset(jeton)

    @api.model
    def _chantrea_filtrer_correspondances(self, order, existing_order, correspondances):
        """Liens par uuid qu'Odoo écrit pendant la synchronisation : une délivrance n'est liée qu'à cette vente.
        Sans ce filtre, une vente fabriquée rattachait à elle la délivrance d'une autre vente (ordonnance vérifiée
        réutilisée pour un stupéfiant, registre faussé ; audit du lot 31)."""
        def uuids(commandes):
            return {commande[2].get("uuid") for commande in commandes or ()
                    if len(commande) == 3 and isinstance(commande[2], dict)}

        siennes, lignes = uuids(order.get("chantrea_delivrance_ids")), uuids(order.get("lines"))
        if existing_order:
            siennes |= set(existing_order.sudo().chantrea_delivrance_ids.mapped("uuid"))
            lignes |= set(existing_order.sudo().lines.mapped("uuid"))
        siennes.discard(None)
        lignes.discard(None)
        filtrees = {}
        for modele, liens in correspondances.items():
            if modele not in self.env:
                continue
            for proprietaire, champs in liens.items():
                if modele == "chantrea.delivrance" and proprietaire not in siennes:
                    continue
                for champ, cibles in champs.items():
                    definition = self.env[modele]._fields.get(champ)
                    if definition is not None and definition.comodel_name == "chantrea.delivrance":
                        if modele == "pos.order.line" and proprietaire not in lignes:
                            continue  # ligne d'une autre vente, retrouvée par son uuid
                        cibles = ([c for c in cibles if c in siennes] if isinstance(cibles, list)
                                  else cibles if cibles in siennes else None)
                        if not cibles:
                            continue
                    filtrees.setdefault(modele, {}).setdefault(proprietaire, {})[champ] = cibles
        return filtrees

    def action_pos_order_paid(self):
        jeton = PAIEMENT_ODOO.set(True)
        try:
            resultat = super().action_pos_order_paid()
        finally:
            PAIEMENT_ODOO.reset(jeton)
        # Payée hors de la caisse (assistant de paiement du back-office) : contrôlée comme une vente de la caisse.
        if not SYNCHRONISATION_CAISSE.get():
            for commande in self.filtered(lambda c: c.config_id.chantrea_pharmacie_id):
                commande._chantrea_controler()
        return resultat

    def _process_saved_order(self, draft):
        resultat = super()._process_saved_order(draft)
        if not draft and self.state != "cancel" and self.config_id.chantrea_pharmacie_id:
            self._chantrea_controler()
        return resultat

    def read_pos_data(self, data, config):
        resultat = super().read_pos_data(data, config)
        resultat["chantrea.delivrance"] = (
            self.env["chantrea.delivrance"]._load_pos_data_read(self.chantrea_delivrance_ids, config)
            if config else [])
        return resultat

    # ------------------------------------------------------------------
    # Contrôle à la réception d'une vente (D10) : jamais de refus, un signalement
    # ------------------------------------------------------------------
    def _chantrea_exigence(self, produit):
        """« obligatoire », « facultative » ou None : même règle que la caisse (regles.js)."""
        societe = self.company_id
        classe = produit.chantrea_delivrance
        if classe == "stupefiant" and societe.chantrea_stupefiant_ordonnance:
            return "obligatoire"
        if classe not in DELIVRANCES_CONTROLEES or societe.chantrea_ordonnance_mode == "aucune":
            return None
        return societe.chantrea_ordonnance_mode

    def _chantrea_anomalies(self):
        """Règles de la pharmacie que la vente ne respecte pas : textes à afficher, chacun avec sa cause (D119)."""
        self.ensure_one()
        anomalies = []

        def ajouter(cause, texte):
            anomalies.append(ecart(cause, texte))

        controle_visa = self.company_id.chantrea_controle_visa
        for ligne in self.lines.filtered(lambda l: l.product_id.chantrea_medicament and l.qty > 0):
            produit = ligne.product_id
            nom = produit.display_name
            delivrance = ligne.chantrea_delivrance_id
            exigence = self._chantrea_exigence(produit)
            if exigence == "obligatoire" and not delivrance:
                ajouter("delivrance", self.env._("%s: prescription medicine sold without a prescription "
                                            "or an approved exception.", nom))
            if (delivrance.type == "derogation" and produit.chantrea_delivrance == "stupefiant"
                    and self.company_id.chantrea_stupefiant_ordonnance):
                ajouter("delivrance", self.env._("%s: narcotic or psychotropic sold on an exception.", nom))
            if delivrance and delivrance.sudo().order_id != self:
                ajouter("delivrance", self.env._("%s: the prescription or exception belongs to another sale.", nom))
            if delivrance:
                if not delivrance.employe_validateur_id.chantrea_pharmacien:
                    ajouter("delivrance", self.env._("%s: dispensing not approved by a pharmacist.", nom))
                elif (self.company_id.chantrea_validation_serveur != "non"
                      and not delivrance.sudo().validation_verifiee):
                    ajouter("delivrance", self.env._("%(product)s: approved by %(pharmacist)s without the server checking "
                                                "their validation code (offline, or no code).", product=nom,
                                                pharmacist=delivrance.employe_validateur_id.name))
                if delivrance.type == "ordonnance" and not (
                        delivrance.numero_ordonnance and delivrance.prescripteur_nom and delivrance.date_ordonnance):
                    ajouter("delivrance", self.env._("%s: incomplete prescription.", nom))
                if delivrance.type == "derogation" and not delivrance.motif_derogation:
                    ajouter("delivrance", self.env._("%s: exception without a reason.", nom))
            if controle_visa == "blocage" and produit.chantrea_etat_visa != "valide":
                ajouter("delivrance", self.env._("%s: sold without a valid Ministry registration (visa).", nom))
            noms_lots = [nom_lot for nom_lot in ligne.pack_lot_ids.mapped("lot_name") if nom_lot]
            if produit.tracking == "lot" and not noms_lots:
                # Médicament suivi par lot vendu sans lot (aucun lot vendable à la caisse, saisie vide) : le
                # registre et un rappel ne peuvent retrouver la boîte.
                ajouter("lot", self.env._("%s: sold without a lot number.", nom))
            for nom_lot in noms_lots:
                lot = self.env["stock.lot"].search(
                    [("product_id", "=", produit.id), ("name", "=", nom_lot)], limit=1)
                if not lot:
                    ajouter("lot", self.env._("%(product)s: unknown lot %(lot)s.", product=nom, lot=nom_lot))
                elif lot.expiration_date and lot.expiration_date < self.date_order:
                    ajouter("lot", self.env._("%(product)s: lot %(lot)s was expired when sold.",
                                                product=nom, lot=nom_lot))
                if lot.chantrea_rappele:
                    ajouter("lot", self.env._("%(product)s: lot %(lot)s is recalled. Tell the customer to bring "
                                                "it back.", product=nom, lot=nom_lot))
        # Lot 37 : lot vendu au-delà du stock (caisse hors ligne, D156) ; ordonnance reprise sans accord (D159).
        for texte in self._chantrea_lots_au_dela_du_stock():
            ajouter("lot", texte)
        for texte in self._chantrea_reprises_sans_accord():
            ajouter("delivrance", texte)
        # Conseil au comptoir (lot 34, D149, D151) : interactions avec l'historique du patient et contre-indications
        # à son âge, sa grossesse, son allaitement, confirmées à la caisse.
        for texte in self._chantrea_ecarts_conseil():
            ajouter("conseil", texte)
        reception = self.create_date or fields.Datetime.now()
        if self.date_order and self.date_order > reception + timedelta(minutes=5):
            # Date à venir : la vente ne serait jamais « en retard » (audit du lot 31).
            ajouter("autre", self.env._("Sale dated after it reached the server (%s): check the till clock.",
                                        fields.Datetime.to_string(self.date_order)))
        remise_max = self.company_id.chantrea_remise_max
        if remise_max and self.chantrea_remise_max_ligne > remise_max and not self._chantrea_accord_pharmacien():
            ajouter("remise", self.env._("Discount of %(discount)s %% without a pharmacist's approval (limit %(limit)s %%).",
                                        discount=self.chantrea_remise_max_ligne, limit=remise_max))
        if self.chantrea_est_retour and self.company_id.chantrea_retour_accord and not self._chantrea_accord_pharmacien():
            ajouter("remise", self.env._("Refund without a pharmacist's approval."))
        if (self.chantrea_accord_employe_id and self.company_id.chantrea_validation_serveur != "non"
                and not self.chantrea_accord_verifie):
            ajouter("remise", self.env._("Discount or refund approved by %s without the server checking their "
                                        "validation code (offline, or no code).", self.chantrea_accord_employe_id.name))
        baisses = self._chantrea_prix_baisses()
        if baisses:
            # Prix baissé à la main au lieu d'une remise (R10, audit du lot 16) : la remise demande un accord.
            ajouter("remise", self.env._("Price lowered at the till instead of a discount: %s.", ", ".join(
                f"{ligne.product_id.display_name} ({ligne.price_unit:g} < {prix:g})" for ligne, prix in baisses)))
        if self.chantrea_accord_employe_id and self._chantrea_au_dela_de_l_accord():
            ajouter("remise", self.env._("Discount or refund larger than what %(name)s approved (%(approved)s).",
                                        name=self.chantrea_accord_employe_id.name,
                                        approved=self.chantrea_accord_plafond or "?"))
        return anomalies

    def _chantrea_lots_au_dela_du_stock(self):
        """Lots vendus au-delà du stock de la caisse (D156) : vendus aussi par une autre caisse pendant une coupure,
        ou saisis à la main. La vente passe (D10), le stock devient négatif ; elle est signalée."""
        self.ensure_one()
        emplacement = self.config_id.picking_type_id.default_location_src_id
        lignes = self.lines.filtered(lambda l: l.qty > 0 and l.pack_lot_ids and l.product_id.chantrea_medicament)
        if not emplacement or not lignes:
            return []
        Lot = self.env["stock.lot"].sudo()
        vendus = defaultdict(float)
        for ligne in lignes:
            noms = [nom for nom in ligne.pack_lot_ids.mapped("lot_name") if nom]
            for nom in noms:
                # Lot de cette pharmacie (ou commun) : une autre pharmacie peut avoir un lot du même nom.
                trouves = Lot.search([("product_id", "=", ligne.product_id.id), ("name", "=", nom),
                                      ("company_id", "in", [False, self.company_id.id])])
                lot = (trouves.filtered(lambda l: l.company_id == self.company_id) or trouves)[:1]
                if lot:
                    vendus[lot] += ligne.qty / len(noms)
        if not vendus:
            return []
        en_stock = dict(self.env["stock.quant"].sudo()._read_group(
            [("lot_id", "in", [lot.id for lot in vendus]), ("location_id", "child_of", emplacement.id)],
            ["lot_id"], ["quantity:sum"]))
        # Sortie de stock faite à la réception (sinon à la clôture) : déjà déduite du stock lu.
        sortie_faite = any(p.state == "done" for p in self.sudo().picking_ids)
        textes = []
        for lot, quantite in vendus.items():
            stock = en_stock.get(lot, 0.0)
            reste = stock if sortie_faite else stock - quantite
            if reste < -1e-6:
                textes.append(self.env._("%(product)s: lot %(lot)s sold beyond the pharmacy's stock (%(missing)s "
                                         "missing).", product=lot.product_id.display_name, lot=lot.name,
                                         missing=round(min(-reste, quantite), 2)))
        return textes

    def _chantrea_reprises_sans_accord(self):
        """Médicaments ajoutés à une ordonnance déjà saisie dans la vente sans nouvel accord du pharmacien (D159) :
        par ordonnance (n°, prescripteur, date), une seule saisie couvre plusieurs médicaments, au plus le seuil
        réglé et jamais un stupéfiant ; chaque médicament en plus a sa saisie, approuvée par un pharmacien."""
        self.ensure_one()
        seuil = self.company_id.chantrea_ordonnance_reprise_max

        def normal(texte):
            return " ".join((texte or "").split()).lower()

        groupes = defaultdict(lambda: defaultdict(lambda: self.env["pos.order.line"]))
        for ligne in self.lines.filtered(lambda l: l.qty > 0 and l.chantrea_delivrance_id.type == "ordonnance"):
            delivrance = ligne.chantrea_delivrance_id
            cle = (normal(delivrance.numero_ordonnance), normal(delivrance.prescripteur_nom), delivrance.date_ordonnance)
            groupes[cle][delivrance] |= ligne
        textes = []
        for par_saisie in groupes.values():
            partagees = [lignes for lignes in par_saisie.values() if len(lignes) > 1]
            if not partagees:
                continue
            numero = next(iter(par_saisie)).numero_ordonnance or "?"
            for lignes in partagees:
                stupefiants = lignes.filtered(lambda l: l.product_id.chantrea_delivrance == "stupefiant")
                if stupefiants:
                    textes.append(self.env._(
                        "Prescription %(number)s: %(products)s (narcotic or psychotropic) shares one pharmacist's "
                        "approval with other medicines.", number=numero,
                        products=", ".join(stupefiants.product_id.mapped("display_name"))))
            plus = max(len(lignes) for lignes in partagees)
            if seuil and (plus > seuil or len(partagees) > 1):
                textes.append(self.env._(
                    "Prescription %(number)s: medicines added without the pharmacist approving again (more than "
                    "%(limit)s on one approval).", number=numero, limit=seuil))
        return textes

    def _chantrea_prix_baisses(self):
        """[(ligne, prix du tarif)] des lignes vendues sous le prix du tarif de la vente (0,5 % de marge)."""
        self.ensure_one()
        baisses = []
        for ligne in self.lines.filtered(lambda l: l.qty > 0 and not l.combo_parent_id
                                         and not getattr(l, "is_reward_line", False)):
            produit = ligne.product_id
            prix = (self.pricelist_id._get_product_price(produit, ligne.qty, currency=self.currency_id,
                                                         date=self.date_order)
                    if self.pricelist_id else produit.lst_price)
            if ligne.price_unit < prix * 0.995 - 0.0005:
                baisses.append((ligne, prix))
        return baisses

    def _chantrea_montant_retour(self):
        """Montant rendu, hors taxes : même calcul que la caisse (regles.js, plafondAccord)."""
        return sum(abs(l.qty) * l.price_unit * (1 - (l.discount or 0) / 100) for l in self.lines if l.qty < 0)

    def _chantrea_au_dela_de_l_accord(self):
        """Remise ou retour au-delà de ce que le pharmacien a approuvé (plafond signé par le jeton)."""
        self.ensure_one()
        try:
            remise, retour = (float(x) for x in (self.chantrea_accord_plafond or "").split("|"))
        except ValueError:
            return True  # caisse ancienne ou plafond illisible : à vérifier
        return (self.chantrea_remise_max_ligne > remise + 0.001
                or self._chantrea_montant_retour() > retour + 0.01)

    def _chantrea_accord_pharmacien(self):
        """Accord d'un pharmacien (D61), vérifié par le serveur ou, hors ligne, par le PIN de la caisse."""
        self.ensure_one()
        return bool(self.chantrea_accord_employe_id.chantrea_pharmacien)

    @api.model
    def _cron_chantrea_alerte_retours(self, jours=7):
        """Chaque semaine (D61) : un employé dont les retours dépassent le pourcentage réglé de ses ventes
        (et au moins deux retours) est signalé aux managers des pharmacies, sur la fiche de la pharmacie."""
        depuis = fields.Datetime.now() - timedelta(days=jours)
        commandes = self.search([("chantrea_pharmacie_id", "!=", False), ("employee_id", "!=", False),
                                 ("date_order", ">=", depuis), ("state", "in", ("paid", "done", "invoiced"))])
        managers = self.env.ref("chantrea_pharmacie.groupe_manager").sudo().all_user_ids.filtered(
            lambda u: u.active and not u.share)
        for (pharmacie, employe), groupe in commandes.grouped(lambda c: (c.chantrea_pharmacie_id, c.employee_id)).items():
            seuil = pharmacie.company_id.chantrea_retours_alerte
            retours = groupe.filtered("chantrea_est_retour")
            ventes = sum((groupe - retours).mapped("amount_total"))
            montant = -sum(retours.mapped("amount_total"))
            if not seuil or len(retours) < 2 or not ventes or montant / ventes * 100 <= seuil:
                continue
            for manager in managers.filtered(lambda u: pharmacie.company_id in u.company_ids):
                langue = self.with_context(lang=manager.lang or self.env.lang)
                pharmacie.sudo().activity_schedule(
                    "mail.mail_activity_data_todo", user_id=manager.id,
                    summary=langue.env._("Refunds of %(employee)s: %(share)s %% of their sales", employee=employe.name,
                                         share=round(montant / ventes * 100, 1)),
                    note=Markup("<p>%s</p>") % langue.env._(
                        "%(count)s refund(s) for %(amount)s in %(days)s days, against %(sales)s of sales (alert above "
                        "%(limit)s %%). See Reporting › Discounts and refunds.", count=len(retours), amount=montant,
                        days=jours, sales=ventes, limit=seuil))
            _logger.info("Pharmacie %s : retours de %s au-dessus du seuil (%.2f sur %.2f).", pharmacie.name,
                         employe.name, montant, ventes)

    def _chantrea_controler(self):
        """Signale les écarts sur la commande, chacun avec sa cause (D119). Plus d'activité par vente (D121) : la
        liste « Sales to check », le tableau de bord et le résumé quotidien les montrent."""
        # Textes dans la langue de celui qui les lira (le pharmacien responsable), pas dans celle de la
        # caisse qui a enregistré la vente.
        pharmacie = self.sudo().config_id.chantrea_pharmacie_id
        destinataire = pharmacie._destinataire_des_rappels()
        commande = self.sudo().with_context(lang=destinataire.lang or self.env.lang)
        anomalies = commande._chantrea_anomalies()
        if not anomalies:
            return
        commande.write({
            "chantrea_impliques_ids": [Command.set(commande._chantrea_utilisateurs_impliques().ids)],
            "chantrea_anomalie": "\n".join(anomalies), "chantrea_a_verifier": True,
            "chantrea_ecart_ids": [Command.clear()] + [
                Command.create({"cause": getattr(texte, "cause", "autre"), "texte": texte}) for texte in anomalies],
        })
        liste = Markup("<ul>%s</ul>") % Markup().join(Markup("<li>%s</li>") % a for a in anomalies)
        commande.message_post(body=Markup("%s%s") % (commande.env._("Pharmacy rules not met:"), liste))
        _logger.info("Vente %s (%s) : %d écart(s) aux règles de la pharmacie.",
                     commande.name, pharmacie.name, len(anomalies))

    # ------------------------------------------------------------------
    # Vérification (D120, D122)
    # ------------------------------------------------------------------
    # Retard compté depuis la réception de la vente par le serveur (create_date), pas depuis la date envoyée par la
    # caisse : une vente datée de 2099 n'était jamais en retard (audit du lot 31).
    @api.depends("chantrea_a_verifier", "chantrea_verifiee", "create_date")
    def _compute_chantrea_en_retard(self):
        maintenant = fields.Datetime.now()
        for commande in self:
            # sudo : la caisse relit la vente à la synchronisation, son utilisateur ne lit pas forcément la société mère.
            delai = commande.company_id.sudo().root_id.chantrea_verification_delai
            commande.chantrea_en_retard = bool(
                commande.chantrea_a_verifier and not commande.chantrea_verifiee and delai and commande.create_date
                and commande.create_date < maintenant - timedelta(days=delai))

    def _search_chantrea_en_retard(self, operator, value):
        if operator not in ("=", "!=") or not isinstance(value, bool):
            return NotImplemented
        delai = self.env.company.sudo().root_id.chantrea_verification_delai
        domaine = Domain.FALSE if not delai else Domain([
            ("chantrea_a_verifier", "=", True), ("chantrea_verifiee", "=", False),
            ("create_date", "<", fields.Datetime.now() - timedelta(days=delai))])
        return domaine if (operator == "=") == value else ~domaine

    def _chantrea_utilisateurs_impliques(self):
        """Utilisateurs qui ont fait la vente ou donné un accord : ils ne la vérifient pas (D120)."""
        self.ensure_one()
        commande = self.sudo()
        employes = (commande.employee_id | commande.chantrea_accord_employe_id | commande.chantrea_ci_employe_id
                    | commande.chantrea_delivrance_ids.employe_validateur_id)
        # Celui qui a envoyé la vente (create_uid, posé par l'ORM) et ceux vus au contrôle (audit du lot 31).
        return commande.user_id | employes.user_id | commande.create_uid | commande.chantrea_impliques_ids

    def _chantrea_peut_verifier(self, utilisateur):
        """Pharmacien responsable de la pharmacie de la vente, ou manager des pharmacies ; jamais celui qui a fait
        la vente ou donné un accord. Rend un message d'erreur, ou False si la vérification est permise."""
        self.ensure_one()
        _ = self.env._
        if utilisateur in self._chantrea_utilisateurs_impliques():
            return _("You made the sale %s or approved part of it: another manager checks it.", self.name)
        if utilisateur.has_group("chantrea_pharmacie.groupe_manager"):
            return False
        pharmacie = self.sudo().chantrea_pharmacie_id
        if pharmacie.pharmacien_responsable_id.user_id == utilisateur:
            return False
        return _("Only the responsible pharmacist of %(pharmacy)s or a manager checks the sale %(sale)s.",
                 pharmacy=pharmacie.name, sale=self.name)

    def action_chantrea_verifier(self):
        commandes = self.filtered(lambda c: c.chantrea_a_verifier and not c.chantrea_verifiee)
        if not commandes:
            raise UserError(self.env._("None of these sales is waiting to be checked."))
        return {
            "type": "ir.actions.act_window", "res_model": "chantrea.verification.vente", "view_mode": "form",
            "target": "new", "name": self.env._("Mark as checked"),
            "context": {"default_order_ids": [Command.set(commandes.ids)]},
        }

    def _chantrea_marquer_verifiees(self, conclusion, note):
        """Vérification enregistrée par le serveur, après contrôle des droits sur chaque vente."""
        utilisateur = self.env.user
        for commande in self:
            if not commande.chantrea_a_verifier or commande.chantrea_verifiee:  # pas réécrite (audit du lot 31)
                raise UserError(self.env._("The sale %s is not waiting to be checked.", commande.name))
            refus = commande._chantrea_peut_verifier(utilisateur)
            if refus:
                raise AccessError(refus)
        maintenant = fields.Datetime.now()
        self.sudo().write({"chantrea_verifiee": True, "chantrea_verifie_le": maintenant,
                           "chantrea_verifie_par_id": utilisateur.id, "chantrea_conclusion": conclusion,
                           "chantrea_verification_note": note})
        for commande in self.sudo():
            commande.message_post(body=self.env._(
                "Checked by %(user)s: %(conclusion)s. %(note)s", user=utilisateur.name,
                conclusion=dict(commande._fields["chantrea_conclusion"]._description_selection(self.env))[conclusion],
                note=note or ""))


class PosOrderLine(models.Model):
    # Posologie donnée au patient (lot 12, D63), saisie à la caisse.
    _name = "pos.order.line"
    _inherit = ["pos.order.line", "chantrea.posologie.mixin"]

    chantrea_delivrance_id = fields.Many2one(
        "chantrea.delivrance", string="Prescription / exception", index="btree_not_null", ondelete="set null")
    chantrea_alertes = fields.Text(
        string="Alerts confirmed", readonly=True,
        help="Contraindications and drug interactions shown at the till and confirmed before the sale.")
    # Contrôles confirmés à la caisse (lot 34, D149) : clés « i<interaction>:<médicament> », « age », « grossesse »,
    # « allaitement » ; le serveur compare avec ce que demande la vente.
    chantrea_controles = fields.Char(string="Checks confirmed (keys)", readonly=True, copy=False)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_delivrance_id", "chantrea_alertes", "chantrea_controles",
                                                        *CHAMPS_POSOLOGIE]

    def _chantrea_remise_soumise_accord(self):
        """Part de la remise de la ligne donnée à la caisse, soumise au plafond et à l'accord d'un pharmacien
        (D61) ; prolongé par le déstockage (lot 32)."""
        self.ensure_one()
        return self.discount

    def _chantrea_verifier_lien_delivrance(self, vals):
        """La délivrance d'une ligne est posée par la caisse, pendant la synchronisation (qui ne traite qu'une vente
        nouvelle ou en brouillon ; liens limités aux lignes et délivrances de la vente) : jamais rattachée ni
        détachée à la main (registre des stupéfiants, audit du lot 31)."""
        if "chantrea_delivrance_id" not in vals or self.env.su:
            return
        if not SYNCHRONISATION_CAISSE.get():
            raise AccessError(self.env._("The prescription of a sale line is recorded by the till."))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("chantrea_delivrance_id"):
                self._chantrea_verifier_lien_delivrance(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._chantrea_verifier_lien_delivrance(vals)
        return super().write(vals)

    @api.ondelete(at_uninstall=False)
    def _chantrea_garder_lignes_abandonnees(self):
        if not self.env.su and self.order_id.filtered("chantrea_abandon"):
            raise UserError(self.env._("The lines of an abandoned ticket are kept."))

    @api.model
    def get_existing_lots(self, company_id, config_id, product_id):
        """Lots disponibles : les lots rappelés et périmés sont écartés, les autres triés par date de
        péremption (le premier proposé est le premier à périmer, FEFO)."""
        lots = super().get_existing_lots(company_id, config_id, product_id)
        # Stock mis de côté (commande à distance prête, lot 34, D150) : déduit, le lot disparaît s'il ne reste rien.
        reserve = self.env["chantrea.stock.reserve"]._par_lot(self.env["pos.config"].browse(config_id).chantrea_pharmacie_id)
        if reserve:
            for lot in lots:
                lot["product_qty"] = lot.get("product_qty", 0.0) - reserve.get(lot["id"], 0.0)
            lots = [lot for lot in lots if lot["product_qty"] > 0]
        rappeles = set(self.env["stock.lot"].sudo().search(
            [("id", "in", [lot["id"] for lot in lots]), ("chantrea_rappele", "=", True)]).ids)
        lots = [lot for lot in lots if lot["id"] not in rappeles]
        if not self.env["product.product"].browse(product_id).use_expiration_date:
            return lots
        peremptions = {lot.id: lot.expiration_date
                       for lot in self.env["stock.lot"].sudo().browse([lot["id"] for lot in lots])}
        maintenant = fields.Datetime.now()
        disponibles = []
        for lot in lots:
            peremption = peremptions.get(lot["id"])
            if peremption and peremption < maintenant:
                continue
            lot["expiration_date"] = fields.Datetime.to_string(peremption) if peremption else False
            disponibles.append(lot)
        disponibles.sort(key=lambda lot: (lot["expiration_date"] or "9999", lot["name"]))
        return disponibles


class PosPayment(models.Model):
    _inherit = "pos.payment"

    def _chantrea_signaler_khqr(self):
        """Paiements KHQR introuvables ou non conformes (D60) : activité pour le pharmacien responsable."""
        super()._chantrea_signaler_khqr()
        for pharmacie, paiements in self.grouped(lambda p: p.pos_order_id.config_id.chantrea_pharmacie_id).items():
            if not pharmacie:
                continue
            pharmacie = pharmacie.sudo()
            destinataire = pharmacie._destinataire_des_rappels()
            langue = self.with_context(lang=destinataire.lang or self.env.lang)
            liste = Markup("<ul>%s</ul>") % Markup().join(
                Markup("<li>%s</li>") % langue.env._("%(order)s: %(amount)s, %(state)s", order=p.pos_order_id.name,
                                                     amount=p.amount, state=p.chantrea_khqr_etat) for p in paiements)
            pharmacie.activity_schedule(
                "mail.mail_activity_data_todo", user_id=destinataire.id,
                summary=langue.env._("%s KHQR payment(s) not found at Bakong", len(paiements)),
                note=Markup("<p>%s</p>%s") % (langue.env._(
                    "Confirmed by the cashier, but Bakong does not show them: check them in the banking app."), liste))
