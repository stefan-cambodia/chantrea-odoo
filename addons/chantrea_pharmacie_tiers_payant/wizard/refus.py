"""Refus par l'organisme de ventes d'un bordereau (lot 17, D87), au choix du manager : la somme est reprise sur le
patient (il la doit) ou passée en perte. Une écriture par vente transfère la créance de l'organisme, rapprochée de
sa ligne : l'organisme ne la doit plus."""
import logging

from odoo import fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)


class ChantreaTiersRefus(models.TransientModel):
    _name = "chantrea.tiers.refus"
    _description = "Third-party refusal"

    prise_ids = fields.Many2many("chantrea.prise.en.charge", string="Refused sales",
                                 domain="[('state', 'in', ('a_facturer', 'facture'))]")
    type = fields.Selection([("patient", "Charge it to the patient"), ("perte", "Write it off")], string="What to do",
                            required=True, default="patient")
    motif = fields.Text(string="Reason given by the payer", required=True)

    def action_refuser(self):
        self.ensure_one()
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_manager")):
            raise AccessError(self.env._("Only a pharmacies manager can record a refusal of a third-party payer."))
        prises = self.prise_ids
        if not prises:
            raise UserError(self.env._("Choose the refused sales."))
        prises.check_access("read")
        for prise in prises.sudo():
            if prise.state not in ("a_facturer", "facture") or not prise.ligne_id:
                raise UserError(self.env._("%s cannot be refused: its session is not closed, or it is already paid "
                                           "or refused.", prise.order_id.name))
            if self.type == "patient" and not prise.partner_id:
                raise UserError(self.env._("%s has no patient to charge.", prise.order_id.name))
            mouvement = self._ecriture(prise)
            (mouvement.line_ids.filtered(lambda l: l.account_id == prise.ligne_id.account_id
                                         and l.partner_id == prise.ligne_id.partner_id) | prise.ligne_id).reconcile()
            prise.write({"refus_type": self.type, "motif_refus": self.motif, "refus_move_id": mouvement.id,
                         "refuse_par_id": self.env.uid})
            texte = (self.env._("Refused by %(payer)s, charged to the patient: %(reason)s", payer=prise.tiers_id.name,
                                reason=self.motif) if self.type == "patient" else
                     self.env._("Refused by %(payer)s, written off: %(reason)s", payer=prise.tiers_id.name,
                                reason=self.motif))
            prise.message_post(body=texte)
            if prise.bordereau_id:
                prise.bordereau_id.message_post(body=f"{prise.order_id.name} : {texte}")
            _logger.info("Prise en charge %s refusée par %s (%s) : %s.", prise.order_id.name, prise.tiers_id.name,
                         self.type, self.env.user.login)
        return {"type": "ir.actions.act_window_close"}

    def _ecriture(self, prise):
        """Écriture qui solde la créance de l'organisme : au débit du patient ou de la perte."""
        societe = prise.company_id
        journal = self.env["account.journal"].sudo().search(
            [("type", "=", "general"), *self.env["account.journal"]._check_company_domain(societe)], limit=1)
        if not journal:
            raise UserError(self.env._("No miscellaneous journal for %s.", societe.name))
        # Ce qui reste dû par l'organisme (une créance en partie payée n'est reprise que pour le reste).
        montant = prise.ligne_id.amount_residual
        if self.type == "patient":
            patient = prise.partner_id.commercial_partner_id
            debit = {"account_id": patient.with_company(societe).property_account_receivable_id.id,
                     "partner_id": patient.id}
        else:
            compte = societe.root_id.chantrea_tiers_compte_perte_id
            if not compte:
                raise UserError(self.env._("Choose the account for third-party refusals written off in the settings "
                                           "(Pharmacies › Configuration › Settings)."))
            debit = {"account_id": compte.id, "partner_id": prise.partner_id.commercial_partner_id.id or False}
        libelle = self.env._("%(sale)s refused by %(payer)s", sale=prise.order_id.name, payer=prise.tiers_id.name)
        mouvement = self.env["account.move"].sudo().with_company(societe).create({
            "move_type": "entry", "journal_id": journal.id, "date": fields.Date.context_today(self), "ref": libelle,
            "company_id": societe.id,
            "line_ids": [
                (0, 0, {**debit, "name": libelle, "debit": montant if montant > 0 else 0.0,
                        "credit": -montant if montant < 0 else 0.0}),
                (0, 0, {"account_id": prise.ligne_id.account_id.id, "partner_id": prise.ligne_id.partner_id.id,
                        "name": libelle, "debit": -montant if montant < 0 else 0.0,
                        "credit": montant if montant > 0 else 0.0}),
            ],
        })
        mouvement.action_post()
        return mouvement
