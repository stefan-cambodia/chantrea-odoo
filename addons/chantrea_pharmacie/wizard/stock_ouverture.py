"""Stock d'ouverture d'une pharmacie, importé d'un fichier CSV et validé par inventaire.

Le stock entre par un ajustement d'inventaire (mouvements validés depuis l'emplacement
d'inventaire) et non par une modification directe des quantités : le registre des stupéfiants et
la valorisation partent ainsi d'un solde juste (D42). Les lots sont créés avec leur date de
péremption ; un lot déjà périmé va directement en quarantaine.
"""
import base64
import calendar
import csv
import io
from collections import defaultdict
from datetime import datetime, time

from odoo import api, fields, models
from odoo.exceptions import UserError

# En-têtes acceptés (minuscules) pour chaque colonne du fichier.
COLONNES = {
    "produit": ("product", "default_code", "internal reference", "barcode"),
    "lot": ("lot", "lot_name", "lot number", "batch"),
    "peremption": ("expiration_date", "expiry", "expiry date", "exp"),
    "quantite": ("quantity", "qty"),
    "cout": ("unit_cost", "cost"),
}


def lire_date(texte):
    """AAAA-MM-JJ, JJ/MM/AAAA, MM/AAAA ou AAAA-MM (fin du mois, comme sur les boîtes) ; None sinon."""
    texte = (texte or "").strip()
    for format_ in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texte, format_).date()
        except ValueError:
            pass
    for format_ in ("%m/%Y", "%Y-%m"):
        try:
            debut = datetime.strptime(texte, format_).date()
        except ValueError:
            continue
        return debut.replace(day=calendar.monthrange(debut.year, debut.month)[1])
    return None


def lire_nombre(texte):
    texte = (texte or "").strip().replace(" ", "")
    if not texte:
        return None
    if "," in texte and "." not in texte:
        texte = texte.replace(",", ".")  # 12,5
    return float(texte.replace(",", ""))


