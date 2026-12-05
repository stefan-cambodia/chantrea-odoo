"""Factures et avoirs envoyés à CamInv (lot 18, D94).

Concernés : factures et avoirs clients validés d'une société connectée à CamInv, dont le client a un numéro de TVA
(B2B, B2G). Les ventes de caisse aux patients (B2C) ne le sont pas. À la validation, la facture est « à envoyer » ;
une tâche planifiée (15 min) envoie les factures en attente et relève les statuts. Une facture envoyée ne se remet
pas en brouillon : CamInv ne permet ni de supprimer ni de modifier, on fait un avoir.
"""
import base64
import logging

from odoo import api, fields, models, modules
from odoo.exceptions import AccessError, UserError

from . import ubl
from .client import ClientCamInv, ErreurCamInv

_logger = logging.getLogger(__name__)
PAR_ENVOI = 20
PAR_STATUT = 50  # statuts demandés à la main en une fois
# Écrits par l'envoi et le relevé seulement (audit du lot 20, F1) : un appel direct ne marque pas une facture
# « envoyée » ni ne change le lien du QR de vérification imprimé pour le client.
CHAMPS_SERVEUR = ("chantrea_caminv_etat", "chantrea_caminv_statut", "chantrea_caminv_document_id",
                  "chantrea_caminv_lien", "chantrea_caminv_message", "chantrea_caminv_envoye_le")


