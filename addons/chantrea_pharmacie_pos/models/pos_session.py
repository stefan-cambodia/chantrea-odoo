from markupsafe import Markup

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError


class PosSession(models.Model):
    _inherit = "pos.session"

    # Écarts de caisse par personne (D59) : le tiroir est partagé, l'écart va au responsable de la
    # session, l'employé qui l'a clôturée ; ceux qui ont encaissé sont listés.
    chantrea_pharmacie_id = fields.Many2one(related="config_id.chantrea_pharmacie_id", store=True, index=True,
                                            string="Pharmacy")
    chantrea_responsable_id = fields.Many2one(
        "hr.employee", string="Closed by", readonly=True, copy=False, index=True,
        help="Employee logged in at the till when it was closed: responsible for the cash difference.")
    chantrea_responsable_verifie = fields.Boolean(
        string="Confirmed by code", readonly=True, copy=False,
        help="The employee who closed the till confirmed with their validation code (checked by the server). "
             "Otherwise: the employee logged in at the till, with the till PIN only.")
    chantrea_caissier_ids = fields.Many2many(
        "hr.employee", string="Cashiers", compute="_compute_chantrea_caissier_ids", store=True,
        help="Employees who took payments during the session.")

    @api.depends("order_ids.employee_id")
    def _compute_chantrea_caissier_ids(self):
        for session in self:
            session.chantrea_caissier_ids = session.order_ids.employee_id

    def chantrea_enregistrer_comptage(self, usd, khr):
        """Le responsable est figé au comptage : la caisse déconnecte ensuite l'employé pour clôturer. Un responsable
        confirmé par son code (chantrea_confirmer_cloture) n'est pas remplacé."""
        resultat = super().chantrea_enregistrer_comptage(usd, khr)
        if self.employee_id and not self.chantrea_responsable_verifie:
            self.sudo().chantrea_responsable_id = self.employee_id
        return resultat

    def update_closing_control_state_session(self, notes):
        if not self.chantrea_responsable_id and self.employee_id:
            self.sudo().chantrea_responsable_id = self.employee_id
        return super().update_closing_control_state_session(notes)

    def chantrea_confirmer_cloture(self, employe_id, code):
        """Appelé par la caisse avant de clôturer avec un écart au-delà du seuil : l'employé qui clôture se nomme et
        tape son code de validation, vérifié ici (le PIN de la caisse se partage ou se devine) ; il devient le
        responsable confirmé de l'écart (R9, audit du lot 16). {"ok": True} ou {"ok": False, "erreur": …}."""
        self.ensure_one()
        self.check_access("write")
        if self.state not in ("opened", "closing_control"):
            raise UserError(self.env._("This session is already closed."))
        employe = self.env["hr.employee"].sudo().browse(int(employe_id)).exists()
        if not employe or employe.company_id != self.company_id:
            raise AccessError(self.env._("This employee does not work in this pharmacy."))
        resultat = employe._chantrea_controler_code(code)
        if resultat != "ok":
            return {"ok": False, "erreur": resultat}
        self.sudo().write({"chantrea_responsable_id": employe.id, "chantrea_responsable_verifie": True})
        return {"ok": True}

    @api.model
    def _load_pos_data_models(self, config):
        modeles = super()._load_pos_data_models(config)
        if config.chantrea_pharmacie_id:
            modeles += ["chantrea.delivrance", "stock.lot", "chantrea.interaction"]
        return modeles

    def _chantrea_signaler_ecart(self, notes):
        """Écart de caisse au-delà du seuil (D58) : activité pour le pharmacien responsable, sur la
        fiche de la pharmacie (comme les ventes à vérifier)."""
        super()._chantrea_signaler_ecart(notes)
        pharmacie = self.config_id.chantrea_pharmacie_id.sudo()
        if not pharmacie:
            return
        destinataire = pharmacie._destinataire_des_rappels()
        langue = self.with_context(lang=destinataire.lang or self.env.lang)
        pharmacie.activity_schedule(
            "mail.mail_activity_data_todo", user_id=destinataire.id,
            summary=langue.env._("Cash difference of %(value)s at %(session)s", value=self.chantrea_ecart_valeur,
                                 session=self.name),
            note=Markup("%s<p>%s</p>") % (self._get_html_link(), langue.env._(
                "%(usd)s in dollars, %(khr)s riels. Closing note: %(note)s", usd=self.chantrea_ecart_usd,
                khr=self.chantrea_ecart_khr, note=notes or "-")
                + (" " + langue.env._("Responsible: %s, not confirmed by a validation code.",
                                      self.chantrea_responsable_id.name or self.employee_id.name or "?")
                   if not self.chantrea_responsable_verifie else "")))
