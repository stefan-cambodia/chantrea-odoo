from collections import defaultdict

from odoo import api, fields, models
from odoo.exceptions import UserError


class ChantreaRegistreStupefiantImpression(models.TransientModel):
    _name = "chantrea.registre.stupefiant.impression"
    _description = "Print the narcotics register"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True)
    date_debut = fields.Date(string="From", required=True,
                             default=lambda self: fields.Date.context_today(self).replace(day=1))
    date_fin = fields.Date(string="To", required=True, default=fields.Date.context_today)

    @api.constrains("date_debut", "date_fin")
    def _check_periode(self):
        for impression in self:
            if impression.date_fin < impression.date_debut:
                raise UserError(self.env._("The end of the period is before its start."))

    def action_imprimer(self):
        self.ensure_one()
        return self.env.ref("chantrea_pharmacie_registres.action_rapport_registre_stupefiants").report_action(self)

    def _donnees_registre(self):
        """Par produit et lot : solde d'ouverture, mouvements de la période, solde de clôture."""
        self.ensure_one()
        Registre = self.env["chantrea.registre.stupefiant"]
        debut = fields.Datetime.to_datetime(self.date_debut)
        fin = fields.Datetime.to_datetime(fields.Date.add(self.date_fin, days=1))
        base = [("pharmacie_id", "=", self.pharmacie_id.id)]
        ouverture = defaultdict(float)
        for ligne in Registre.search(base + [("date", "<", debut)]):
            ouverture[(ligne.product_id, ligne.lot_id)] += ligne.entree - ligne.sortie
        mouvements = defaultdict(lambda: Registre)
        for ligne in Registre.search(base + [("date", ">=", debut), ("date", "<", fin)]):
            mouvements[(ligne.product_id, ligne.lot_id)] |= ligne
        cles = sorted(set(ouverture) | set(mouvements),
                      key=lambda cle: (cle[0].display_name, cle[1].name or ""))
        groupes = []
        for cle in cles:
            lignes = mouvements.get(cle, Registre)
            if not lignes and not ouverture[cle]:
                continue
            groupes.append({
                "produit": cle[0], "lot": cle[1], "ouverture": ouverture[cle], "lignes": lignes,
                "entrees": sum(lignes.mapped("entree")), "sorties": sum(lignes.mapped("sortie")),
                "cloture": ouverture[cle] + sum(lignes.mapped("entree")) - sum(lignes.mapped("sortie")),
            })
        return groupes

    def _comptages_de_la_periode(self):
        """Comptages validés de la période où des stupéfiants ont été comptés (lot 9, D52)."""
        self.ensure_one()
        lignes = self.env["chantrea.inventaire.ligne"].search([
            ("pharmacie_id", "=", self.pharmacie_id.id), ("state", "=", "done"), ("stupefiant", "=", True),
            ("comptee", "=", True), ("date", ">=", self.date_debut), ("date", "<=", self.date_fin)])
        return [{"feuille": feuille,
                 "lots": len(lignes.filtered(lambda l: l.inventaire_id == feuille)),
                 "ecarts": len(lignes.filtered(lambda l: l.inventaire_id == feuille and l._a_un_ecart()))}
                for feuille in lignes.inventaire_id.sorted(lambda f: (f.date, f.id))]


class RapportRegistreStupefiants(models.AbstractModel):
    _name = "report.chantrea_pharmacie_registres.registre_stupefiants"
    _description = "Narcotics register (PDF)"

    @api.model
    def _get_report_values(self, docids, data=None):
        impressions = self.env["chantrea.registre.stupefiant.impression"].browse(docids)
        return {
            "doc_ids": docids,
            "doc_model": "chantrea.registre.stupefiant.impression",
            "docs": impressions,
            "groupes": {impression.id: impression._donnees_registre() for impression in impressions},
            "comptages": {impression.id: impression._comptages_de_la_periode() for impression in impressions},
        }