class AccountMove(models.Model):
    _inherit = "account.move"

    chantrea_caminv_etat = fields.Selection(
        [("a_envoyer", "To send"), ("envoye", "Sent"), ("refuse", "Refused by CamInv")],
        string="CamInv", copy=False, readonly=True, tracking=True, index="btree_not_null")
    chantrea_caminv_statut = fields.Char(string="CamInv status", copy=False, readonly=True, tracking=True,
                                         help="Status on CamInv: VALID, DELIVERED, ACCEPTED, REJECTED, PAID…")
    chantrea_caminv_document_id = fields.Char(string="CamInv document", copy=False, readonly=True, index=True,
                                              tracking=True)
    chantrea_caminv_lien = fields.Char(string="CamInv verification link", copy=False, readonly=True, tracking=True)
    chantrea_caminv_message = fields.Text(string="CamInv message", copy=False, readonly=True)
    chantrea_caminv_envoye_le = fields.Datetime(string="Sent to CamInv on", copy=False, readonly=True)

    def _chantrea_caminv_concernee(self):
        """Facture ou avoir client validé, société connectée, client avec numéro de TVA (D94)."""
        self.ensure_one()
        return (self.move_type in ("out_invoice", "out_refund") and self.state == "posted"
                and self.company_id.chantrea_caminv_actif
                and bool(self.partner_id.commercial_partner_id.vat))

    def _chantrea_caminv_refuser_champs(self, valeurs):
        if not self.env.su and any(champ in valeurs for champ in CHAMPS_SERVEUR):
            raise AccessError(self.env._("The CamInv fields are written by the sending to CamInv only."))

    @api.model_create_multi
    def create(self, vals_list):
        for valeurs in vals_list:
            self._chantrea_caminv_refuser_champs(valeurs)
        return super().create(vals_list)

    def write(self, vals):
        self._chantrea_caminv_refuser_champs(vals)
        # Ni brouillon ni annulation pour une facture envoyée, même par écriture directe de l'état (F2).
        if vals.get("state", "posted") != "posted" and self.filtered("chantrea_caminv_document_id"):
            raise UserError(self.env._("An invoice sent to CamInv cannot be changed or deleted: issue a credit note."))
        return super().write(vals)

    def _need_cancel_request(self):
        # Crochet d'Odoo : masque « Reset to Draft » et le refuse (F2).
        return super()._need_cancel_request() or bool(self.chantrea_caminv_document_id)

    def unlink(self):
        if self.filtered("chantrea_caminv_document_id"):
            raise UserError(self.env._("An invoice sent to CamInv cannot be changed or deleted: issue a credit note."))
        return super().unlink()

    def _post(self, soft=True):
        resultat = super()._post(soft=soft)
        for facture in resultat.filtered(lambda m: not m.chantrea_caminv_etat):
            if facture._chantrea_caminv_concernee():
                facture.sudo().chantrea_caminv_etat = "a_envoyer"
        return resultat

    def button_draft(self):
        if self.filtered("chantrea_caminv_document_id"):
            raise UserError(self.env._("An invoice sent to CamInv cannot be changed or deleted: issue a credit note."))
        self.filtered(lambda m: m.chantrea_caminv_etat in ("a_envoyer", "refuse")).sudo().write(
            {"chantrea_caminv_etat": False, "chantrea_caminv_message": False})
        return super().button_draft()

    # ------------------------------------------------------------------
    # Envoi
    # ------------------------------------------------------------------
    def action_chantrea_caminv_envoyer(self):
        """Bouton : envoie tout de suite (ou renvoie une facture refusée, une fois corrigée par un avoir…)."""
        self.check_access("write")
        factures = self.filtered(lambda m: m._chantrea_caminv_concernee() and not m.chantrea_caminv_document_id
                                 and m.chantrea_caminv_etat in (False, "a_envoyer", "refuse"))
        if not factures:
            raise UserError(self.env._("Nothing to send to CamInv: only posted customer invoices and credit notes of "
                                       "customers with a VAT number, not sent yet."))
        factures.sudo()._chantrea_caminv_envoyer()
        return True

    def _chantrea_caminv_envoyer(self):
        """Envoie les factures par société, par lots ; chaque facture garde le résultat (document ou message)."""
        for societe, groupe in self.grouped(lambda m: m.company_id.root_id).items():
            client = ClientCamInv(societe)
            for debut in range(0, len(groupe), PAR_ENVOI):
                # Une facture dont l'UBL ne se construit pas (caractère interdit…) est refusée seule (F4).
                lot, documents = self.browse(), []
                for facture in groupe[debut:debut + PAR_ENVOI]:
                    try:
                        documents.append(ubl.document(facture))
                        lot |= facture
                    except Exception as erreur:  # noqa: BLE001 — n'arrête pas l'envoi des autres factures
                        _logger.warning("CamInv : UBL de %s impossible : %s", facture.name, erreur)
                        facture.write({"chantrea_caminv_etat": "refuse", "chantrea_caminv_message": self.env._(
                            "The invoice could not be converted for CamInv: %s", erreur)})
                if not documents:
                    continue
                valides, refuses = client.soumettre(documents)
                for index, facture in enumerate(lot):
                    if index in valides:
                        resultat = valides[index]
                        facture.write({
                            "chantrea_caminv_etat": "envoye", "chantrea_caminv_statut": "VALID",
                            "chantrea_caminv_document_id": resultat.get("document_id"),
                            "chantrea_caminv_lien": resultat.get("verification_link"),
                            "chantrea_caminv_message": False, "chantrea_caminv_envoye_le": fields.Datetime.now(),
                        })
                        self.env["ir.attachment"].create({
                            "name": f"{facture.name.replace('/', '_')}_caminv.xml", "res_model": facture._name,
                            "res_id": facture.id, "mimetype": "application/xml",
                            "datas": base64.b64encode(documents[index][1])})
                    else:
                        facture.write({"chantrea_caminv_etat": "refuse",
                                       "chantrea_caminv_message": refuses.get(index) or
                                       self.env._("No answer from CamInv for this document.")})
                        facture.message_post(body=self.env._("Refused by CamInv: %s", facture.chantrea_caminv_message))
                # Documents créés sur CamInv : enregistrés tout de suite, sinon une erreur plus loin les ferait
                # renvoyer en double.
                self._chantrea_caminv_valider_transaction()

    def _chantrea_caminv_valider_transaction(self):
        if not modules.module.current_test:  # comme account : pas de commit pendant un test
            self.env.cr.commit()

    # ------------------------------------------------------------------
    # Statuts
    # ------------------------------------------------------------------
    def action_chantrea_caminv_statut(self):
        # Ceux qui peuvent envoyer (F5) ; quelques factures à la fois (un appel à CamInv chacune).
        self.check_access("write")
        factures = self.filtered("chantrea_caminv_document_id")
        if len(factures) > PAR_STATUT:
            raise UserError(self.env._("Ask CamInv for at most %s invoices at once.", PAR_STATUT))
        for facture in factures.sudo():
            detail = ClientCamInv(facture.company_id).detail(facture.chantrea_caminv_document_id)
            if detail.get("status"):
                facture.chantrea_caminv_statut = detail["status"]
        return True

    @api.model
    def _chantrea_caminv_relever(self, societe):
        """Statuts des documents modifiés depuis le dernier relevé (documents envoyés par la société)."""
        client = ClientCamInv(societe)
        maintenant = fields.Datetime.now()
        changements = client.releve(societe.chantrea_caminv_derniere_releve)
        ids = {c.get("document_id") for c in changements if c.get("type", "SEND") == "SEND"}
        for facture in self.sudo().search([("chantrea_caminv_document_id", "in", list(ids)),
                                           ("company_id", "child_of", societe.id)]):
            detail = client.detail(facture.chantrea_caminv_document_id)
            if detail.get("status") and detail["status"] != facture.chantrea_caminv_statut:
                facture.chantrea_caminv_statut = detail["status"]
        societe.sudo().chantrea_caminv_derniere_releve = maintenant

    @api.model
    def _chantrea_caminv_cron(self):
        """Toutes les 15 min : factures en attente envoyées, statuts relevés, société par société (une erreur
        n'arrête pas les autres)."""
        societes = self.env["res.company"].sudo().search([("parent_id", "=", False)]).filtered(
            "chantrea_caminv_actif")
        for societe in societes:
            en_attente = self.sudo().search([("chantrea_caminv_etat", "=", "a_envoyer"),
                                             ("company_id", "child_of", societe.id)], limit=200)
            en_attente = en_attente.filtered(lambda m: m._chantrea_caminv_concernee())  # F3
            for etape in (en_attente._chantrea_caminv_envoyer, lambda: self._chantrea_caminv_relever(societe)):
                try:
                    etape()
                except (ErreurCamInv, UserError) as erreur:  # serveur injoignable, refus, connexion à refaire
                    _logger.warning("CamInv, %s : %s", societe.name, erreur)
                except Exception:  # F4 : une erreur imprévue n'arrête ni les autres sociétés ni la tâche
                    if modules.module.current_test:
                        raise
                    _logger.exception("CamInv, %s : erreur imprévue", societe.name)
                    self.env.cr.rollback()
