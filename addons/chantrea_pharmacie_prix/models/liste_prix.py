"""Historique des règles de liste de prix (audit du lot 31, R14) : les remises et prix d'une liste de prix (tarif
d'une pharmacie, tarif pro) changent le prix payé sans passer par le prix public ; chaque création, modification,
suppression ou archivage est gardé, avec la règle avant et après et son auteur."""
from odoo import api, fields, models
from odoo.exceptions import AccessError

ACTIONS = [
    ("creee", "Rule created"),
    ("modifiee", "Rule changed"),
    ("supprimee", "Rule deleted"),
    ("archivee", "Pricelist archived"),
    ("reactivee", "Pricelist restored"),
]


class ChantreaPrixRegleHistorique(models.Model):
    _name = "chantrea.prix.regle.historique"
    _description = "Pricelist rule history"
    _order = "create_date desc, id desc"
    _rec_name = "liste"

    create_date = fields.Datetime(string="Date", readonly=True)
    pricelist_id = fields.Many2one("product.pricelist", string="Pricelist", readonly=True, ondelete="set null",
                                   index=True)
    liste = fields.Char(string="Pricelist name", readonly=True,
                        help="Name of the pricelist when the rule changed, kept if the pricelist is deleted.")
    company_id = fields.Many2one("res.company", string="Company", readonly=True, index=True)
    action = fields.Selection(ACTIONS, string="Action", required=True, readonly=True)
    regle = fields.Char(string="Applies to", readonly=True)
    avant = fields.Char(string="Before", readonly=True)
    apres = fields.Char(string="After", readonly=True)
    user_id = fields.Many2one("res.users", string="Changed by", readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(self.env._("The price history is written by the application."))
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su:
            raise AccessError(self.env._("The price history is written by the application."))
        return super().write(vals)

    @api.model
    def _noter(self, lignes):
        if lignes:
            self.sudo().create([dict(ligne, user_id=self.env.uid) for ligne in lignes])


class ProductPricelistItem(models.Model):
    _inherit = "product.pricelist.item"

    def _chantrea_resume(self):
        """« 10% discount », « $ 1.50 », avec la quantité minimale et les dates s'il y en a."""
        self.ensure_one()
        morceaux = [self.price or ""]
        if self.min_quantity > 1:
            morceaux.append(self.env._("from %s units", f"{self.min_quantity:g}"))
        if self.date_start or self.date_end:
            debut, fin = (f"{d:%d/%m/%Y}" if d else "…" for d in (self.date_start, self.date_end))
            morceaux.append(f"{debut} → {fin}")
        return " · ".join(m for m in morceaux if m)

    def _chantrea_ligne(self, action, avant=False, apres=False):
        liste = self.pricelist_id
        return {"pricelist_id": liste.id, "liste": liste.display_name, "company_id": liste.company_id.id,
                "action": action, "regle": self.name, "avant": avant, "apres": apres}

    @api.model_create_multi
    def create(self, vals_list):
        regles = super().create(vals_list)
        self.env["chantrea.prix.regle.historique"]._noter(
            [regle._chantrea_ligne("creee", apres=regle._chantrea_resume()) for regle in regles])
        return regles

    def write(self, vals):
        avant = {regle.id: (regle.name, regle._chantrea_resume()) for regle in self}
        resultat = super().write(vals)
        lignes = []
        for regle in self:
            ancien_nom, ancien = avant[regle.id]
            nouveau = regle._chantrea_resume()
            if (ancien_nom, ancien) != (regle.name, nouveau):
                ligne = regle._chantrea_ligne("modifiee", avant=ancien, apres=nouveau)
                if ancien_nom != regle.name:
                    ligne["regle"] = f"{ancien_nom} → {regle.name}"
                lignes.append(ligne)
        self.env["chantrea.prix.regle.historique"]._noter(lignes)
        return resultat

    def unlink(self):
        self.env["chantrea.prix.regle.historique"]._noter(
            [regle._chantrea_ligne("supprimee", avant=regle._chantrea_resume()) for regle in self])
        return super().unlink()


class ProductPricelist(models.Model):
    _inherit = "product.pricelist"

    def write(self, vals):
        changees = self.filtered(lambda liste: liste.active != bool(vals["active"])) if "active" in vals else self.browse()
        resultat = super().write(vals)
        self.env["chantrea.prix.regle.historique"]._noter([{
            "pricelist_id": liste.id, "liste": liste.display_name, "company_id": liste.company_id.id,
            "action": "reactivee" if liste.active else "archivee", "regle": self.env._("All rules"),
        } for liste in changees])
        return resultat

    def unlink(self):
        # Les règles partent avec la liste par la base (ondelete cascade), sans passer par leur unlink.
        self.item_ids.unlink()
        return super().unlink()
