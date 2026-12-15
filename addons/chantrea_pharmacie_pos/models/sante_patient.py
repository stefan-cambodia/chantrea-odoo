"""Âge, grossesse et allaitement du patient, et contrôle du conseil au comptoir par le serveur (lot 34, D149, D151).

Fiche du patient (onglet Health, pharmaciens, consentement exigé) : date de naissance, terme prévu d'une grossesse
(effacé d'office passé le terme), allaitement jusqu'à une date de révision. La caisse ne reçoit que l'âge en années
et deux cases, pour les patients qui ont donné leur consentement, comme les allergies. Une réponse donnée à la caisse
est enregistrée sur la fiche (jamais une date de naissance déjà connue ne s'y remplace).

À la synchronisation, le serveur refait le contrôle d'après la fiche et l'historique du patient : interaction avec un
médicament des 30 derniers jours, contre-indication à son âge, sa grossesse ou son allaitement, non confirmées à la
caisse (vente hors ligne, caisse modifiée), ou médicament contre-indiqué sans l'accord vérifié d'un pharmacien
→ vente à vérifier (cause « Counter advice »)."""
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError


PHARMACIENS = "chantrea_pharmacie.groupe_pharmacien"
# Grossesse annoncée à la caisse sans terme connu : 9 mois au plus, à corriger sur la fiche.
GROSSESSE_MAX = timedelta(days=280)
JOURS_HISTORIQUE = 30


def age_en_annees(naissance, jour):
    if not naissance:
        return None
    return relativedelta(jour, naissance).years


def cote_correspond(dci, classe, cles):
    """Même règle que la caisse (regles.js, coteCorrespond)."""
    if not cles:
        return False
    if dci and (cles.get("dci") or "") == dci.strip().lower():
        return True
    return bool(classe and classe in (cles.get("classes") or []))


