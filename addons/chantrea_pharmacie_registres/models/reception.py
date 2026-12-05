"""Réception fournisseur contrôlée (lot 8, D46).

Sans saisie, Odoo date un nouveau lot du jour de la réception plus la « durée » du produit (0 par
défaut) : le lot naîtrait périmé, ou avec une date inventée. À la validation d'une réception d'un
fournisseur dans une pharmacie, chaque médicament doit donc avoir un lot et la date imprimée sur la
boîte ; un lot qui périme trop tôt n'entre qu'avec l'accord d'un pharmacien, tracé sur la réception.
"""
import json
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_pharmacie.models.outils import refuser_champs_serveur

_logger = logging.getLogger(__name__)

# Motifs d'un retour au fournisseur (D48), choisis dans l'assistant et gardés sur le transfert.
MOTIFS_RETOUR = [("expired", "Expired"), ("short", "Expires soon"), ("damaged", "Damaged"),
                 ("recall", "Recall by the manufacturer or the Ministry"), ("other", "Other")]


class StockPicking(models.Model):
    _inherit = "stock.picking"

    chantrea_reception_pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Receiving pharmacy", compute="_compute_chantrea_reception",
        help="Pharmacy receiving goods from a supplier.")
    chantrea_alerte_reception = fields.Text(string="Reception check", compute="_compute_chantrea_reception")
    chantrea_courtes_acceptees = fields.Text(
        string="Short-dated lots accepted", readonly=True, copy=False,
        help="Lots accepted by a pharmacist despite a short shelf life (technical: product, lot, date).")
    chantrea_courtes_acceptees_par = fields.Many2one("res.users", string="Short-dated lots accepted by",
                                                     readonly=True, copy=False)
    # Retour au fournisseur (D48) : motif choisi dans l'assistant.
    chantrea_retour_motif = fields.Selection(MOTIFS_RETOUR, string="Return reason", readonly=True, copy=False)

    def _chantrea_reception_pharmacie(self):
        """Pharmacie qui reçoit d'un fournisseur ce transfert, ou rien."""
        self.ensure_one()
        if self.picking_type_code != "incoming" or self.location_id.usage != "supplier":
            return self.env["chantrea.pharmacie"]
        entrepot = self.location_dest_id.warehouse_id
        return entrepot and self.env["chantrea.pharmacie"].sudo().with_context(active_test=False).search(
            [("warehouse_id", "=", entrepot.id)], limit=1)

    def _chantrea_lignes_medicaments(self):
        return self.move_line_ids.filtered(
            lambda ml: ml.product_id.product_tmpl_id.chantrea_medicament and ml.quantity > 0
            and ml.move_id.state not in ("done", "cancel"))

    @staticmethod
    def _chantrea_cle(ligne):
        # La quantité en fait partie : un accord pour 2 boîtes ne vaut pas pour 200 (audit du lot 16).
        return (f"{ligne.product_id.id}|{ligne.lot_id.name or ligne.lot_name or ''}|{ligne.expiration_date or ''}"
                f"|{ligne.quantity}")

    # Accord du pharmacien : écrit seulement par action_chantrea_accepter_courtes (audit du lot 16).
    _CHANTREA_CHAMPS_SERVEUR = ("chantrea_courtes_acceptees", "chantrea_courtes_acceptees_par")

    @api.model_create_multi
    def create(self, vals_list):
        for valeurs in vals_list:
            refuser_champs_serveur(self, valeurs, self._CHANTREA_CHAMPS_SERVEUR)
        return super().create(vals_list)

    def write(self, vals):
        refuser_champs_serveur(self, vals, self._CHANTREA_CHAMPS_SERVEUR)
        return super().write(vals)

    def _chantrea_controle_reception(self):
        """(refus, courtes) : lignes refusées avec leur motif, lignes à péremption courte non acceptées."""
        self.ensure_one()
        maintenant = fields.Datetime.now()
        jours = self.company_id.chantrea_reception_duree_min
        acceptees = set(json.loads(self.chantrea_courtes_acceptees or "[]"))
        refus, courtes = [], []
        for ligne in self._chantrea_lignes_medicaments():
            lot = ligne.lot_id.name or ligne.lot_name
            if not lot:
                continue  # Odoo refuse déjà une ligne sans lot
            nom = f"{ligne.product_id.display_name}, lot {lot}"
            if not ligne.expiration_date or ligne.expiration_date <= maintenant:
                refus.append((ligne, nom))
            elif jours and ligne.expiration_date < fields.Datetime.add(maintenant, days=jours) \
                    and self._chantrea_cle(ligne) not in acceptees:
                courtes.append((ligne, nom))
        return refus, courtes

    @api.depends("picking_type_id", "location_id", "location_dest_id", "move_line_ids.lot_name",
                 "move_line_ids.lot_id", "move_line_ids.expiration_date", "move_line_ids.quantity",
                 "chantrea_courtes_acceptees", "state")
    def _compute_chantrea_reception(self):
        for transfert in self:
            pharmacie = transfert._chantrea_reception_pharmacie() if transfert.state not in ("done", "cancel") else False
            transfert.chantrea_reception_pharmacie_id = pharmacie
            transfert.chantrea_alerte_reception = False
            if not pharmacie:
                continue
            refus, courtes = transfert._chantrea_controle_reception()
            lignes = []
            if refus:
                lignes.append(self.env._("Expiry date missing or past (enter the date printed on the box): %s",
                                         "; ".join(nom for _l, nom in refus)))
            if courtes:
                lignes.append(self.env._("Expires within %(days)s days, a pharmacist must accept: %(lots)s",
                                         days=transfert.company_id.chantrea_reception_duree_min,
                                         lots="; ".join(nom for _l, nom in courtes)))
            transfert.chantrea_alerte_reception = "\n".join(lignes) or False

    def _sanity_check(self, separate_pickings=True):
        super()._sanity_check(separate_pickings=separate_pickings)
        self._chantrea_verifier_reception()

    def _action_done(self):
        # Odoo saute _sanity_check quand le contexte contient skip_sanity_check (fourni par l'appelant) :
        # le contrôle est refait ici, où il ne peut pas être évité (audit du lot 16).
        self._chantrea_verifier_reception()
        return super()._action_done()

    def _chantrea_verifier_reception(self):
        for transfert in self:
            if not transfert._chantrea_reception_pharmacie():
                continue
            refus, courtes = transfert._chantrea_controle_reception()
            if refus:
                raise UserError(self.env._(
                    "%(picking)s: enter the expiry date printed on the box. Missing, or not after today, for: "
                    "%(lots)s. An expired lot cannot be received.",
                    picking=transfert.name, lots="; ".join(nom for _l, nom in refus)))
            if courtes:
                raise UserError(self.env._(
                    "%(picking)s: these lots expire within %(days)s days: %(lots)s. A pharmacist must accept "
                    "them (button « Accept short-dated lots »), or remove them from the reception.",
                    picking=transfert.name, days=transfert.company_id.chantrea_reception_duree_min,
                    lots="; ".join(nom for _l, nom in courtes)))

    def _check_expired_lots(self):
        # Un retour au fournisseur sort justement des lots périmés : pas d'écran de confirmation
        # (qui proposerait de les retirer du transfert).
        return super()._check_expired_lots().filtered(lambda transfert: transfert.location_dest_id.usage != "supplier")

    def action_chantrea_scanner(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "chantrea.reception.scan", "view_mode": "form",
                "target": "new", "name": self.env._("Scan boxes"), "context": {"default_picking_id": self.id}}

    def action_chantrea_accepter_courtes(self):
        """Un pharmacien accepte les lots à péremption courte de la réception, tels qu'ils sont :
        un lot ajouté ou une date changée ensuite demande un nouvel accord."""
        if not (self.env.su or self.env.user.has_group("chantrea_pharmacie.groupe_pharmacien")):
            raise AccessError(self.env._("Only a pharmacist can accept short-dated lots."))
        self.check_access("write")
        for transfert in self:
            _refus, courtes = transfert._chantrea_controle_reception()
            if not courtes:
                continue
            acceptees = set(json.loads(transfert.chantrea_courtes_acceptees or "[]"))
            acceptees |= {self._chantrea_cle(ligne) for ligne, _nom in courtes}
            transfert.sudo().write({"chantrea_courtes_acceptees": json.dumps(sorted(acceptees)),
                                    "chantrea_courtes_acceptees_par": self.env.user.id})
            transfert.message_post(body=self.env._(
                "Short-dated lots accepted by %(user)s: %(lots)s",
                user=self.env.user.name,
                lots="; ".join(f"{nom} ({ligne.expiration_date:%d/%m/%Y})" for ligne, nom in courtes)))
            _logger.info("Réception %s : %d lot(s) à péremption courte acceptés par %s.",
                         transfert.name, len(courtes), self.env.user.login)
        return True
