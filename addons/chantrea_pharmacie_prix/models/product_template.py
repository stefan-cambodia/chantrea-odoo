"""Prix de vente calculé (lot 27, D128, D129) et historique des prix publics (D130).

Prix calculé = coût de référence × coefficient, arrondi au pas supérieur. Le coefficient vient du médicament, sinon
de sa classe thérapeutique (ou d'une classe parente), sinon de sa catégorie (ou d'une parente), sinon du réglage
de la société mère ; le pas d'arrondi suit le même chemin (sans le médicament). Coût de référence : dernier prix
d'achat à l'unité, toutes pharmacies (commandes confirmées, lot 15), sinon le coût d'Odoo le plus haut des
pharmacies. Le prix calculé n'est jamais appliqué seul : il est proposé à un manager (chantrea.prix.changement).
"""
import logging
import math
from contextvars import ContextVar

from odoo import api, fields, models

from .referentiels import verifier_manager, verifier_manager_creation

_logger = logging.getLogger(__name__)

# Origine d'un changement du prix public en cours (proposition validée) : variable du serveur, que l'appelant ne
# peut pas fournir (contrairement au contexte), lue par l'historique.
ORIGINE_PRIX = ContextVar("chantrea_origine_prix", default=None)


def arrondi_haut(prix, pas):
    """Arrondi au multiple supérieur du pas (0,081 → 0,10 au pas de 0,05) ; sans pas, au centime."""
    if pas <= 0:
        return round(prix, 2)
    return round(math.ceil(round(prix / pas, 6)) * pas, 6)


