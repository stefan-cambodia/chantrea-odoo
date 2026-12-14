"""Pastilles « Short expiry » (lot 32, D144) : une par boîte du lot, bilingues, date de péremption, ancien prix
barré, nouveau prix en dollars et en riels (taux et arrondi de la pharmacie, comme les étiquettes de rayon du lot 27),
sur la planche A4 de 3 × 8 du lot 27 ou une par page pour l'imprimante d'étiquettes ; à réimprimer à chaque palier."""
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_caisse.models.pos_config import arrondir_riels

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
PASTILLES_MAX = 1000  # par impression (mémoire du serveur, comme les étiquettes de rayon)
PAR_PAGE = 24


class ChantreaDestockagePastilles(models.TransientModel):
    _name = "chantrea.destockage.pastilles"
    _description = "Print short-expiry stickers"

    destockage_ids = fields.Many2many("chantrea.destockage", string="Short-expiry discounts", required=True)
    format = fields.Selection([("planche", "A4 sheet, 3 × 8 stickers"), ("etiquette", "Label printer, one per label")],
                              string="Format", required=True, default="planche")
    quantite = fields.Integer(string="Stickers per lot", default=0,
                              help="0: one per box of the lot in the sellable stock of the pharmacy (in its largest packaging).")

    def action_imprimer(self):
        self.ensure_one()
        if not self.env.su and not self.env.user.has_group(PHARMACIENS):
            raise AccessError(self.env._("Only a pharmacist prints the short-expiry stickers."))
        destockages = self.destockage_ids.filtered(lambda d: d.state == "en_cours")
        destockages.check_access("read")
        if not destockages:
            raise UserError(self.env._("Only the stickers of a short-expiry discount in progress are printed."))
        if self.quantite < 0:
            raise UserError(self.env._("The number of stickers cannot be negative."))
        quantites = {d.id: self.quantite or d._chantrea_boites() for d in destockages}
        if sum(quantites.values()) > PASTILLES_MAX:
            raise UserError(self.env._("At most %s stickers at a time.", PASTILLES_MAX))
        if not sum(quantites.values()):
            raise UserError(self.env._("No box of these lots is left in the sellable stock."))
        destockages.sudo().write({"pastilles_imprimees": True})
        rapport = ("chantrea_pharmacie_destockage.action_pastilles_planche" if self.format == "planche"
                   else "chantrea_pharmacie_destockage.action_pastilles_etiquette")
        return self.env.ref(rapport).report_action(destockages, data={
            "quantites": {str(cle): valeur for cle, valeur in quantites.items()}, "format": self.format})


class RapportPastilles(models.AbstractModel):
    _name = "report.chantrea_pharmacie_destockage.pastilles"
    _description = "Short-expiry stickers"

    @api.model
    def _chantrea_pastilles(self, destockages, quantites):
        Etiquettes = self.env["report.chantrea_pharmacie_prix.etiquettes_rayon"]
        pastilles = []
        for destockage in destockages.sudo().sorted(lambda d: (d.pharmacie_id.name, d.product_id.name or "")):
            pharmacie = destockage.pharmacie_id
            societe = pharmacie.company_id
            produit = destockage.product_id
            taux = Etiquettes._chantrea_taux(pharmacie)
            ancien = produit._chantrea_toutes_taxes(destockage.prix_public, societe)
            nouveau = produit._chantrea_toutes_taxes(destockage.prix_reduit, societe)
            nom = produit.with_context(lang="en_US").name
            nom_km = produit.with_context(lang="km_KH").name
            pastille = {
                "nom": nom, "nom_km": nom_km if nom_km != nom else "",
                "lot": destockage.lot_nom, "peremption": destockage.expiration_date.strftime("%d/%m/%Y"),
                "ancien": ancien, "nouveau": nouveau, "remise": round(destockage.remise),
                "riels": arrondir_riels(nouveau * taux, pharmacie.chantrea_arrondi_khr, "haut") if taux else 0,
                "devise": societe.currency_id, "pharmacie": pharmacie.name,
            }
            pastilles += [pastille] * int(quantites.get(str(destockage.id), quantites.get(destockage.id, 1)))
        return pastilles

    @api.model
    def _get_report_values(self, docids, data):
        data = data or {}
        quantites = data.get("quantites") or {str(i): 1 for i in docids or []}
        destockages = self.env["chantrea.destockage"].browse([int(i) for i in quantites]).exists()
        destockages.check_access("read")  # remises d'une pharmacie de l'utilisateur seulement
        # Quantités lues dans l'adresse du rapport : une quantité négative faisait passer la somme sous le plafond
        # et une autre énorme saturait le serveur (audit du lot 33).
        quantites = {str(cle): max(0, int(valeur)) for cle, valeur in quantites.items()}
        if sum(quantites.values()) > PASTILLES_MAX:
            raise UserError(self.env._("At most %s stickers at a time.", PASTILLES_MAX))
        pastilles = self._chantrea_pastilles(destockages, quantites)
        pages = [pastilles[i:i + PAR_PAGE] for i in range(0, len(pastilles), PAR_PAGE)]
        return {"pastilles": pastilles,
                "pages": [[page[i:i + 3] for i in range(0, len(page), 3)] for page in pages]}


class RapportPastillesPlanche(models.AbstractModel):
    _name = "report.chantrea_pharmacie_destockage.pastilles_planche"
    _inherit = "report.chantrea_pharmacie_destockage.pastilles"
    _description = "Short-expiry stickers (A4 sheet)"


class RapportPastillesEtiquette(models.AbstractModel):
    _name = "report.chantrea_pharmacie_destockage.pastilles_etiquette"
    _inherit = "report.chantrea_pharmacie_destockage.pastilles"
    _description = "Short-expiry stickers (label printer)"
