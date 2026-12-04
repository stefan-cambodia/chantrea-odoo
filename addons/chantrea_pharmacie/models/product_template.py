from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.fields import Domain

CONSERVATIONS = [
    ("ambiante", "Room temperature"),
    ("moins_25", "Below 25 °C"),
    ("froid", "2–8 °C (cold chain)"),
    ("congele", "Frozen"),
]
DELIVRANCES = [
    ("libre", "Over the counter"),
    ("conseil", "Pharmacist advice"),
    ("ordonnance", "Prescription only"),
    ("stupefiant", "Narcotic / psychotropic"),
]
ETATS_VISA = [
    ("valide", "Valid"),
    ("expire", "Expired"),
    ("absent", "Missing"),
]


class ProductTemplate(models.Model):
    # Posologie habituelle du médicament (lot 12, D63) : préremplit la ligne de vente.
    _name = "product.template"
    _inherit = ["product.template", "chantrea.posologie.mixin"]

    chantrea_medicament = fields.Boolean(
        string="Medicine", tracking=True,
        help="Medicines are stored, tracked by lot with an expiry date, and sold first-expiry-first-out.")
    chantrea_dci = fields.Char(string="Generic name (INN)", help="International non-proprietary name, e.g. Amoxicillin.")
    chantrea_forme_id = fields.Many2one("chantrea.pharmacie.forme", string="Dosage form", ondelete="restrict")
    chantrea_dosage = fields.Char(string="Strength", help="e.g. 500 mg, 250 mg/5 ml.")
    # Contre-indications (lot 12, D66), rappelées à la caisse avant la vente.
    chantrea_age_min = fields.Integer(string="Minimum age (years)", help="0: no limit.")
    chantrea_grossesse = fields.Selection(
        [("deconseille", "Not recommended"), ("contre_indique", "Contraindicated")], string="Pregnancy")
    chantrea_allaitement = fields.Selection(
        [("deconseille", "Not recommended"), ("contre_indique", "Contraindicated")], string="Breastfeeding")
    # Équivalents génériques (lot 12, D65) : même nom générique, dosage et forme.
    chantrea_cle_generique = fields.Char(
        string="Generic key", compute="_compute_chantrea_cle_generique", store=True, index=True,
        help="Generic name, strength and dosage form, normalised: medicines with the same key are equivalents.")
    chantrea_voie_id = fields.Many2one("chantrea.pharmacie.voie", string="Route", ondelete="restrict")
    chantrea_fabricant_id = fields.Many2one("res.partner", string="Manufacturer")
    chantrea_pays_origine_id = fields.Many2one("res.country", string="Country of origin")
    chantrea_classe_id = fields.Many2one("chantrea.pharmacie.classe", string="Therapeutic class",
                                         ondelete="restrict")
    chantrea_conservation = fields.Selection(CONSERVATIONS, string="Storage", default="ambiante")
    chantrea_chaine_froid = fields.Boolean(string="Cold chain", compute="_compute_chantrea_chaine_froid",
                                           store=True)
    chantrea_visa_numero = fields.Char(string="Registration No. (visa)", tracking=True,
                                       help="Ministry of Health registration number of the medicine.")
    chantrea_visa_expiration = fields.Date(string="Registration expires on", tracking=True)
    chantrea_etat_visa = fields.Selection(ETATS_VISA, string="Registration", compute="_compute_chantrea_etat_visa",
                                          search="_search_chantrea_etat_visa")
    chantrea_antibiotique = fields.Boolean(
        string="Antibiotic", compute="_compute_chantrea_antibiotique", store=True, readonly=False,
        help="Ticked for the therapeutic classes J01 (antibacterials); prescription only by default.")
    chantrea_delivrance = fields.Selection(
        DELIVRANCES, string="Dispensing", compute="_compute_chantrea_delivrance", store=True, readonly=False,
        tracking=True,
        help="Over the counter: free sale. Pharmacist advice: a reminder at the till. Prescription only: "
             "prescription or exception approved by a pharmacist. Narcotic / psychotropic: prescription "
             "always, no exception, recorded in the register.")

    @api.model
    def get_import_templates(self):
        """Modèle d'import du catalogue de médicaments, proposé par le bouton « Import » d'Odoo."""
        return super().get_import_templates() + [{
            "label": self.env._("Import template for medicines"),
            "template": "/chantrea_pharmacie/static/import/medicaments.csv",
        }]

    @api.depends("chantrea_medicament", "chantrea_dci", "chantrea_dosage", "chantrea_forme_id")
    def _compute_chantrea_cle_generique(self):
        """« amoxicillin|500mg|<forme> » : casse, espaces et virgule décimale ignorés ; sans nom générique
        ni dosage, pas de clé (pas d'équivalent proposé)."""
        for produit in self:
            dci = " ".join((produit.chantrea_dci or "").casefold().split())
            dosage = "".join((produit.chantrea_dosage or "").casefold().split()).replace(",", ".")
            produit.chantrea_cle_generique = (f"{dci}|{dosage}|{produit.chantrea_forme_id.id or 0}"
                                              if produit.chantrea_medicament and dci and dosage else False)

    @api.depends("chantrea_conservation")
    def _compute_chantrea_chaine_froid(self):
        for produit in self:
            produit.chantrea_chaine_froid = produit.chantrea_conservation in ("froid", "congele")

    @api.depends("chantrea_classe_id")
    def _compute_chantrea_antibiotique(self):
        """Coché d'office pour la classe J01 (antibactériens) et ses sous-classes ; modifiable."""
        for produit in self:
            classe, antibiotique = produit.chantrea_classe_id, produit.chantrea_antibiotique
            while classe:
                if (classe.code or "").startswith("J01"):
                    antibiotique = True
                    break
                classe = classe.parent_id
            produit.chantrea_antibiotique = antibiotique

    @api.depends("chantrea_medicament", "chantrea_antibiotique")
    def _compute_chantrea_delivrance(self):
        for produit in self:
            if not produit.chantrea_medicament:
                produit.chantrea_delivrance = False
            elif produit.chantrea_antibiotique and produit.chantrea_delivrance in (False, "libre", "conseil"):
                produit.chantrea_delivrance = "ordonnance"
            elif not produit.chantrea_delivrance:
                produit.chantrea_delivrance = "libre"

    @api.depends("chantrea_medicament", "chantrea_visa_numero", "chantrea_visa_expiration")
    @api.depends_context("date")
    def _compute_chantrea_etat_visa(self):
        aujourd_hui = fields.Date.context_today(self)
        for produit in self:
            produit.chantrea_etat_visa = produit._chantrea_etat_visa_au(aujourd_hui)

    def _chantrea_etat_visa_au(self, jour):
        self.ensure_one()
        if not self.chantrea_medicament:
            return False
        if not self.chantrea_visa_numero:
            return "absent"
        if self.chantrea_visa_expiration and self.chantrea_visa_expiration < jour:
            return "expire"
        return "valide"

    def _search_chantrea_etat_visa(self, operator, value):
        if operator not in ("in", "="):
            return NotImplemented
        valeurs = {value} if operator == "=" else set(value)
        aujourd_hui = fields.Date.context_today(self)
        domaines = []
        if "absent" in valeurs:
            domaines.append([("chantrea_medicament", "=", True), ("chantrea_visa_numero", "=", False)])
        if "expire" in valeurs:
            domaines.append([("chantrea_medicament", "=", True), ("chantrea_visa_numero", "!=", False),
                             ("chantrea_visa_expiration", "<", aujourd_hui)])
        if "valide" in valeurs:
            domaines.append([("chantrea_medicament", "=", True), ("chantrea_visa_numero", "!=", False),
                             "|", ("chantrea_visa_expiration", "=", False),
                             ("chantrea_visa_expiration", ">=", aujourd_hui)])
        return Domain.OR(domaines) if domaines else Domain.FALSE

    # ------------------------------------------------------------------
    # Un médicament est stocké, suivi par lot, avec date de péremption
    # ------------------------------------------------------------------
    @api.model
    def _chantrea_valeurs_medicament(self):
        return {"type": "consu", "is_storable": True, "tracking": "lot", "use_expiration_date": True}

    @api.onchange("chantrea_medicament")
    def _onchange_chantrea_medicament(self):
        if self.chantrea_medicament:
            self.update(self._chantrea_valeurs_medicament())
            categorie = self.env.ref("chantrea_pharmacie.categorie_medicaments", raise_if_not_found=False)
            if categorie and self.categ_id == self.env.ref("product.product_category_goods", raise_if_not_found=False):
                self.categ_id = categorie

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("chantrea_medicament"):
                # Imposé (et non par défaut) : créé depuis une variante, Odoo passe « sans suivi ».
                vals.update(self._chantrea_valeurs_medicament())
                if "categ_id" not in vals:
                    vals["categ_id"] = self.env.ref("chantrea_pharmacie.categorie_medicaments").id
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("chantrea_medicament"):
            vals = {**self._chantrea_valeurs_medicament(), **vals}
        return super().write(vals)

    @api.constrains("chantrea_medicament", "is_storable", "tracking", "use_expiration_date")
    def _check_chantrea_medicament(self):
        for produit in self.filtered("chantrea_medicament"):
            if not (produit.is_storable and produit.tracking == "lot" and produit.use_expiration_date):
                raise ValidationError(self.env._(
                    "%(product)s is a medicine: it must be tracked in stock, by lot, with an expiry date.",
                    product=produit.display_name))
