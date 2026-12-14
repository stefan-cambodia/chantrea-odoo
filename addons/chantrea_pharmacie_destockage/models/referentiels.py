"""Classe thérapeutique exclue du déstockage (lot 32, D139), réglée par un manager."""
from odoo import api, fields, models
from odoo.exceptions import AccessError

MANAGERS = "chantrea_pharmacie.groupe_manager"


class ChantreaPharmacieClasse(models.Model):
    _inherit = "chantrea.pharmacie.classe"

    chantrea_sans_destockage = fields.Boolean(
        string="No short-expiry discount",
        help="The medicines of this class (and of its sub-classes) never get a short-expiry discount.")

    def _chantrea_verifier_exclusion(self, vals):
        if "chantrea_sans_destockage" in vals and not self.env.su and not self.env.user.has_group(MANAGERS):
            raise AccessError(self.env._("Only a pharmacies manager excludes a class from short-expiry discounts."))

    def write(self, vals):
        self._chantrea_verifier_exclusion(vals)
        if set(vals) == {"chantrea_sans_destockage"} and not self.env.su:
            return super(ChantreaPharmacieClasse, self.sudo()).write(vals)
        return super().write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("chantrea_sans_destockage"):
                self._chantrea_verifier_exclusion(vals)
        return super().create(vals_list)

    def _chantrea_exclue_du_destockage(self):
        """Vrai si la classe ou une de ses parentes est exclue du déstockage."""
        classe = self.sudo()
        while classe:
            if classe.chantrea_sans_destockage:
                return True
            classe = classe.parent_id
        return False


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _chantrea_destockable(self):
        """Médicament « libre » ou « conseil » d'une classe non exclue, ou produit qui n'est pas un médicament
        (parapharmacie) ; jamais un médicament sur ordonnance ni un stupéfiant (D139)."""
        self.ensure_one()
        modele = self.sudo()
        if not modele.chantrea_medicament:
            return True
        if modele.chantrea_delivrance not in ("libre", "conseil") or modele.chantrea_antibiotique:
            return False
        return not modele.chantrea_classe_id._chantrea_exclue_du_destockage()
