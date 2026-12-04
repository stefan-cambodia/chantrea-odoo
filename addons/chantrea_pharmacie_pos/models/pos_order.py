import logging

from markupsafe import Markup

from odoo import api, fields, models
from odoo.fields import Command

from .chantrea_delivrance import SYNCHRONISATION_CAISSE

_logger = logging.getLogger(__name__)

DELIVRANCES_CONTROLEES = ("ordonnance", "stupefiant")


class PosOrder(models.Model):
    _inherit = "pos.order"

    chantrea_delivrance_ids = fields.One2many(
        "chantrea.delivrance", "order_id", string="Prescriptions and exceptions")
    chantrea_anomalie = fields.Text(
        string="Pharmacy check", readonly=True, copy=False,
        help="Pharmacy rules not met by this sale, found when it reached the server (for instance a "
             "sale made offline). The sale is kept; the responsible pharmacist is notified.")
    chantrea_a_verifier = fields.Boolean(string="To check", readonly=True, copy=False, index=True)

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
        jeton = SYNCHRONISATION_CAISSE.set(True)
        try:
            return super()._process_order(order, existing_order)
        finally:
            SYNCHRONISATION_CAISSE.reset(jeton)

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
        """Règles de la pharmacie que la vente ne respecte pas (textes à afficher)."""
        self.ensure_one()
        anomalies = []
        controle_visa = self.company_id.chantrea_controle_visa
        for ligne in self.lines.filtered(lambda l: l.product_id.chantrea_medicament and l.qty > 0):
            produit = ligne.product_id
            nom = produit.display_name
            delivrance = ligne.chantrea_delivrance_id
            exigence = self._chantrea_exigence(produit)
            if exigence == "obligatoire" and not delivrance:
                anomalies.append(self.env._("%s: prescription medicine sold without a prescription "
                                            "or an approved exception.", nom))
            if (delivrance.type == "derogation" and produit.chantrea_delivrance == "stupefiant"
                    and self.company_id.chantrea_stupefiant_ordonnance):
                anomalies.append(self.env._("%s: narcotic or psychotropic sold on an exception.", nom))
            if delivrance:
                if not delivrance.employe_validateur_id.chantrea_pharmacien:
                    anomalies.append(self.env._("%s: dispensing not approved by a pharmacist.", nom))
                elif (self.company_id.chantrea_validation_serveur != "non"
                      and not delivrance.sudo().validation_verifiee):
                    anomalies.append(self.env._("%(product)s: approved by %(pharmacist)s without the server checking "
                                                "their validation code (offline, or no code).", product=nom,
                                                pharmacist=delivrance.employe_validateur_id.name))
                if delivrance.type == "ordonnance" and not (
                        delivrance.numero_ordonnance and delivrance.prescripteur_nom and delivrance.date_ordonnance):
                    anomalies.append(self.env._("%s: incomplete prescription.", nom))
                if delivrance.type == "derogation" and not delivrance.motif_derogation:
                    anomalies.append(self.env._("%s: exception without a reason.", nom))
            if controle_visa == "blocage" and produit.chantrea_etat_visa != "valide":
                anomalies.append(self.env._("%s: sold without a valid Ministry registration (visa).", nom))
            for nom_lot in ligne.pack_lot_ids.mapped("lot_name"):
                lot = self.env["stock.lot"].search(
                    [("product_id", "=", produit.id), ("name", "=", nom_lot)], limit=1)
                if not lot:
                    anomalies.append(self.env._("%(product)s: unknown lot %(lot)s.", product=nom, lot=nom_lot))
                elif lot.expiration_date and lot.expiration_date < self.date_order:
                    anomalies.append(self.env._("%(product)s: lot %(lot)s was expired when sold.",
                                                product=nom, lot=nom_lot))
                if lot.chantrea_rappele:
                    anomalies.append(self.env._("%(product)s: lot %(lot)s is recalled. Tell the customer to bring "
                                                "it back.", product=nom, lot=nom_lot))
        return anomalies

    def _chantrea_controler(self):
        """Signale les écarts sur la commande et au pharmacien responsable."""
        commande = self.sudo()
        anomalies = commande._chantrea_anomalies()
        if not anomalies:
            return
        commande.write({"chantrea_anomalie": "\n".join(anomalies), "chantrea_a_verifier": True})
        liste = Markup("<ul>%s</ul>") % Markup().join(Markup("<li>%s</li>") % a for a in anomalies)
        commande.message_post(body=Markup("%s%s") % (self.env._("Pharmacy rules not met:"), liste))
        # Les commandes de caisse n'ont pas d'activités : rappel sur la fiche de la pharmacie.
        pharmacie = commande.config_id.chantrea_pharmacie_id
        pharmacie.activity_schedule(
            "mail.mail_activity_data_todo",
            summary=self.env._("Check the sale %s", commande.name),
            note=Markup("%s%s") % (commande._get_html_link(), liste),
            user_id=pharmacie._destinataire_des_rappels().id,
        )
        _logger.info("Vente %s (%s) : %d écart(s) aux règles de la pharmacie.",
                     commande.name, pharmacie.name, len(anomalies))


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    chantrea_delivrance_id = fields.Many2one(
        "chantrea.delivrance", string="Prescription / exception", index="btree_not_null", ondelete="set null")

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_delivrance_id"]

    @api.model
    def get_existing_lots(self, company_id, config_id, product_id):
        """Lots disponibles : les lots rappelés et périmés sont écartés, les autres triés par date de
        péremption (le premier proposé est le premier à périmer, FEFO)."""
        lots = super().get_existing_lots(company_id, config_id, product_id)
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