class ResPartner(models.Model):
    _inherit = "res.partner"

    chantrea_date_naissance = fields.Date(string="Date of birth", groups=PHARMACIENS,
                                          help="The till checks the minimum age of medicines.")
    chantrea_terme_grossesse = fields.Date(
        string="Pregnant: expected due date", groups=PHARMACIENS,
        help="The till checks medicines not recommended or contraindicated in pregnancy until this date; "
             "cleared automatically after it.")
    chantrea_allaitement_jusqu = fields.Date(
        string="Breastfeeding: review on", groups=PHARMACIENS,
        help="The till checks medicines not recommended or contraindicated when breastfeeding until this date; "
             "cleared automatically after it.")
    # Réservé aux utilisateurs de la caisse, comme l'historique des médicaments (S24) : sans groupe, tout utilisateur
    # interne lisait l'âge et la grossesse des patients (audit du lot 36, S116).
    chantrea_sante_pos = fields.Json(
        string="Age, pregnancy, breastfeeding (till)", compute="_compute_chantrea_sante_pos",
        groups="point_of_sale.group_pos_user",
        help="Age in years, pregnant, breastfeeding: sent to the till only with the patient's consent.")

    def _compute_chantrea_sante_pos(self):
        """{age, enceinte, allaite} (None : inconnu, la caisse le demande) ; False sans consentement : la caisse
        demande tout et ne l'enregistre pas. Lu sans droits : seules ces trois valeurs partent vers la caisse."""
        aujourdhui = fields.Date.context_today(self)
        for patient in self:
            fiche = patient.sudo()
            if not fiche.chantrea_consentement_sante:
                patient.chantrea_sante_pos = False
                continue
            patient.chantrea_sante_pos = {
                "age": age_en_annees(fiche.chantrea_date_naissance, aujourdhui),
                "enceinte": True if fiche.chantrea_terme_grossesse and fiche.chantrea_terme_grossesse >= aujourdhui
                else None,
                "allaite": True if fiche.chantrea_allaitement_jusqu and fiche.chantrea_allaitement_jusqu >= aujourdhui
                else None,
            }

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["chantrea_sante_pos"]

    # Consentement retiré : les données doivent être effacées d'abord, comme les allergies (audit du lot 36, S123).
    @api.constrains("chantrea_date_naissance", "chantrea_terme_grossesse", "chantrea_allaitement_jusqu",
                    "chantrea_consentement_sante")
    def _check_chantrea_sante_consentement(self):
        aujourdhui = fields.Date.context_today(self)
        for patient in self.sudo():
            if ((patient.chantrea_date_naissance or patient.chantrea_terme_grossesse
                 or patient.chantrea_allaitement_jusqu) and not patient.chantrea_consentement_sante):
                raise ValidationError(self.env._(
                    "Record the consent of %s before keeping their health data.", patient.display_name))
            if patient.chantrea_date_naissance and patient.chantrea_date_naissance > aujourdhui:
                raise ValidationError(self.env._("The date of birth cannot be in the future."))

    @api.model
    def chantrea_noter_sante(self, partner_id, valeurs):
        """Appelé par la caisse : réponse à une question sur l'âge, la grossesse ou l'allaitement du patient.

        `valeurs` : {"date_naissance": "AAAA-MM-JJ", "terme": "AAAA-MM-JJ" | True, "allaite": True}. Enregistré
        seulement si le patient a donné son consentement ; une date de naissance déjà connue n'est pas remplacée
        (corrigée sur la fiche par un pharmacien), ni un terme de grossesse encore à venir, et l'allaitement ne se
        raccourcit pas : un terme remplacé par aujourd'hui était effacé le lendemain par la tâche (audit du lot 36,
        S121). Rend les nouvelles valeurs de la caisse, ou False."""
        if not self.env.user.has_group("point_of_sale.group_pos_user"):
            raise AccessError(self.env._("Only till users record a patient's answers at the till."))
        patient = self.browse(int(partner_id)).exists()
        if not patient or not isinstance(valeurs, dict):
            return False
        patient.check_access("read")
        fiche = patient.sudo()
        if not fiche.chantrea_consentement_sante:
            return False
        aujourdhui = fields.Date.context_today(self)
        ecrire = {}
        naissance = valeurs.get("date_naissance")
        if naissance and not fiche.chantrea_date_naissance:
            date = fields.Date.to_date(naissance)
            if date > aujourdhui or date < aujourdhui - relativedelta(years=130):
                raise ValidationError(self.env._("This date of birth is not possible."))
            ecrire["chantrea_date_naissance"] = date
        terme = valeurs.get("terme")
        if terme:
            date = aujourdhui + GROSSESSE_MAX if terme is True else fields.Date.to_date(terme)
            if not aujourdhui <= date <= aujourdhui + GROSSESSE_MAX:
                raise ValidationError(self.env._("The expected due date must be within the next nine months."))
            if not (fiche.chantrea_terme_grossesse and fiche.chantrea_terme_grossesse >= aujourdhui):
                ecrire["chantrea_terme_grossesse"] = date
        if valeurs.get("allaite"):
            mois = self.env.company.root_id.chantrea_allaitement_mois or 6
            jusqu = aujourdhui + relativedelta(months=mois)
            if not fiche.chantrea_allaitement_jusqu or fiche.chantrea_allaitement_jusqu < jusqu:
                ecrire["chantrea_allaitement_jusqu"] = jusqu
        if ecrire:
            fiche.write(ecrire)
            fiche.message_post(body=self.env._(
                "Health data recorded at the till by %s (age, pregnancy or breastfeeding).", self.env.user.name))
        return patient.chantrea_sante_pos

    @api.model
    def _cron_chantrea_sante_echue(self):
        """Grossesse passée le terme, allaitement passé la date de révision : effacés (données de santé minimales)."""
        aujourdhui = fields.Date.context_today(self)
        patients = self.sudo().with_context(active_test=False)
        patients.search([("chantrea_terme_grossesse", "<", aujourdhui)]).write({"chantrea_terme_grossesse": False})
        patients.search([("chantrea_allaitement_jusqu", "<", aujourdhui)]).write({"chantrea_allaitement_jusqu": False})


