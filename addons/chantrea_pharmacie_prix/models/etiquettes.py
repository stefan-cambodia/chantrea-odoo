"""Étiquettes de rayon des pharmacies (lot 27, D131) : planche A4 de 3 × 8 étiquettes (70 × 37 mm), nom en anglais
et en khmer, dosage et forme, prix payé par le client en dollars et en riels (taux et arrondi de la pharmacie),
code-barres. Format ajouté à l'assistant natif « Print Labels »."""
from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.chantrea_caisse.models.pos_config import arrondir_riels

FORMAT = "chantrea_3x8"
PAR_PAGE = 24
ETIQUETTES_MAX = 1000  # par impression (mémoire du serveur, audit du lot 31)
PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


class ProductLabelLayout(models.TransientModel):
    _inherit = "product.label.layout"

    print_format = fields.Selection(
        selection_add=[(FORMAT, "Pharmacy shelf labels 3 x 8 (Khmer and English, $ and ៛)")],
        ondelete={FORMAT: "set default"})
    chantrea_pharmacie_id = fields.Many2one(
        "chantrea.pharmacie", string="Pharmacy", default=lambda self: self._chantrea_pharmacie_defaut(),
        help="Pharmacy whose price list, riel rate and riel rounding are printed.")

    @api.model
    def _chantrea_pharmacie_defaut(self):
        Pharmacie = self.env["chantrea.pharmacie"]
        return (Pharmacie.search([("company_id", "=", self.env.company.id)], limit=1)
                or Pharmacie.search([("company_id", "in", self.env.companies.ids)], limit=1))

    def _prepare_report_data(self):
        if self.print_format != FORMAT:
            return super()._prepare_report_data()
        if self.custom_quantity <= 0:
            raise UserError(self.env._("You need to set a positive quantity."))
        if not self.chantrea_pharmacie_id:
            raise UserError(self.env._("Choose the pharmacy whose prices are printed."))
        if self.product_tmpl_ids:
            modele, produits = "product.template", self.product_tmpl_ids.ids
        elif self.product_ids:
            modele, produits = "product.product", self.product_ids.ids
        else:
            raise UserError(self.env._("No product to print."))
        return "chantrea_pharmacie_prix.action_etiquettes_rayon", {
            "active_model": modele, "quantity_by_product": {p: self.custom_quantity for p in produits},
            "layout_wizard": self.id, "pharmacie_id": self.chantrea_pharmacie_id.id,
        }

    def process(self):
        if self.print_format == FORMAT:
            # Audit du lot 31 : la marque « à imprimer » s'effaçait sur tout produit, par tout utilisateur, sans rien
            # imprimer ; et les prix d'une autre pharmacie s'imprimaient.
            if not self.env.su and not self.env.user.has_group(PHARMACIENS):
                raise AccessError(self.env._("Only a pharmacist prints the pharmacy shelf labels."))
            modeles = self.product_tmpl_ids | self.product_ids.product_tmpl_id
            modeles.check_access("read")
            self.chantrea_pharmacie_id.check_access("read")
        action = super().process()
        if self.print_format == FORMAT:
            modeles.sudo().write({"chantrea_etiquette_a_imprimer": False})
        return action


class RapportEtiquettesRayon(models.AbstractModel):
    _name = "report.chantrea_pharmacie_prix.etiquettes_rayon"
    _description = "Pharmacy shelf labels"

    @api.model
    def _chantrea_taux(self, pharmacie):
        """Riels pour un dollar dans la pharmacie (taux fixe de la caisse ou taux officiel du jour) ; 0 sans taux."""
        pharmacie = pharmacie.sudo()
        if pharmacie.chantrea_taux_mode == "fixe":
            return pharmacie.chantrea_taux_fixe
        taux = self.env["res.currency.rate"].sudo()._chantrea_taux_a_la_date(
            fields.Date.context_today(self), pharmacie.company_id)
        return taux._chantrea_valeur(pharmacie.company_id) if taux else 0.0

    @api.model
    def _chantrea_etiquettes(self, produits, quantites, pharmacie):
        """Une entrée par étiquette à imprimer, dans l'ordre des noms."""
        societe = pharmacie.sudo().company_id
        liste_prix = pharmacie.sudo().pricelist_id
        taux = self._chantrea_taux(pharmacie)
        en = produits.with_context(lang="en_US")
        km = {p.id: p.with_context(lang="km_KH").name for p in produits}
        etiquettes = []
        for produit in en.sorted("name"):
            variante = produit if produit._name == "product.product" else produit.product_variant_id
            prix = liste_prix._get_product_price(variante, 1.0) if liste_prix else variante.lst_price
            prix = variante._chantrea_toutes_taxes(prix, societe)
            nom_km = km[produit.id] if km[produit.id] != produit.name else ""
            details = " · ".join(filter(None, [produit.chantrea_dosage, produit.chantrea_forme_id.name]))
            etiquette = {
                "nom": produit.name, "nom_km": nom_km, "details": details, "prix": prix,
                "riels": arrondir_riels(prix * taux, pharmacie.sudo().chantrea_arrondi_khr, "haut") if taux else 0,
                "code_barres": variante.barcode or "", "reference": produit.default_code or "",
                "devise": societe.currency_id,
            }
            etiquettes += [etiquette] * int(quantites.get(str(produit.id), quantites.get(produit.id, 1)))
        return etiquettes

    @api.model
    def _get_report_values(self, docids, data):
        data = data or {}
        modele = data.get("active_model") or "product.template"
        quantites = data.get("quantity_by_product") or {str(i): 1 for i in docids or []}
        produits = self.env[modele].with_context(display_default_code=False).browse(
            [int(i) for i in quantites]).exists()
        pharmacie = self.env["chantrea.pharmacie"].browse(data.get("pharmacie_id")).exists() \
            or self.env["product.label.layout"]._chantrea_pharmacie_defaut()
        pharmacie.check_access("read")  # prix et taux d'une pharmacie de l'utilisateur seulement (audit du lot 31)
        # Une quantité négative faisait passer la somme sous le plafond (audit du lot 33).
        quantites = {str(cle): max(0, int(valeur)) for cle, valeur in quantites.items()}
        if sum(quantites.values()) > ETIQUETTES_MAX:
            raise UserError(self.env._("At most %s labels at a time.", ETIQUETTES_MAX))
        etiquettes = self._chantrea_etiquettes(produits, quantites, pharmacie)
        pages = [etiquettes[i:i + PAR_PAGE] for i in range(0, len(etiquettes), PAR_PAGE)]
        return {"pages": [[page[i:i + 3] for i in range(0, len(page), 3)] for page in pages],
                "pharmacie": pharmacie, "aujourd_hui": fields.Date.context_today(self)}
