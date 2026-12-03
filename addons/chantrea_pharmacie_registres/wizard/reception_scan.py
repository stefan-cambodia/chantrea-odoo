"""Scan des boîtes à la réception (lot 8, D47).

Une douchette envoie un code par ligne : la fenêtre en reçoit autant qu'on veut, puis les ajoute à la
réception, regroupés par produit et lot. Le code est lu par la nomenclature GS1 native d'Odoo (celle
de la caisse) : GTIN (01) → produit, par son code-barres ou celui d'un conditionnement ; lot (10) ;
péremption (17, jour 00 = fin du mois) ; quantité (30/37) si elle y est.
"""
from collections import defaultdict
from datetime import datetime, time

from odoo import fields, models
from odoo.exceptions import UserError


class ChantreaReceptionScan(models.TransientModel):
    _name = "chantrea.reception.scan"
    _description = "Scan boxes into a reception"

    picking_id = fields.Many2one("stock.picking", string="Reception", required=True, ondelete="cascade")
    codes = fields.Text(string="Scanned codes", help="One code per line: scan each box, the scanner adds the line.")
    resultat = fields.Text(string="Result", readonly=True)

    def _nomenclature(self):
        nomenclature = self.picking_id.company_id.nomenclature_id
        if not nomenclature.is_gs1_nomenclature:
            nomenclature = self.env.ref("barcodes_gs1_nomenclature.default_gs1_nomenclature")
        return nomenclature

    def _produit_par_gtin(self, gtin):
        """(produit, quantité d'une boîte) : code-barres du produit, ou d'un de ses conditionnements.
        Un GTIN-14 commençant par 0 est le code EAN-13 de la boîte."""
        codes = list({gtin, gtin[1:] if len(gtin) == 14 and gtin.startswith("0") else gtin})
        produit = self.env["product.product"].search([("barcode", "in", codes)], limit=1)
        if produit:
            return produit, 1.0
        conditionnement = self.env["product.uom"].search([("barcode", "in", codes)], limit=1)
        if conditionnement:
            produit = conditionnement.product_id
            return produit, conditionnement.uom_id._compute_quantity(1, produit.uom_id)
        return self.env["product.product"], 0.0

    def _lire(self, code):
        """{produit, quantite, lot, peremption} ou un motif de refus (texte)."""
        nomenclature = self._nomenclature()
        elements = nomenclature.gs1_decompose_extended(code)
        if not elements:
            produit, quantite = self._produit_par_gtin(code)
            if produit:
                return self.env._("no lot or expiry date in this code (enter them by hand)")
            return self.env._("unknown code")
        valeurs = {element["type"]: element["value"] for element in elements}
        produit, quantite = self._produit_par_gtin(str(valeurs.get("product", "")))
        if not produit:
            return self.env._("unknown product %s", valeurs.get("product", ""))
        if not valeurs.get("lot") or not valeurs.get("expiration_date"):
            return self.env._("%s: no lot or expiry date in this code (enter them by hand)", produit.display_name)
        return {"produit": produit, "quantite": quantite * (valeurs.get("quantity") or 1), "lot": valeurs["lot"],
                "peremption": datetime.combine(valeurs["expiration_date"], time(12, 0))}

    def action_ajouter(self):
        self.ensure_one()
        transfert = self.picking_id
        if transfert.state in ("done", "cancel") or not transfert._chantrea_reception_pharmacie():
            raise UserError(self.env._("Boxes can only be scanned into a pharmacy reception in progress."))
        groupes, refus, codes_refuses, nombre = defaultdict(float), [], [], 0
        for numero, code in enumerate((self.codes or "").splitlines(), start=1):
            code = code.strip()
            if not code:
                continue
            lu = self._lire(code)
            if isinstance(lu, str):
                refus.append(f"{numero}. {code} : {lu}")
                codes_refuses.append(code)
            else:
                nombre += 1
                groupes[(lu["produit"], lu["lot"], lu["peremption"])] += lu["quantite"]
        lignes = []
        for (produit, nom_lot, peremption), quantite in groupes.items():
            lignes.append(self._ajouter(transfert, produit, nom_lot, peremption, quantite))
        resume = [self.env._("%s code(s) added:", nombre)]
        resume += lignes
        if refus:
            resume += ["", self.env._("Not added (left in the box above):")] + refus
        self.write({"resultat": "\n".join(resume), "codes": "\n".join(codes_refuses)})
        return {"type": "ir.actions.act_window", "res_model": self._name, "res_id": self.id,
                "view_mode": "form", "target": "new", "name": self.env._("Scan boxes")}

    def _ajouter(self, transfert, produit, nom_lot, peremption, quantite):
        """Ajoute la quantité sur la ligne du lot (créée au besoin) ; texte du résumé."""
        mouvement = transfert.move_ids.filtered(lambda m: m.product_id == produit and m.state not in ("done", "cancel"))[:1]
        if not mouvement:
            mouvement = self.env["stock.move"].create({
                "picking_id": transfert.id, "product_id": produit.id, "product_uom": produit.uom_id.id,
                "product_uom_qty": quantite, "location_id": transfert.location_id.id,
                "location_dest_id": transfert.location_dest_id.id, "company_id": transfert.company_id.id})
            mouvement._action_confirm()
            mouvement.move_line_ids.unlink()
        lot = self.env["stock.lot"].search([
            ("product_id", "=", produit.id), ("name", "=", nom_lot),
            ("company_id", "in", [False, transfert.company_id.id])], limit=1)
        ligne = mouvement.move_line_ids.filtered(lambda ml: (ml.lot_id.name or ml.lot_name) == nom_lot)[:1]
        quantite_uom = produit.uom_id._compute_quantity(quantite, mouvement.product_uom)
        if ligne:
            ligne.quantity += quantite_uom
        else:
            # Lignes prévues sans lot (réception confirmée) : remplacées par les boîtes scannées.
            mouvement.move_line_ids.filtered(lambda ml: not ml.lot_id and not ml.lot_name).unlink()
            valeurs = {"move_id": mouvement.id, "picking_id": transfert.id, "product_id": produit.id,
                       "product_uom_id": mouvement.product_uom.id, "quantity": quantite_uom,
                       "location_id": transfert.location_id.id, "location_dest_id": transfert.location_dest_id.id}
            if lot:
                valeurs["lot_id"] = lot.id
            else:
                valeurs.update(lot_name=nom_lot, expiration_date=peremption)
            ligne = self.env["stock.move.line"].create(valeurs)
        mouvement.picked = True
        texte = f"{produit.display_name}, lot {nom_lot}, {peremption:%d/%m/%Y} : +{quantite:g} ({ligne.quantity:g})"
        if lot and lot.expiration_date and lot.expiration_date.date() != peremption.date():
            texte += self.env._(" — known lot, expiry kept: %s", lot.expiration_date.strftime("%d/%m/%Y"))
        return texte
