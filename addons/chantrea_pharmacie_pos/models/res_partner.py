from odoo import api, fields, models
from odoo.exceptions import ValidationError

PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"


class ResPartner(models.Model):
    """Données de santé d'un patient (lot 4, D18, D38) : collecte minimale, avec son consentement.

    Les allergies restent lisibles par la caisse (alerte de sécurité à la vente) ; le consentement et
    les notes de santé sont réservés aux pharmaciens."""
    _inherit = "res.partner"

    chantrea_consentement_sante = fields.Boolean(
        string="Consent to keep health data", groups=PHARMACIENS, tracking=True,
        help="The patient agrees that the pharmacy keeps their allergies and health notes.")
    chantrea_consentement_date = fields.Date(string="Consent given on", groups=PHARMACIENS)
    chantrea_allergie_classe_ids = fields.Many2many(
        "chantrea.pharmacie.classe", string="Allergies (therapeutic classes)",
        help="The till warns before selling a medicine of these classes (or their sub-classes) to this patient.")
    chantrea_allergie_dci = fields.Char(
        string="Allergies (generic names)",
        help="Comma-separated generic names, e.g. amoxicillin, aspirin. The till warns before selling them.")
    chantrea_notes_sante = fields.Text(string="Health notes", groups=PHARMACIENS,
                                       help="Chronic conditions, pregnancy, current treatments…")
    chantrea_allergies_pos = fields.Json(string="Allergies (till)", compute="_compute_chantrea_allergies_pos")
    chantrea_delivrance_ids = fields.One2many("chantrea.delivrance", "partner_id", string="Dispensings")
    chantrea_nb_delivrances = fields.Integer(compute="_compute_chantrea_nb_delivrances", string="Dispensing count")

    @api.depends("chantrea_allergie_classe_ids", "chantrea_allergie_dci")
    def _compute_chantrea_allergies_pos(self):
        for patient in self:
            dci = [nom.strip().casefold() for nom in (patient.chantrea_allergie_dci or "").split(",") if nom.strip()]
            classes = [{"id": c.id, "nom": c.complete_name} for c in patient.chantrea_allergie_classe_ids]
            patient.chantrea_allergies_pos = {"classes": classes, "dci": dci} if (dci or classes) else False

    def _compute_chantrea_nb_delivrances(self):
        groupes = dict(self.env["chantrea.delivrance"]._read_group(
            [("partner_id", "in", self.ids)], ["partner_id"], ["__count"]))
        for patient in self:
            patient.chantrea_nb_delivrances = groupes.get(patient, 0)

    @api.constrains("chantrea_allergie_classe_ids", "chantrea_allergie_dci", "chantrea_notes_sante",
                    "chantrea_consentement_sante")
    def _check_chantrea_consentement(self):
        for patient in self.sudo():
            donnees = patient.chantrea_allergie_classe_ids or patient.chantrea_allergie_dci or patient.chantrea_notes_sante
            if donnees and not patient.chantrea_consentement_sante:
                raise ValidationError(self.env._(
                    "Record the consent of %s before keeping their health data.", patient.display_name))

    @api.onchange("chantrea_consentement_sante")
    def _onchange_chantrea_consentement_sante(self):
        if self.chantrea_consentement_sante and not self.chantrea_consentement_date:
            self.chantrea_consentement_date = fields.Date.context_today(self)

    chantrea_medicaments_recents = fields.Json(
        string="Medicines of the last 30 days (till)", compute="_compute_chantrea_medicaments_recents",
        groups="point_of_sale.group_pos_user",
        help="Medicines sold to this patient in the last 30 days: the till checks drug interactions with them.")

    def _compute_chantrea_medicaments_recents(self):
        """[{nom, classes, dci}] des médicaments vendus au patient ces 30 derniers jours (lu sans droits :
        seules les clés d'interaction partent vers la caisse), dans les pharmacies de l'utilisateur seulement :
        l'historique d'une autre pharmacie est une donnée de santé qu'il n'a pas à lire (audit du lot 16)."""
        lignes = self.env["pos.order.line"].sudo().search([
            ("order_id.partner_id", "in", self.ids), ("qty", ">", 0),
            ("order_id.company_id", "in", self.env.user.company_ids.ids),
            ("product_id.product_tmpl_id.chantrea_medicament", "=", True),
            ("order_id.date_order", ">=", fields.Datetime.subtract(fields.Datetime.now(), days=30)),
            ("order_id.state", "in", ("paid", "done", "invoiced"))])
        par_patient = {}
        for ligne in lignes:
            modele = ligne.product_id.product_tmpl_id
            cles = modele.chantrea_cles_allergie or {}
            par_patient.setdefault(ligne.order_id.partner_id.id, {})[modele.id] = {
                "id": modele.id, "nom": modele.display_name, "classes": cles.get("classes", []), "dci": cles.get("dci", "")}
        for patient in self:
            patient.chantrea_medicaments_recents = list(par_patient.get(patient.id, {}).values()) or False

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_allergies_pos", "chantrea_medicaments_recents"]

    def action_chantrea_voir_delivrances(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Dispensings of %s", self.display_name),
            "res_model": "chantrea.delivrance",
            "view_mode": "list,form",
            "domain": [("partner_id", "=", self.id)],
        }
