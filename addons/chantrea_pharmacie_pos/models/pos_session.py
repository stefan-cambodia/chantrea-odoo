from markupsafe import Markup

from odoo import api, models


class PosSession(models.Model):
    _inherit = "pos.session"

    @api.model
    def _load_pos_data_models(self, config):
        modeles = super()._load_pos_data_models(config)
        if config.chantrea_pharmacie_id:
            modeles += ["chantrea.delivrance", "stock.lot"]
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
                khr=self.chantrea_ecart_khr, note=notes or "-")))