class ResCompany(models.Model):
    _inherit = "res.company"

    chantrea_allaitement_mois = fields.Integer(
        string="Breastfeeding: review after (months)", default=6,
        help="Breastfeeding answered at the till is checked again after this many months.")


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    chantrea_allaitement_mois = fields.Integer(related="company_id.root_id.chantrea_allaitement_mois", readonly=False)


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _chantrea_ecarts_conseil(self):
        """Contrôles du conseil au comptoir que la caisse n'a pas confirmés (textes)."""
        self.ensure_one()
        patient = self.partner_id.sudo()
        lignes = self.lines.filtered(lambda l: l.product_id.chantrea_medicament and l.qty > 0)
        if not patient or not lignes:
            return []
        ecarts = []
        jour = fields.Date.to_date(self.date_order) if self.date_order else fields.Date.context_today(self)
        age = age_en_annees(patient.chantrea_date_naissance, jour) if patient.chantrea_consentement_sante else None
        enceinte = bool(patient.chantrea_consentement_sante and patient.chantrea_terme_grossesse
                        and patient.chantrea_terme_grossesse >= jour)
        allaite = bool(patient.chantrea_consentement_sante and patient.chantrea_allaitement_jusqu
                       and patient.chantrea_allaitement_jusqu >= jour)
        approuves = set((self.chantrea_ci_produits or "").split("|")) if self.chantrea_ci_employe_id else set()
        # Un pharmacien de la pharmacie (ou de sa société mère), même quand le serveur ne vérifie pas les codes : la
        # caisse nommait n'importe quel employé, le caissier lui-même (audit du lot 36, S122).
        approbateur = self.chantrea_ci_employe_id.sudo()
        accord_sur = bool(approbateur.chantrea_pharmacien and approbateur.company_id in self.company_id.parent_ids) and (
            self.chantrea_ci_verifie or self.company_id.chantrea_validation_serveur == "non")
        historique = self._chantrea_historique_patient()
        # Lues une fois, en valeurs simples : la boucle ci-dessous tourne pour chaque ligne et chaque médicament de
        # l'historique (base de charge du lot 36 : 170 interactions).
        interactions = [(i.id, i.a_dci, i.a_classe_id.id, i.b_dci, i.b_classe_id.id) for i in
                        self.env["chantrea.interaction"].sudo().search([("active", "=", True)])] if historique else []
        for ligne in lignes:
            modele = ligne.product_id.product_tmpl_id
            nom = ligne.product_id.display_name
            confirmees = set(filter(None, (ligne.chantrea_controles or "").split(",")))
            contre = []
            if modele.chantrea_age_min and age is not None and age < modele.chantrea_age_min:
                contre.append(("age", "contre_indique", self.env._("age %(age)s, minimum %(min)s years",
                                                                    age=age, min=modele.chantrea_age_min)))
            if modele.chantrea_grossesse and enceinte:
                contre.append(("grossesse", modele.chantrea_grossesse, self.env._("pregnancy")))
            if modele.chantrea_allaitement and allaite:
                contre.append(("allaitement", modele.chantrea_allaitement, self.env._("breastfeeding")))
            for cle, niveau, quoi in contre:
                if niveau == "contre_indique" and not (str(modele.id) in approuves and accord_sur):
                    ecarts.append(self.env._(
                        "%(product)s: contraindicated for this patient (%(what)s), sold without a pharmacist's "
                        "approval checked by the server.", product=nom, what=quoi))
                elif cle not in confirmees:
                    ecarts.append(self.env._("%(product)s: not confirmed at the till for this patient (%(what)s).",
                                             product=nom, what=quoi))
            cles = modele.chantrea_cles_allergie
            if not cles or not interactions:
                continue
            # Interactions qui touchent ce médicament, avec leur autre côté.
            pertinentes = []
            for identifiant, a_dci, a_classe, b_dci, b_classe in interactions:
                cotes = ([(b_dci, b_classe)] if cote_correspond(a_dci, a_classe, cles) else []) + \
                    ([(a_dci, a_classe)] if cote_correspond(b_dci, b_classe, cles) else [])
                if cotes:
                    pertinentes.append((identifiant, cotes))
            for autre_id, autre in historique.items():
                if autre_id == modele.id:
                    continue
                for identifiant, cotes in pertinentes:
                    croise = any(cote_correspond(dci, classe, autre["cles"]) for dci, classe in cotes)
                    if croise and f"i{identifiant}:{autre_id}" not in confirmees:
                        ecarts.append(self.env._(
                            "%(product)s + %(other)s (patient, last 30 days): interaction not confirmed at the till.",
                            product=nom, other=autre["nom"]))
        return ecarts

    def _chantrea_historique_patient(self):
        """{modèle: {nom, cles}} des médicaments vendus au patient les 30 jours avant la vente, dans les pharmacies
        de l'utilisateur de la vente : ce que sa caisse a pu lui montrer (res.partner.chantrea_medicaments_recents)."""
        fin = self.date_order or fields.Datetime.now()
        societes = self.user_id.company_ids or self.company_id
        lignes = self.env["pos.order.line"].sudo().search([
            ("order_id.partner_id", "=", self.partner_id.id), ("order_id", "!=", self.id), ("qty", ">", 0),
            ("order_id.company_id", "in", societes.ids),
            ("product_id.product_tmpl_id.chantrea_medicament", "=", True),
            ("order_id.date_order", ">=", fin - timedelta(days=JOURS_HISTORIQUE)),
            ("order_id.date_order", "<=", fin),
            ("order_id.state", "in", ("paid", "done", "invoiced"))])
        return {ligne.product_id.product_tmpl_id.id: {"nom": ligne.product_id.product_tmpl_id.display_name,
                                                      "cles": ligne.product_id.product_tmpl_id.chantrea_cles_allergie}
                for ligne in lignes}
