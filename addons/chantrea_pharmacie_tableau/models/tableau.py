"""Tableau de bord du gérant (lot 14, D71 à D74) : indicateurs d'une pharmacie ou de toutes, comparés à
date égale à la période précédente et à l'an dernier, points d'attention, résumé hebdomadaire."""
import logging
from collections import defaultdict
from datetime import datetime, time, timedelta

import psycopg2
import pytz
from babel.dates import format_interval, format_skeleton
from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError
from odoo.fields import Domain
from odoo.tools import format_amount, formatLang
from odoo.tools.misc import babel_locale_parse, get_lang
from odoo.tools.safe_eval import safe_eval

from . import periodes

_logger = logging.getLogger(__name__)

MANAGERS = "chantrea_pharmacie.groupe_manager"
FUSEAU_DEFAUT = "Asia/Phnom_Penh"
JOURS_STUPEFIANTS = 31  # comptage mensuel (D52) : au-delà, la pharmacie est signalée
ETATS_VENDUS = ("paid", "done", "invoiced")


class ChantreaPharmacie(models.Model):
    _inherit = "chantrea.pharmacie"

    # ------------------------------------------------------------------
    # Accès (D72)
    # ------------------------------------------------------------------
    @api.model
    def _pharmacies_du_tableau(self):
        """Pharmacies que l'utilisateur voit sur le tableau de bord : toutes celles de ses branches pour un
        manager, sinon celles dont il est le pharmacien responsable ; quel que soit le sélecteur de sociétés."""
        utilisateur = self.env.user
        pharmacies = self.sudo().search([("company_id", "in", utilisateur.company_ids.ids)])
        if utilisateur.has_group(MANAGERS):
            return pharmacies
        return pharmacies.filtered(lambda p: p.pharmacien_responsable_id.user_id == utilisateur)

    @api.model
    def _fuseau_du_tableau(self):
        return self.env.company.sudo().root_id.partner_id.tz or FUSEAU_DEFAUT

    @api.model
    def _aujourd_hui_du_tableau(self):
        return datetime.now(pytz.timezone(self._fuseau_du_tableau())).date()

    @api.model
    def _instant_utc(self, jour):
        """Minuit local du jour, en UTC naïf (comme les dates d'Odoo)."""
        fuseau = pytz.timezone(self._fuseau_du_tableau())
        return fuseau.localize(datetime.combine(jour, time.min)).astimezone(pytz.utc).replace(tzinfo=None)

    # ------------------------------------------------------------------
    # Page du tableau de bord (D71)
    # ------------------------------------------------------------------
    @api.model
    def tableau_de_bord(self, periode="month", decalage=0, pharmacie_id=False):
        """Données de la page : appelée par le composant du tableau de bord et par le résumé hebdomadaire."""
        pharmacies = self._pharmacies_du_tableau()
        if not pharmacies:
            raise AccessError(self.env._("The dashboard is for pharmacy managers and responsible pharmacists."))
        selection = pharmacies
        if pharmacie_id:
            if pharmacie_id not in pharmacies.ids:
                raise AccessError(self.env._("You do not have access to this pharmacy's dashboard."))
            selection = pharmacies.browse(pharmacie_id)
        bornes = periodes.bornes(periode, decalage, self._aujourd_hui_du_tableau())
        self.env.flush_all()
        courant = self._indicateurs_periode(selection, *bornes["courante"])
        precedent = self._indicateurs_periode(selection, *bornes["precedente"]) if bornes["precedente"] else None
        an_dernier = self._indicateurs_periode(selection, *bornes["an_dernier"])
        instantanes = self._indicateurs_du_jour(selection)
        return {
            "pharmacies": [{"id": p.id, "name": p.name, "company_id": p.company_id.id} for p in pharmacies],
            "pharmacie_id": pharmacie_id or False,
            "periode": periode,
            "decalage": min(int(decalage), 0),
            "en_cours": bornes["en_cours"],
            "bornes": {cle: [valeur[0].isoformat(), (valeur[1] - timedelta(days=1)).isoformat()] if valeur else False
                       for cle, valeur in bornes.items() if cle != "en_cours"},
            "libelles": self._libelles(periode, bornes),
            "devise_id": self.env.company.sudo().root_id.currency_id.id,
            "indicateurs": self._tuiles(selection, bornes, courant, precedent, an_dernier),
            "instantanes": self._tuiles_du_jour(selection, instantanes),
            "par_pharmacie": self._lignes_par_pharmacie(selection, courant, an_dernier) if len(selection) > 1 else [],
            "graphique": self._graphique(selection, bornes["courante"][1]),
            "attention": self._points_attention(selection, instantanes, courant),
        }

    def _libelles(self, periode, bornes):
        """Dates lisibles dans la langue de l'utilisateur, par Babel : le navigateur n'a pas toujours les
        données du khmer (Chrome de bureau retombe alors sur la langue du système)."""
        locale = babel_locale_parse(get_lang(self.env).code)

        def plage(debut, fin):
            dernier = fin - timedelta(days=1)
            if dernier == debut:
                return format_skeleton("yMMMd", debut, locale=locale)
            return format_interval(debut, dernier, "yMMMd", locale=locale)

        debut, fin = bornes["courante"]
        modeles = {"day": "yMMMEd", "month": "yMMMM", "year": "y"}
        return {
            "periode": format_skeleton(modeles[periode], debut, locale=locale) if periode in modeles
            else plage(debut, fin),
            "courante": plage(debut, fin),
            "precedente": plage(*bornes["precedente"]) if bornes["precedente"] else False,
            "an_dernier": plage(*bornes["an_dernier"]),
            "mois": [format_skeleton("yyMMM", mois, locale=locale) for mois in periodes.mois_du_graphique(fin)],
        }

    # ------------------------------------------------------------------
    # Indicateurs d'une période (D73)
    # ------------------------------------------------------------------
    def _indicateurs_periode(self, pharmacies, debut, fin):
        """Par pharmacie : chiffre d'affaires hors taxes (retours déduits), marge, ventes (tickets payés,
        retours exclus), écarts d'inventaire, pertes détruites, écarts de caisse. Dates locales, fin exclue."""
        resultat = {p.id: defaultdict(float) for p in pharmacies}
        debut_utc, fin_utc = self._instant_utc(debut), self._instant_utc(fin)
        self.env.cr.execute("""
            SELECT c.chantrea_pharmacie_id,
                   SUM(l.price_subtotal / COALESCE(NULLIF(o.currency_rate, 0), 1.0)),
                   SUM(l.price_subtotal / COALESCE(NULLIF(o.currency_rate, 0), 1.0) - COALESCE(l.total_cost, 0)),
                   COUNT(DISTINCT o.id) FILTER (WHERE o.amount_total > 0)
              FROM pos_order_line l
              JOIN pos_order o ON o.id = l.order_id
              JOIN pos_session s ON s.id = o.session_id
              JOIN pos_config c ON c.id = s.config_id
             WHERE o.state IN %s AND o.date_order >= %s AND o.date_order < %s
               AND c.chantrea_pharmacie_id = ANY(%s)
             GROUP BY c.chantrea_pharmacie_id""", [ETATS_VENDUS, debut_utc, fin_utc, pharmacies.ids])
        for pharmacie_id, ca, marge, ventes in self.env.cr.fetchall():
            resultat[pharmacie_id].update(ca=ca or 0.0, marge=marge or 0.0, ventes=ventes or 0)

        domaine_dates = [("date", ">=", debut), ("date", "<", fin)]
        lignes_inventaire = self.env["chantrea.inventaire.ligne"].sudo()._read_group(
            [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "done"), ("comptee", "=", True)] + domaine_dates,
            ["pharmacie_id"], ["valeur_ecart:sum"])
        for pharmacie, valeur in lignes_inventaire:
            resultat[pharmacie.id]["ecarts_inventaire"] = valeur or 0.0
        pertes = self.env["chantrea.destruction.ligne"].sudo()._read_group(
            [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "done")] + domaine_dates,
            ["pharmacie_id"], ["valeur:sum"])
        for pharmacie, valeur in pertes:
            resultat[pharmacie.id]["pertes"] = valeur or 0.0
        clotures = self.env["pos.session"].sudo()._read_group(
            [("chantrea_pharmacie_id", "in", pharmacies.ids), ("state", "=", "closed"),
             ("chantrea_comptage_fait", "=", True), ("stop_at", ">=", debut_utc), ("stop_at", "<", fin_utc)],
            ["chantrea_pharmacie_id", "chantrea_ecart_signale"], ["chantrea_ecart_valeur:sum", "__count"])
        for pharmacie, signale, valeur, nombre in clotures:
            resultat[pharmacie.id]["ecart_caisse"] += valeur or 0.0
            if signale:
                resultat[pharmacie.id]["clotures_signalees"] += nombre
        # Gains de l'équilibrage du stock (lot 26, D127), à la date de réception : la péremption évitée revient à la
        # pharmacie qui aurait perdu le lot, l'achat évité à celle qui a reçu.
        Gain = self.env["chantrea.equilibrage.ligne"].sudo()
        dates_reception = [("date_recue", ">=", debut_utc), ("date_recue", "<", fin_utc)]
        for pharmacie, valeur in Gain._read_group(
                [("source_id", "in", pharmacies.ids), ("perte_evitee", ">", 0)] + dates_reception,
                ["source_id"], ["perte_evitee:sum"]):
            resultat[pharmacie.id]["perte_evitee"] += valeur or 0.0
        for pharmacie, valeur in Gain._read_group(
                [("destination_id", "in", pharmacies.ids), ("achat_evite", ">", 0)] + dates_reception,
                ["destination_id"], ["achat_evite:sum"]):
            resultat[pharmacie.id]["achat_evite"] += valeur or 0.0
        for valeurs in resultat.values():
            valeurs["equilibrage"] = valeurs["perte_evitee"] + valeurs["achat_evite"]
        return resultat

    @staticmethod
    def _totaux(indicateurs):
        total = defaultdict(float)
        for valeurs in indicateurs.values():
            for cle, valeur in valeurs.items():
                total[cle] += valeur
        total["panier"] = total["ca"] / total["ventes"] if total["ventes"] else 0.0
        total["taux_marge"] = 100.0 * total["marge"] / total["ca"] if total["ca"] else 0.0
        return total

    def _indicateurs_du_jour(self, pharmacies):
        """Par pharmacie, au jour : valeur du stock, ruptures, à commander, lots périmés et bientôt périmés,
        valeur à risque de péremption, rappels en cours, espèces à déposer, comptages à approuver,
        stupéfiants pas comptés depuis plus d'un mois."""
        resultat = {p.id: defaultdict(float) for p in pharmacies}
        Quant = self.env["stock.quant"].sudo()
        for pharmacie, valeur in self._valeur_du_stock(pharmacies).items():
            resultat[pharmacie.id]["valeur_stock"] = valeur
        # Ruptures et « à commander » en une lecture de la couverture (vue SQL calculée à chaque lecture).
        for ligne in self.env["chantrea.couverture.stock"].sudo().search_fetch(
                Domain.OR([self._domaine_ruptures(pharmacies),
                           [("pharmacie_id", "in", pharmacies.ids), ("a_commander", "=", True)]]),
                ["pharmacie_id", "medicament", "stock_vendable", "vendu_90", "a_commander"]):
            valeurs = resultat[ligne.pharmacie_id.id]
            if ligne.medicament and ligne.stock_vendable <= 0 and ligne.vendu_90 > 0:
                valeurs["ruptures"] += 1
            if ligne.a_commander:
                valeurs["a_commander"] += 1
        for pharmacie, valeur in self.env["chantrea.risque.peremption"].sudo()._read_group(
                [("pharmacie_id", "in", pharmacies.ids)], ["pharmacie_id"], ["valeur_a_risque:sum"]):
            resultat[pharmacie.id]["risque_peremption"] = valeur or 0.0
        for rappel in self.env["chantrea.rappel"].sudo().search([("state", "=", "active")]):
            for pharmacie in rappel.stock_ids.pharmacie_id & pharmacies:
                resultat[pharmacie.id]["rappels"] += 1
        for pharmacie, nombre in self.env["chantrea.inventaire"].sudo()._read_group(
                [("pharmacie_id", "in", pharmacies.ids), ("state", "=", "approval")], ["pharmacie_id"], ["__count"]):
            resultat[pharmacie.id]["a_approuver"] = nombre
        avec_stupefiants = Quant._read_group(
            [("chantrea_pharmacie_id", "in", pharmacies.ids), ("location_id.usage", "=", "internal"),
             ("quantity", ">", 0), ("product_id.product_tmpl_id.chantrea_delivrance", "=", "stupefiant")],
            ["chantrea_pharmacie_id"], [])
        limite = self._aujourd_hui_du_tableau() - timedelta(days=JOURS_STUPEFIANTS)
        for (pharmacie,) in avec_stupefiants:
            dernier = pharmacie.dernier_comptage_stupefiants
            resultat[pharmacie.id]["stupefiants_a_compter"] = 1 if not dernier or dernier < limite else 0
        for pharmacie in pharmacies:
            valeurs = resultat[pharmacie.id]
            valeurs["perimes"] = pharmacie.nb_lots_perimes
            valeurs["bientot_perimes"] = pharmacie.nb_lots_bientot_perimes
            valeurs["a_deposer"] = pharmacie.a_deposer_valeur
        return resultat

    def _valeur_du_stock(self, pharmacies):
        """{pharmacie: valeur du stock}. Odoo calcule la valeur quant par quant, en Python (champ non stocké) :
        25 s pour une pharmacie de 1 500 médicaments (lot 16, PERFORMANCES.md). Au coût standard ou moyen, elle vaut
        quantité × coût du produit dans la branche : lue dans la vue « Stock value by pharmacy » (lot 20 : même
        chiffre que cet écran, en une requête). Un produit au coût FIFO ou valorisé par lot garde le calcul d'Odoo."""
        Quant = self.env["stock.quant"].sudo()
        Produit = self.env["product.product"].sudo()
        domaine = [("chantrea_pharmacie_id", "in", pharmacies.ids), ("location_id.usage", "=", "internal"),
                   ("quantity", "!=", 0), ("owner_id", "=", False)]
        par_lot = Produit.search([("lot_valuated", "=", True)])
        categories = self.env["product.category"].sudo().search([])
        fifo = {}  # société → produits valorisés par Odoo
        for societe in pharmacies.company_id:
            categories_fifo = categories.with_company(societe).filtered(lambda c: c.property_cost_method == "fifo")
            fifo[societe] = par_lot | (Produit.search([("categ_id", "in", categories_fifo.ids)])
                                       if categories_fifo else Produit)
        valeurs = defaultdict(float)
        Valeur = self.env["chantrea.valeur.stock"].sudo()
        sans_fifo = pharmacies.filtered(lambda p: not fifo[p.company_id])
        for pharmacie, valeur in Valeur._read_group([("pharmacie_id", "in", sans_fifo.ids)], ["pharmacie_id"],
                                                    ["valeur:sum"]):
            valeurs[pharmacie] += valeur
        for pharmacie in pharmacies - sans_fifo:
            produits = fifo[pharmacie.company_id]
            for (valeur,) in Valeur._read_group([("pharmacie_id", "=", pharmacie.id),
                                                 ("product_id", "not in", produits.ids)], [], ["valeur:sum"]):
                valeurs[pharmacie] += valeur
            valeurs[pharmacie] += sum(Quant.with_company(pharmacie.company_id).search(
                domaine + [("chantrea_pharmacie_id", "=", pharmacie.id), ("product_id", "in", produits.ids)]
            ).mapped("value"))
        return valeurs

    @staticmethod
    def _domaine_ruptures(pharmacies):
        """Rupture : médicament vendu ces 90 derniers jours, sans stock vendable."""
        return [("pharmacie_id", "in", pharmacies.ids), ("medicament", "=", True),
                ("stock_vendable", "<=", 0), ("vendu_90", ">", 0)]

    # ------------------------------------------------------------------
    # Mise en forme pour la page
    # ------------------------------------------------------------------
    def _action(self, xmlid, domaine=(), contexte=None):
        """Action d'une analyse ou d'une liste existante, restreinte (pharmacies, dates)."""
        action = self.env["ir.actions.actions"]._for_xml_id(xmlid)
        if action.get("type") == "ir.actions.server":
            return False
        existant = action.get("domain") or []
        if isinstance(existant, str):
            existant = safe_eval(existant, {"uid": self.env.uid})
        action["domain"] = list(existant) + list(domaine)
        if contexte:
            ancien = action.get("context") or {}
            if isinstance(ancien, str):
                ancien = safe_eval(ancien, {"uid": self.env.uid})
            action["context"] = {**ancien, **contexte}
        return action

    def _tuiles(self, pharmacies, bornes, courant, precedent, an_dernier):
        _ = self.env._
        totaux = self._totaux(courant)
        totaux_precedent = self._totaux(precedent) if precedent is not None else None
        totaux_an_dernier = self._totaux(an_dernier)
        debut, fin = bornes["courante"]
        debut_utc, fin_utc = self._instant_utc(debut), self._instant_utc(fin)
        par_dates = [("date", ">=", fields.Datetime.to_string(debut_utc)),
                     ("date", "<", fields.Datetime.to_string(fin_utc))]
        ventes = self._action("chantrea_pharmacie_registres.action_ventes_pharmacies",
                              [("chantrea_pharmacie_id", "in", pharmacies.ids)] + par_dates)
        dates_locales = [("date", ">=", fields.Date.to_string(debut)), ("date", "<", fields.Date.to_string(fin))]
        # Textes d'aide calculés à part : un appel _() en fin de tuple trompe l'extraction des termes à traduire.
        aide_ventes = _("Paid tickets, refunds excluded")
        aide_inventaire = _("Validated stock counts, at cost")
        devise = self.env.company.sudo().root_id.currency_id
        aide_equilibrage = _("%(expiry)s saved from expiry, %(purchase)s purchases avoided",
                             expiry=format_amount(self.env, totaux["perte_evitee"], devise),
                             purchase=format_amount(self.env, totaux["achat_evite"], devise))
        if totaux["clotures_signalees"]:
            aide_caisse = _("%s closing(s) to explain", int(totaux["clotures_signalees"]))
        else:
            aide_caisse = _("Counted at closing, net")
        definitions = [
            ("ca", _("Sales (excl. tax)"), "monetaire", 1, ventes, None),
            ("marge", _("Margin"), "monetaire", 1, ventes, None),
            ("taux_marge", _("Margin rate"), "pourcent", 1, ventes, None),
            ("ventes", _("Sales count"), "nombre", 1, ventes, aide_ventes),
            ("panier", _("Average basket"), "monetaire", 1, ventes, None),
            ("ecarts_inventaire", _("Stock variances"), "monetaire", 0,
             self._action("chantrea_pharmacie_registres.action_ecarts_inventaire",
                          [("pharmacie_id", "in", pharmacies.ids)] + dates_locales), aide_inventaire),
            ("pertes", _("Losses destroyed"), "monetaire", -1,
             self._action("chantrea_pharmacie_registres.action_pertes",
                          [("pharmacie_id", "in", pharmacies.ids)] + dates_locales), None),
            ("ecart_caisse", _("Cash differences"), "monetaire", 0,
             self._action("chantrea_pharmacie_registres.action_ecarts_caisse",
                          [("chantrea_pharmacie_id", "in", pharmacies.ids),
                           ("stop_at", ">=", fields.Datetime.to_string(debut_utc)),
                           ("stop_at", "<", fields.Datetime.to_string(fin_utc))]), aide_caisse),
            ("equilibrage", _("Stock balancing gains"), "monetaire", 1,
             self._action("chantrea_pharmacie_registres.action_equilibrage_gains",
                          ["|", ("source_id", "in", pharmacies.ids), ("destination_id", "in", pharmacies.ids),
                           ("date_recue", ">=", fields.Datetime.to_string(debut_utc)),
                           ("date_recue", "<", fields.Datetime.to_string(fin_utc))]), aide_equilibrage),
        ]
        return [{
            "cle": cle, "libelle": libelle, "format": format_, "sens": sens, "action": action, "detail": detail,
            "valeur": totaux[cle],
            "precedente": totaux_precedent[cle] if totaux_precedent is not None else None,
            "an_dernier": totaux_an_dernier[cle],
        } for cle, libelle, format_, sens, action, detail in definitions]

    def _tuiles_du_jour(self, pharmacies, instantanes):
        _ = self.env._
        totaux = self._totaux(instantanes)
        par_pharmacie = [("pharmacie_id", "in", pharmacies.ids)]
        couverture = "chantrea_pharmacie_registres.action_couverture_stock"
        quants = self.env["stock.quant"].sudo()

        def peremption(quoi):
            action = quants._chantrea_action_peremption(quoi)
            action["domain"] = action["domain"] + [("chantrea_pharmacie_id", "in", pharmacies.ids)]
            return action

        definitions = [
            ("valeur_stock", _("Stock value"), "monetaire", None,
             self._action("chantrea_pharmacie_registres.action_valeur_stock",
                          [("pharmacie_id", "in", pharmacies.ids)])),
            ("ruptures", _("Out of stock"), "nombre", "danger",
             self._action(couverture, self._domaine_ruptures(pharmacies))),
            ("a_commander", _("To order"), "nombre", "warning",
             self._action(couverture, par_pharmacie + [("a_commander", "=", True)])),
            ("perimes", _("Expired lots in stock"), "nombre", "danger", peremption("perimes")),
            ("bientot_perimes", _("Lots expiring soon"), "nombre", "warning", peremption("proches")),
            ("risque_peremption", _("Value at risk of expiry"), "monetaire", "warning",
             self._action("chantrea_pharmacie_registres.action_risque_peremption", par_pharmacie)),
            ("rappels", _("Recalls in progress"), "nombre", "danger",
             self._action("chantrea_pharmacie_registres.action_rappels", [("state", "=", "active")])),
            ("a_deposer", _("Cash to deposit"), "monetaire", None,
             self._action("chantrea_pharmacie_registres.action_depots_banque", par_pharmacie)),
        ]
        aides = {
            "ruptures": _("Medicines sold in the last 90 days, no sellable stock"),
            "a_commander": _("Stock and incoming last less than the supplier lead time"),
            "risque_peremption": _("Lots that will expire before they are sold"),
        }
        return [{"cle": cle, "libelle": libelle, "format": format_, "alerte": alerte if totaux[cle] else None,
                 "valeur": totaux[cle], "action": action, "detail": aides.get(cle)}
                for cle, libelle, format_, alerte, action in definitions]

    def _lignes_par_pharmacie(self, pharmacies, courant, an_dernier):
        lignes = []
        for pharmacie in pharmacies:
            valeurs = self._totaux({pharmacie.id: courant[pharmacie.id]})
            passe = self._totaux({pharmacie.id: an_dernier[pharmacie.id]})
            lignes.append({
                "id": pharmacie.id, "name": pharmacie.name, "ca": valeurs["ca"], "ca_an_dernier": passe["ca"],
                "taux_marge": valeurs["taux_marge"], "ventes": valeurs["ventes"], "panier": valeurs["panier"],
                "ecarts_inventaire": valeurs["ecarts_inventaire"], "pertes": valeurs["pertes"],
                "ecart_caisse": valeurs["ecart_caisse"],
            })
        return lignes

    def _graphique(self, pharmacies, fin):
        """Chiffre d'affaires hors taxes des 13 mois qui finissent avec la période, par pharmacie. Les mois finis
        depuis plus d'un mois sont gardés (``chantrea.tableau.mois``) : seuls le mois en cours et le précédent sont
        relus dans les lignes de vente (lot 20 : 13 mois de 10 pharmacies relus à chaque ouverture, plus de 2 s)."""
        mois = periodes.mois_du_graphique(fin)
        fuseau = self._fuseau_du_tableau()
        limite = self._aujourd_hui_du_tableau().replace(day=1) - relativedelta(months=1)
        finis = [jour for jour in mois if jour < limite]
        Memoire = self.env["chantrea.tableau.mois"].sudo()
        gardes = Memoire.search_fetch([("pharmacie_id", "in", pharmacies.ids), ("mois", "in", finis),
                                       ("fuseau", "=", fuseau)], ["pharmacie_id", "mois", "montant"])
        montants = {(g.pharmacie_id.id, g.mois): g.montant for g in gardes}
        manquants = [jour for jour in finis if any((p.id, jour) not in montants for p in pharmacies)]
        if manquants:
            lus = self._ventes_par_mois(pharmacies, manquants[0], manquants[-1] + relativedelta(months=1), fuseau)
            nouveaux = [{"pharmacie_id": p.id, "mois": jour, "fuseau": fuseau, "montant": lus.get((p.id, jour), 0.0)}
                        for jour in manquants for p in pharmacies if (p.id, jour) not in montants]
            try:
                with self.env.cr.savepoint():
                    Memoire.create(nouveaux)
            except psycopg2.IntegrityError:  # gardés au même instant par un autre utilisateur
                pass
            montants.update({cle: valeur for cle, valeur in lus.items() if cle[1] in manquants})
            for jour in manquants:
                for p in pharmacies:
                    montants.setdefault((p.id, jour), 0.0)
        recents = [jour for jour in mois if jour >= limite]
        if recents:
            montants.update(self._ventes_par_mois(pharmacies, recents[0], recents[-1] + relativedelta(months=1),
                                                  fuseau))
        return {
            "mois": [jour.isoformat() for jour in mois],
            "series": [{"name": p.name, "valeurs": [round(montants.get((p.id, jour), 0.0), 2) for jour in mois]}
                       for p in pharmacies],
        }

    def _ventes_par_mois(self, pharmacies, debut, fin, fuseau):
        """{(pharmacie, premier jour du mois): chiffre d'affaires hors taxes} des mois de ``debut`` à ``fin``
        (exclu)."""
        self.env.cr.execute("""
            SELECT c.chantrea_pharmacie_id,
                   date_trunc('month', o.date_order AT TIME ZONE 'UTC' AT TIME ZONE %s)::date,
                   SUM(l.price_subtotal / COALESCE(NULLIF(o.currency_rate, 0), 1.0))
              FROM pos_order_line l
              JOIN pos_order o ON o.id = l.order_id
              JOIN pos_session s ON s.id = o.session_id
              JOIN pos_config c ON c.id = s.config_id
             WHERE o.state IN %s AND o.date_order >= %s AND o.date_order < %s
               AND c.chantrea_pharmacie_id = ANY(%s)
             GROUP BY 1, 2""", [fuseau, ETATS_VENDUS, self._instant_utc(debut), self._instant_utc(fin),
                                pharmacies.ids])
        return {(pharmacie_id, jour): montant for pharmacie_id, jour, montant in self.env.cr.fetchall()}

    def _points_attention(self, pharmacies, instantanes, courant):
        _ = self.env._
        plusieurs = len(pharmacies) > 1
        seuil_depot = self.env.company.sudo().root_id.chantrea_depot_seuil
        points = []
        # Ventes à vérifier pas encore vérifiées, et en retard (lot 25, D121, D122).
        Vente = self.env["pos.order"].sudo()
        domaine = [("chantrea_pharmacie_id", "in", pharmacies.ids), ("chantrea_a_verifier", "=", True),
                   ("chantrea_verifiee", "=", False)]
        a_verifier = dict(Vente._read_group(domaine, ["chantrea_pharmacie_id"], ["__count"]))
        en_retard = dict(Vente._read_group(domaine + [("chantrea_en_retard", "=", True)], ["chantrea_pharmacie_id"],
                                           ["__count"]))
        # Transferts proposés en attente d'un manager (lot 26, D125), comptés chez la pharmacie qui recevrait.
        a_decider = dict(self.env["chantrea.equilibrage"].sudo()._read_group(
            [("destination_id", "in", pharmacies.ids), ("state", "=", "proposee")], ["destination_id"], ["__count"]))
        for pharmacie in pharmacies:
            jour, periode = instantanes[pharmacie.id], courant[pharmacie.id]
            messages = []
            ventes, retard = a_verifier.get(pharmacie, 0), en_retard.get(pharmacie, 0)
            if retard:
                messages.append(("danger", _("%(count)s sale(s) to check, %(late)s late", count=ventes, late=retard)))
            elif ventes:
                messages.append(("warning", _("%s sale(s) to check", ventes)))
            if jour["perimes"]:
                messages.append(("danger", _("%s expired lot(s) still in stock, outside quarantine", int(jour["perimes"]))))
            if jour["rappels"]:
                messages.append(("danger", _("%s lot recall(s) in progress", int(jour["rappels"]))))
            if pharmacie.etat_licence in ("a_renouveler", "expiree"):
                messages.append(("danger" if pharmacie.etat_licence == "expiree" else "warning",
                                 _("Licence: %s", dict(pharmacie._fields["etat_licence"]._description_selection(
                                     self.env))[pharmacie.etat_licence])))
            if jour["ruptures"]:
                messages.append(("warning", _("%s medicine(s) out of stock", int(jour["ruptures"]))))
            if jour["a_approuver"]:
                messages.append(("warning", _("%s stock count(s) to approve", int(jour["a_approuver"]))))
            if jour["stupefiants_a_compter"]:
                messages.append(("warning", _("Narcotics not counted for more than a month")))
            if periode["clotures_signalees"]:
                messages.append(("warning", _("%s cash closing(s) with a difference to explain",
                                              int(periode["clotures_signalees"]))))
            if a_decider.get(pharmacie):
                messages.append(("warning", _("%s stock transfer(s) from another pharmacy to decide",
                                              a_decider[pharmacie])))
            if seuil_depot and jour["a_deposer"] > seuil_depot:
                messages.append(("warning", _("Cash to deposit at the bank: %s",
                                              format_amount(self.env, jour["a_deposer"], pharmacie.currency_id))))
            for niveau, texte in messages:
                points.append({"niveau": niveau, "pharmacie": pharmacie.name if plusieurs else False, "texte": texte})
        return sorted(points, key=lambda point: point["niveau"] != "danger")

    # ------------------------------------------------------------------
    # Résumé hebdomadaire par courriel (D74)
    # ------------------------------------------------------------------
    @api.model
    def _cron_resume_hebdomadaire(self):
        """Le lundi à 7 h : semaine passée, consolidé aux managers, sa pharmacie au pharmacien responsable."""
        if not self.env.company.sudo().root_id.chantrea_resume_hebdo:
            return
        managers = self.env.ref(MANAGERS).all_user_ids.filtered(lambda u: u.active and not u.share and u.email)
        responsables = self.sudo().search([]).pharmacien_responsable_id.user_id.filtered(
            lambda u: u.active and not u.share and u.email) - managers
        for destinataire in managers | responsables:
            try:
                self._envoyer_resume(destinataire)
            except AccessError:
                continue  # plus aucune pharmacie visible
        _logger.info("Résumé hebdomadaire des pharmacies envoyé à %d destinataire(s).", len(managers | responsables))

    def _envoyer_resume(self, destinataire):
        langue = destinataire.lang or self.env.lang or "en_US"
        moi = self.with_user(destinataire).with_context(lang=langue)
        donnees = moi.tableau_de_bord("week", -1)
        corps = moi._corps_resume(donnees)
        sujet = moi.env._("Pharmacies: %s", donnees["libelles"]["courante"])
        societe = self.env.company.sudo().root_id
        self.env["mail.mail"].sudo().create({
            "subject": sujet, "body_html": corps, "auto_delete": True,
            "email_from": societe.email_formatted or self.env.user.email_formatted,
            "recipient_ids": [(4, destinataire.partner_id.id)],
        })

    def _corps_resume(self, donnees):
        env = self.env
        devise = env["res.currency"].browse(donnees["devise_id"])

        def montant(valeur):
            return format_amount(env, valeur or 0.0, devise)

        def formater(valeur, format_):
            if valeur is None:
                return ""
            if format_ == "monetaire":
                return montant(valeur)
            if format_ == "pourcent":
                return f"{formatLang(env, valeur, digits=1)} %"
            return formatLang(env, valeur, digits=0)

        def evolution(valeur, reference, format_):
            if reference is None:
                return ""
            if format_ == "pourcent":
                return f"{'+' if valeur >= reference else ''}{formatLang(env, valeur - reference, digits=1)} pt"
            if not reference:
                return "–"
            ecart = 100.0 * (valeur - reference) / abs(reference)
            return f"{'+' if ecart >= 0 else ''}{formatLang(env, ecart, digits=0)} %"

        lignes = [{"libelle": t["libelle"], "valeur": formater(t["valeur"], t["format"]),
                   "precedente": evolution(t["valeur"], t["precedente"], t["format"]),
                   "an_dernier": evolution(t["valeur"], t["an_dernier"], t["format"]),
                   "detail": t["detail"]} for t in donnees["indicateurs"]]
        couleurs = {"danger": "#b42318", "warning": "#8a5a00"}
        du_jour = [{"libelle": t["libelle"], "valeur": formater(t["valeur"], t["format"]),
                    "couleur": couleurs.get(t["alerte"], "#17302b")} for t in donnees["instantanes"]]
        par_pharmacie = [{**ligne, "ca": montant(ligne["ca"]), "panier": montant(ligne["panier"]),
                          "taux_marge": f"{formatLang(env, ligne['taux_marge'], digits=1)} %",
                          "ventes": formatLang(env, ligne["ventes"], digits=0),
                          "an_dernier": evolution(ligne["ca"], ligne["ca_an_dernier"], "monetaire")}
                         for ligne in donnees["par_pharmacie"]]
        url = f"{self.get_base_url()}/odoo/pharmacy-dashboard"
        pharmacies = [p["name"] for p in donnees["pharmacies"]]
        return env["ir.qweb"]._render("chantrea_pharmacie_tableau.courriel_resume", {
            "lignes": lignes, "du_jour": du_jour, "par_pharmacie": par_pharmacie, "attention": donnees["attention"],
            "libelles": donnees["libelles"], "url": url, "pharmacies": ", ".join(pharmacies), "couleurs": couleurs,
        })


class ChantreaTableauMois(models.Model):
    """Chiffre d'affaires hors taxes d'un mois fini d'une pharmacie, gardé pour le graphique du tableau de bord
    (écrit en sudo par le tableau de bord ; un mois fini depuis plus d'un mois ne change plus)."""
    _name = "chantrea.tableau.mois"
    _description = "Dashboard: sales of a past month"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, ondelete="cascade",
                                   index=True)
    mois = fields.Date(string="Month", required=True)
    fuseau = fields.Char(string="Time zone", required=True)
    montant = fields.Float(string="Sales excl. taxes")

    _mois_unique = models.Constraint("UNIQUE(pharmacie_id, mois, fuseau)", "One amount per pharmacy and month.")