class ChantreaStockOuverture(models.TransientModel):
    _name = "chantrea.stock.ouverture"
    _description = "Opening stock of a pharmacy"

    pharmacie_id = fields.Many2one("chantrea.pharmacie", string="Pharmacy", required=True, readonly=True)
    fichier = fields.Binary(string="File (CSV)")
    nom_fichier = fields.Char(string="File name")
    ligne_ids = fields.One2many("chantrea.stock.ouverture.ligne", "assistant_id", string="Lines", readonly=True)
    nb_erreurs = fields.Integer(compute="_compute_resume", string="Errors")
    nb_perimes = fields.Integer(compute="_compute_resume", string="Expired lots")

    @api.depends("ligne_ids.erreur", "ligne_ids.perime")
    def _compute_resume(self):
        for assistant in self:
            assistant.nb_erreurs = len(assistant.ligne_ids.filtered("erreur"))
            assistant.nb_perimes = len(assistant.ligne_ids.filtered("perime"))

    def _rouvrir(self):
        return {"type": "ir.actions.act_window", "res_model": self._name, "res_id": self.id,
                "view_mode": "form", "target": "new", "name": self.env._("Opening stock")}

    # ------------------------------------------------------------------
    # Lecture du fichier
    # ------------------------------------------------------------------
    def _lignes_du_fichier(self):
        """Lignes du CSV sous forme de dictionnaires {colonne: texte}, avec leur numéro de ligne."""
        try:
            texte = base64.b64decode(self.fichier).decode("utf-8-sig")
        except (UnicodeDecodeError, ValueError):
            raise UserError(self.env._("The file must be a CSV file encoded in UTF-8.")) from None
        try:
            dialecte = csv.Sniffer().sniff(texte.split("\n", 1)[0], delimiters=",;\t")
        except csv.Error:
            dialecte = csv.excel
        lecteur = csv.reader(io.StringIO(texte), dialecte)
        entetes = [entete.strip().lower() for entete in next(lecteur, [])]
        positions = {}
        for colonne, alias in COLONNES.items():
            position = next((entetes.index(a) for a in alias if a in entetes), None)
            if position is not None:
                positions[colonne] = position
        manquantes = [COLONNES[c][0] for c in ("produit", "quantite") if c not in positions]
        if manquantes:
            raise UserError(self.env._("Missing columns: %s. Use the template (product, lot, expiration_date, "
                                       "quantity, unit_cost).", ", ".join(manquantes)))
        for numero, valeurs in enumerate(lecteur, start=2):
            if not any(v.strip() for v in valeurs):
                continue
            yield numero, {c: (valeurs[p].strip() if p < len(valeurs) else "") for c, p in positions.items()}

    def _trouver_produit(self, reference):
        Produit = self.env["product.product"]
        for champ in ("default_code", "barcode", "name"):
            produits = Produit.search([(champ, "=", reference)], limit=2)
            if produits:
                return produits
        return Produit

    def action_lire(self):
        self.ensure_one()
        if not self.fichier:
            raise UserError(self.env._("Choose the file to import."))
        self.ligne_ids.unlink()
        maintenant = fields.Datetime.now()
        Lot = self.env["stock.lot"]
        valeurs_lignes = []
        for numero, colonnes in self._lignes_du_fichier():
            erreurs = []
            produit = self._trouver_produit(colonnes.get("produit"))
            if len(produit) > 1:
                erreurs.append(self.env._("several products match « %s »", colonnes.get("produit")))
                produit = produit.browse()
            elif not produit:
                erreurs.append(self.env._("unknown product « %s »", colonnes.get("produit")))
            elif not produit.is_storable:
                erreurs.append(self.env._("%s is not a stored product", produit.display_name))
            try:
                quantite = lire_nombre(colonnes.get("quantite"))
            except ValueError:
                quantite = None
            if not quantite or quantite <= 0:
                erreurs.append(self.env._("quantity must be a positive number"))
            try:
                cout = lire_nombre(colonnes.get("cout"))
            except ValueError:
                cout = None
                erreurs.append(self.env._("unit cost must be a number"))
            lot_nom = colonnes.get("lot") or ""
            texte_date = colonnes.get("peremption") or ""
            peremption = lire_date(texte_date)
            if texte_date and not peremption:
                erreurs.append(self.env._("unreadable expiry date « %s » (2027-06-30, 30/06/2027 or 06/2027)",
                                          texte_date))
            if produit and produit.tracking != "none" and not lot_nom:
                erreurs.append(self.env._("lot number required"))
            if produit and produit.use_expiration_date and lot_nom and not peremption:
                erreurs.append(self.env._("expiry date required"))
            if produit and lot_nom:
                existant = Lot.search([("product_id", "=", produit.id), ("name", "=", lot_nom)], limit=1)
                if existant.expiration_date and peremption and existant.expiration_date.date() != peremption:
                    erreurs.append(self.env._("lot %(lot)s already exists with another expiry date (%(date)s)",
                                              lot=lot_nom, date=existant.expiration_date.date()))
            valeurs_lignes.append({
                "numero": numero, "produit_texte": colonnes.get("produit"), "product_id": produit.id or False,
                "lot_nom": lot_nom, "peremption": peremption or False, "quantite": quantite or 0.0,
                "cout": cout or 0.0, "perime": bool(peremption and datetime.combine(peremption, time.min) < maintenant),
                "erreur": "; ".join(erreurs),
            })
        if not valeurs_lignes:
            raise UserError(self.env._("The file has no lines."))
        self.ligne_ids = [fields.Command.create(v) for v in valeurs_lignes]
        return self._rouvrir()

    # ------------------------------------------------------------------
    # Validation : inventaire
    # ------------------------------------------------------------------
    def action_appliquer(self):
        self.ensure_one()
        if not self.ligne_ids:
            raise UserError(self.env._("Read the file first."))
        if self.nb_erreurs:
            raise UserError(self.env._("Correct the %s line(s) in error in the file, then read it again.",
                                       self.nb_erreurs))
        pharmacie = self.pharmacie_id
        societe = pharmacie.company_id
        stock = pharmacie.warehouse_id.lot_stock_id
        quarantaine = pharmacie.quarantaine_location_id or stock
        Lot = self.env["stock.lot"]
        Quant = self.env["stock.quant"].with_company(societe).with_context(inventory_mode=True)
        # Coût moyen des lignes de chaque produit, posé avant l'inventaire (valorisation des entrées).
        couts = defaultdict(lambda: [0.0, 0.0])
        for ligne in self.ligne_ids.filtered("cout"):
            couts[ligne.product_id][0] += ligne.cout * ligne.quantite
            couts[ligne.product_id][1] += ligne.quantite
        for produit, (montant, quantite) in couts.items():
            # Le manager n'écrit pas les variantes de produits : coût posé par l'assistant.
            produit.sudo().with_company(societe).standard_price = montant / quantite
        a_ajouter = defaultdict(float)
        for ligne in self.ligne_ids:
            lot = Lot.browse()
            if ligne.lot_nom:
                lot = Lot.search([("product_id", "=", ligne.product_id.id), ("name", "=", ligne.lot_nom)], limit=1)
                if not lot:
                    lot = Lot.create({"name": ligne.lot_nom, "product_id": ligne.product_id.id,
                                      "expiration_date": ligne.peremption and datetime.combine(ligne.peremption, time.min)})
            emplacement = quarantaine if ligne.perime else stock
            a_ajouter[(ligne.product_id, emplacement, lot)] += ligne.quantite
        quants = Quant.browse()
        for (produit, emplacement, lot), quantite in a_ajouter.items():
            quant = Quant._gather(produit, emplacement, lot_id=lot, strict=True)[:1]
            if quant:
                quant.inventory_quantity = quant.quantity + quantite
            else:
                quant = Quant.create({"product_id": produit.id, "location_id": emplacement.id,
                                      "lot_id": lot.id or False, "inventory_quantity": quantite})
            quants |= quant
        quants.with_context(inventory_name=self.env._("Opening stock")).action_apply_inventory()
        return pharmacie.action_voir_stock()


class ChantreaStockOuvertureLigne(models.TransientModel):
    _name = "chantrea.stock.ouverture.ligne"
    _description = "Opening stock line"
    _order = "numero"

    assistant_id = fields.Many2one("chantrea.stock.ouverture", string="Opening stock", required=True,
                                   ondelete="cascade")
    numero = fields.Integer(string="Line")
    produit_texte = fields.Char(string="In the file")
    product_id = fields.Many2one("product.product", string="Product")
    lot_nom = fields.Char(string="Lot")
    peremption = fields.Date(string="Expiry date")
    quantite = fields.Float(string="Quantity", digits="Product Unit")
    cout = fields.Float(string="Unit cost", digits="Product Price")
    perime = fields.Boolean(string="Expired", help="Expired lot: it goes straight to quarantine.")
    erreur = fields.Char(string="Error")