class ProductTemplate(models.Model):
    _inherit = "product.template"

    chantrea_prix_coefficient = fields.Float(
        string="Own price coefficient", digits=(6, 3),
        help="Sale price = reference cost × this coefficient. 0: the coefficient of the therapeutic class, "
             "else of the product category.")
    chantrea_prix_manuel = fields.Boolean(
        string="Price set by hand",
        help="The sale price is never recomputed nor proposed: it is changed by hand only.")
    chantrea_etiquette_a_imprimer = fields.Boolean(
        string="Shelf label to print", copy=False, readonly=True,
        help="The sale price changed since the last shelf label printed in the pharmacy format.")
    chantrea_prix_historique_ids = fields.One2many(
        "chantrea.prix.historique", "product_tmpl_id", string="Price history", readonly=True)

    # ------------------------------------------------------------------
    # Politique de prix
    # ------------------------------------------------------------------
    def _chantrea_regle_prix(self, racine=None):
        """(coefficient, pas d'arrondi) du produit : médicament, classe et ses parentes, catégorie et ses
        parentes, société mère."""
        self.ensure_one()
        racine = racine or self.env.company.sudo().root_id
        chaines = []
        if self.chantrea_medicament and self.chantrea_classe_id:
            classe, classes = self.sudo().chantrea_classe_id, []
            while classe:
                classes.append(classe)
                classe = classe.parent_id
            chaines.append(classes)
        categorie, categories = self.sudo().categ_id, []
        while categorie:
            categories.append(categorie)
            categorie = categorie.parent_id
        chaines.append(categories)
        coefficient = self.chantrea_prix_coefficient
        pas = 0.0
        for chaine in chaines:
            for noeud in chaine:
                coefficient = coefficient or noeud.chantrea_prix_coefficient
                pas = pas or noeud.chantrea_prix_arrondi
        return coefficient or racine.chantrea_prix_coefficient, pas or racine.chantrea_prix_arrondi

    def _chantrea_couts_reference(self):
        """{modèle: coût de référence à l'unité} : prix du dernier achat confirmé (toutes pharmacies, tous
        fournisseurs), sinon le coût d'Odoo le plus haut des pharmacies."""
        Prix = self.env["chantrea.prix.fournisseur"].sudo()
        self.env.flush_all()
        Prix.invalidate_model()  # vue SQL : relue après les commandes confirmées dans la même transaction
        couts, dates = {}, {}
        for ligne in Prix.search_fetch([("product_tmpl_id", "in", self.ids), ("dernier_achat", "!=", False),
                                        ("dernier_prix", ">", 0)],
                                       ["product_tmpl_id", "dernier_achat", "dernier_prix"]):
            modele = ligne.product_tmpl_id
            if modele.id not in dates or ligne.dernier_achat > dates[modele.id]:
                dates[modele.id], couts[modele.id] = ligne.dernier_achat, ligne.dernier_prix
        sans_achat = self.filtered(lambda m: m.id not in couts)
        if sans_achat:
            societes = self.env["chantrea.pharmacie"].sudo().search([]).company_id
            for societe in societes:
                for modele in sans_achat.sudo().with_company(societe):
                    couts[modele.id] = max(couts.get(modele.id, 0.0), modele.product_variant_id.standard_price)
        return {modele: couts.get(modele.id, 0.0) for modele in self}

    def _chantrea_prix_calcules(self):
        """{modèle: valeurs du prix calculé} pour les produits dont le prix se calcule (vendus, pas à la main,
        avec un coefficient et un coût)."""
        racine = self.env.company.sudo().root_id
        modeles = self.filtered(lambda m: m.sale_ok and not m.chantrea_prix_manuel)
        couts = modeles._chantrea_couts_reference()
        resultat = {}
        for modele in modeles:
            coefficient, pas = modele._chantrea_regle_prix(racine)
            cout = couts[modele]
            if coefficient <= 0 or cout <= 0:
                continue
            prix = arrondi_haut(cout * coefficient, max(pas, 0.0))
            if prix <= 0:  # coût minuscule sans pas d'arrondi : rien à proposer (audit du lot 31)
                continue
            resultat[modele] = {"cout_reference": cout, "coefficient": coefficient, "arrondi": pas,
                                "prix_calcule": prix}
        return resultat

    def _chantrea_proposer_prix(self, origine="calcul", commande=None):
        """Propose les prix calculés qui s'écartent du prix public de plus du seuil (D130) : une proposition
        ouverte par produit, mise à jour ; un prix refusé n'est pas reproposé tant que le calcul donne le même."""
        Changement = self.env["chantrea.prix.changement"].sudo()
        seuil = self.env.company.sudo().root_id.chantrea_prix_seuil
        calcules = self._chantrea_prix_calcules()
        ouvertes = {c.product_tmpl_id: c for c in Changement.search(
            [("product_tmpl_id", "in", self.ids), ("state", "=", "proposee")])}
        refusees = {}
        for refus in Changement.search([("product_tmpl_id", "in", self.ids), ("state", "=", "refusee")],
                                       order="decide_le desc, id desc"):
            refusees.setdefault(refus.product_tmpl_id, refus.prix_calcule)
        nouvelles = []
        a_retirer = Changement
        for modele in self:
            valeurs = calcules.get(modele)
            ouverte = ouvertes.get(modele)
            ancien = modele.list_price
            if valeurs:
                ecart = abs(valeurs["prix_calcule"] - ancien) / ancien * 100.0 if ancien else 100.0
                if ecart <= seuil + 1e-9 or abs(refusees.get(modele, -1) - valeurs["prix_calcule"]) < 1e-6:
                    valeurs = None
            if not valeurs:
                a_retirer |= ouverte or Changement
                continue
            valeurs.update(ancien_prix=ancien, origine=origine,
                           purchase_order_id=commande.id if commande else False)
            if ouverte:
                if abs(ouverte.prix_calcule - valeurs["prix_calcule"]) > 1e-6:
                    valeurs["nouveau_prix"] = valeurs["prix_calcule"]
                else:  # même prix : la proposition garde son origine (achat qui l'a fait naître)
                    del valeurs["origine"], valeurs["purchase_order_id"]
                ouverte.write(valeurs)
            else:
                nouvelles.append(dict(valeurs, product_tmpl_id=modele.id, nouveau_prix=valeurs["prix_calcule"]))
        a_retirer.unlink()
        return Changement.create(nouvelles) | Changement.browse([o.id for o in ouvertes.values()]).exists()

    @api.model
    def _cron_prix(self):
        """Chaque nuit : prix calculés de tous les produits vendus, propositions mises à jour."""
        modeles = self.sudo().search([("sale_ok", "=", True), ("chantrea_prix_manuel", "=", False)])
        propositions = modeles._chantrea_proposer_prix("calcul")
        _logger.info("Prix de vente : %d proposition(s) à valider.", len(propositions))
        return propositions

    # ------------------------------------------------------------------
    # Historique du prix public (D130) : toute modification, à la main comprise
    # ------------------------------------------------------------------
    @api.model_create_multi
    def create(self, vals_list):
        verifier_manager_creation(self, vals_list)
        return super().create(vals_list)

    def write(self, vals):
        cible = verifier_manager(self, vals)
        if cible.env.su and not self.env.su:  # politique de prix seule, par un manager
            return super(ProductTemplate, cible).write(vals)
        if "list_price" not in vals:
            return super().write(vals)
        anciens = {modele.id: modele.list_price for modele in self}
        resultat = super().write(vals)
        origine, changement = ORIGINE_PRIX.get() or ("manuel", False)
        historique = [{
            "product_tmpl_id": modele.id, "ancien_prix": anciens[modele.id], "nouveau_prix": modele.list_price,
            "origine": origine, "changement_id": changement, "user_id": self.env.uid,
        } for modele in self if abs(anciens[modele.id] - modele.list_price) > 1e-9]
        if historique:
            self.env["chantrea.prix.historique"].sudo().create(historique)
            self.browse([h["product_tmpl_id"] for h in historique]).sudo().write(
                {"chantrea_etiquette_a_imprimer": True})
        return resultat

    def action_chantrea_imprimer_etiquettes(self):
        """Étiquettes de rayon au format des pharmacies (D131)."""
        action = self.env["ir.actions.act_window"]._for_xml_id("product.action_open_label_layout")
        action["context"] = {"default_product_tmpl_ids": self.ids, "default_print_format": "chantrea_3x8"}
        return action


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _chantrea_taxes_vente(self, societe):
        self.ensure_one()
        return self.sudo().taxes_id._filter_taxes_by_company(societe)

    def _chantrea_hors_taxes(self, prix, societe):
        """Prix hors taxes d'un prix public (taxes de vente de la société, comprises ou non dans le prix)."""
        taxes = self._chantrea_taxes_vente(societe)
        if not taxes or not any(taxes.mapped("price_include")):
            return prix
        return taxes.compute_all(prix, currency=societe.currency_id, product=self)["total_excluded"]

    def _chantrea_toutes_taxes(self, prix, societe):
        """Prix payé par le client (taxes comprises) d'un prix public."""
        taxes = self._chantrea_taxes_vente(societe)
        if not taxes:
            return prix
        return taxes.compute_all(prix, currency=societe.currency_id, product=self)["total_included"]
