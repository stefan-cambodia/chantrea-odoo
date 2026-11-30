from odoo import fields, models

from odoo.addons.chantrea_pharmacie.models.product_template import DELIVRANCES

MODES_DELIVRANCE = [
    ("ordonnance", "On prescription"),
    ("derogation", "On exception"),
    ("sans", "Without prescription"),
]
HEURES = [(f"{heure:02d}", f"{heure:02d}:00") for heure in range(24)]
JOURS = [("1", "Monday"), ("2", "Tuesday"), ("3", "Wednesday"), ("4", "Thursday"), ("5", "Friday"),
         ("6", "Saturday"), ("7", "Sunday")]


class ReportPosOrder(models.Model):
    """Analyse des ventes de caisse par pharmacie (en plus de la caisse, de la session et du vendeur) :
    classe thérapeutique, nom générique, antibiotiques, ventes sur ordonnance, sur dérogation ou sans
    ordonnance, heure et jour de la semaine à l'heure de la pharmacie (heures d'affluence)."""
    _inherit = "report.pos.order"
    _depends = {
        "pos.order.line": ["chantrea_delivrance_id"],
        "chantrea.delivrance": ["type"],
        "product.template": ["chantrea_medicament", "chantrea_classe_id", "chantrea_dci", "chantrea_antibiotique",
                             "chantrea_delivrance"],
    }

    chantrea_pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", readonly=True)
    chantrea_classe_id = fields.Many2one("chantrea.pharmacie.classe", string="Therapeutic class", readonly=True)
    chantrea_dci = fields.Char(string="Generic name (INN)", readonly=True)
    chantrea_antibiotique = fields.Boolean(string="Antibiotic", readonly=True)
    chantrea_delivrance = fields.Selection(DELIVRANCES, string="Dispensing class", readonly=True)
    chantrea_mode_delivrance = fields.Selection(
        MODES_DELIVRANCE, string="Dispensed", readonly=True,
        help="Medicines only: on prescription, on a pharmacist's exception, or without prescription.")
    chantrea_heure = fields.Selection(HEURES, string="Hour", readonly=True, help="Local time of the pharmacy.")
    chantrea_jour = fields.Selection(JOURS, string="Weekday", readonly=True)

    def _select(self):
        # Heure locale : fuseau de la pharmacie (adresse de la branche), Phnom Penh à défaut.
        locale = """(s.date_order AT TIME ZONE 'UTC' AT TIME ZONE COALESCE(
            (SELECT rp.tz FROM res_partner rp WHERE rp.id = co.partner_id), 'Asia/Phnom_Penh'))"""
        return super()._select() + f""",
            (SELECT c.chantrea_pharmacie_id FROM pos_config c WHERE c.id = ps.config_id) AS chantrea_pharmacie_id,
            pt.chantrea_classe_id AS chantrea_classe_id,
            pt.chantrea_dci AS chantrea_dci,
            pt.chantrea_antibiotique AS chantrea_antibiotique,
            pt.chantrea_delivrance AS chantrea_delivrance,
            CASE WHEN pt.chantrea_medicament IS TRUE THEN COALESCE(
                (SELECT d.type FROM chantrea_delivrance d WHERE d.id = l.chantrea_delivrance_id), 'sans')
            END AS chantrea_mode_delivrance,
            to_char({locale}, 'HH24') AS chantrea_heure,
            to_char({locale}, 'ID') AS chantrea_jour"""
