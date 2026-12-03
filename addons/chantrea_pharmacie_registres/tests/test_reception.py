"""Lot 8 : réception fournisseur contrôlée (D46)."""
import calendar
from datetime import date, timedelta

from odoo import fields
from odoo.tools.barcode import get_barcode_check_digit
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie.tests.common import PharmacieCase


class ReceptionCase(PharmacieCase):
    """Un médicament, un fournisseur, des réceptions dans Phnom Penh."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.medicament = cls.env["product.template"].create({
            "name": "Cetirizine 10 mg (test)", "chantrea_medicament": True}).product_variant_id
        cls.savon = cls.env["product.product"].create({"name": "Soap (test)", "is_storable": True})
        cls.fournisseur = cls.env["res.partner"].create({"name": "Wholesaler (test)"})
        cls.mere.chantrea_reception_duree_min = 180  # recopié sur les branches

    def reception(self, lignes, utilisateur=None):
        """Réception confirmée dans Phnom Penh : lignes (produit, lot, quantité, péremption en jours ou None)."""
        env = self.en_tant_que(utilisateur) if utilisateur else self.env
        entrepot = self.pp.warehouse_id
        fournisseurs = self.env.ref("stock.stock_location_suppliers")
        transfert = env["stock.picking"].with_company(self.pp.company_id).create({
            "picking_type_id": entrepot.in_type_id.id, "partner_id": self.fournisseur.id,
            "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id,
            "move_ids": [(0, 0, {"product_id": produit.id, "product_uom_qty": quantite, "product_uom": produit.uom_id.id,
                                 "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id})
                         for produit, _lot, quantite, _jours in lignes],
        })
        transfert.action_confirm()
        transfert.move_ids.move_line_ids.unlink()
        for mouvement, (produit, lot, quantite, jours) in zip(transfert.move_ids, lignes):
            valeurs = {"move_id": mouvement.id, "picking_id": transfert.id, "product_id": produit.id,
                       "product_uom_id": produit.uom_id.id, "quantity": quantite, "lot_name": lot,
                       "location_id": fournisseurs.id, "location_dest_id": entrepot.lot_stock_id.id}
            if jours is not None:
                valeurs["expiration_date"] = fields.Datetime.now() + timedelta(days=jours)
            env["stock.move.line"].create(valeurs)
            mouvement.picked = True
        return transfert


@tagged("post_install", "-at_install", "chantrea")
class TestReception(ReceptionCase):

    def test_date_de_la_boite_obligatoire(self):
        # Sans date saisie, Odoo mettrait la date de réception : le lot naîtrait périmé.
        transfert = self.reception([(self.medicament, "CET-001", 100, None)])
        self.assertIn("CET-001", transfert.chantrea_alerte_reception)
        with self.assertRaisesRegex(UserError, "expiry date printed on the box"):
            transfert.button_validate()
        transfert = self.reception([(self.medicament, "CET-002", 100, -10)])
        with self.assertRaisesRegex(UserError, "CET-002"):
            transfert.button_validate()
        # Un produit qui n'est pas un médicament n'est pas concerné.
        self.reception([(self.savon, "SAV-1", 5, None)]).button_validate()

    def test_lot_long_accepte_sans_accord(self):
        transfert = self.reception([(self.medicament, "CET-LONG", 100, 400)])
        self.assertFalse(transfert.chantrea_alerte_reception)
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")
        lot = self.env["stock.lot"].search([("name", "=", "CET-LONG")])
        self.assertEqual(lot.expiration_date.date(), fields.Date.today() + timedelta(days=400))

    def test_peremption_courte_acceptee_par_un_pharmacien(self):
        transfert = self.reception([(self.medicament, "CET-COURT", 100, 60)])
        self.assertIn("a pharmacist must accept", transfert.chantrea_alerte_reception)
        with self.assertRaisesRegex(UserError, "Accept short-dated lots"):
            transfert.button_validate()
        with self.assertRaises(AccessError):
            transfert.with_user(self.caissier_pp).action_chantrea_accepter_courtes()
        transfert.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_accepter_courtes()
        self.assertEqual(transfert.chantrea_courtes_acceptees_par, self.pharmacien_pp)
        self.assertIn("CET-COURT", transfert.message_ids[0].body)
        self.assertFalse(transfert.chantrea_alerte_reception)
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")

    def test_accord_perdu_si_la_date_change(self):
        transfert = self.reception([(self.medicament, "CET-COURT2", 100, 60)])
        transfert.with_env(self.en_tant_que(self.pharmacien_pp)).action_chantrea_accepter_courtes()
        transfert.move_line_ids.expiration_date = fields.Datetime.now() + timedelta(days=30)
        with self.assertRaisesRegex(UserError, "CET-COURT2"):
            transfert.button_validate()

    def test_sans_controle_de_duree(self):
        self.mere.chantrea_reception_duree_min = 0
        transfert = self.reception([(self.medicament, "CET-SANS", 100, 20)])
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")


def gtin(debut12):
    """EAN-13 valide (clé de contrôle calculée)."""
    return debut12 + str(get_barcode_check_digit(debut12 + "0"))


@tagged("post_install", "-at_install", "chantrea")
class TestReceptionScan(ReceptionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ean = gtin("885000000001")
        cls.ean_boite = gtin("885000000002")
        cls.medicament.barcode = cls.ean
        boite30 = cls.env["uom.uom"].create({"name": "Box of 30 (test)", "relative_factor": 30,
                                             "relative_uom_id": cls.medicament.uom_id.id})
        cls.env["product.uom"].create({"product_id": cls.medicament.id, "uom_id": boite30.id, "barcode": cls.ean_boite})

    def code(self, ean, peremption, lot):
        return f"01{'0' + ean}17{peremption:%y%m%d}10{lot}"

    def scanner(self, transfert, codes):
        assistant = self.env["chantrea.reception.scan"].create({"picking_id": transfert.id, "codes": "\n".join(codes)})
        assistant.action_ajouter()
        return assistant

    def test_boites_regroupees_par_lot(self):
        transfert = self.reception([(self.medicament, "PREVU", 1, 400)])
        transfert.move_line_ids.unlink()
        dans_2_ans = date.today() + timedelta(days=730)
        codes = [self.code(self.ean, dans_2_ans, "A1")] * 3 + [self.code(self.ean_boite, dans_2_ans, "B2")] * 2
        assistant = self.scanner(transfert, codes + ["9999999999999", self.ean, ""])
        lignes = {ml.lot_name: ml for ml in transfert.move_line_ids}
        self.assertEqual(set(lignes), {"A1", "B2"})
        self.assertEqual((lignes["A1"].quantity, lignes["B2"].quantity), (3, 60), "boîte de 30 = 30 unités")
        self.assertEqual(lignes["A1"].expiration_date.date(), dans_2_ans)
        self.assertIn("unknown code", assistant.resultat)
        self.assertIn("no lot or expiry date", assistant.resultat)
        self.assertEqual(assistant.codes, f"9999999999999\n{self.ean}", "codes refusés laissés à corriger")
        # Un second scan du même lot s'ajoute à sa ligne.
        self.scanner(transfert, [self.code(self.ean, dans_2_ans, "A1")])
        self.assertEqual(transfert.move_line_ids.filtered(lambda ml: ml.lot_name == "A1").quantity, 4)
        transfert.button_validate()
        self.assertEqual(transfert.state, "done")

    def test_jour_00_et_lot_connu(self):
        transfert = self.reception([(self.medicament, "CET-CONNU", 5, 400)])
        transfert.button_validate()
        connu = self.env["stock.lot"].search([("name", "=", "CET-CONNU")])
        nouveau = self.reception([(self.medicament, "PREVU", 1, 400)])
        nouveau.move_line_ids.unlink()
        annee = date.today().year + 2
        self.scanner(nouveau, [f"01{'0' + self.ean}17{annee % 100:02d}020010FIN-MOIS",
                               self.code(self.ean, date.today() + timedelta(days=500), "CET-CONNU")])
        fin_mois = nouveau.move_line_ids.filtered(lambda ml: ml.lot_name == "FIN-MOIS")
        self.assertEqual(fin_mois.expiration_date.date(), date(annee, 2, calendar.monthrange(annee, 2)[1]))
        self.assertEqual(nouveau.move_line_ids.filtered(lambda ml: ml.lot_id == connu).quantity, 1,
                         "lot déjà connu : rattaché, sa date fait foi")


@tagged("post_install", "-at_install", "chantrea")
class TestRetourFournisseur(ReceptionCase):

    def test_retour_d_un_lot_perime_en_quarantaine(self):
        self.reception([(self.medicament, "CET-RET", 100, 400)]).button_validate()
        lot = self.env["stock.lot"].search([("name", "=", "CET-RET")])
        lot.expiration_date = fields.Datetime.now() - timedelta(days=2)
        quant = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("quantity", ">", 0)])
        env_pharmacien = self.en_tant_que(self.pharmacien_pp)
        quant.with_env(env_pharmacien).action_chantrea_quarantaine()
        quant = self.env["stock.quant"].search([("lot_id", "=", lot.id), ("quantity", ">", 0)])
        self.assertEqual(quant.location_id, self.pp.quarantaine_location_id)
        with self.assertRaises(AccessError):
            quant.with_user(self.caissier_pp).action_chantrea_retour_fournisseur()
        action = quant.with_env(env_pharmacien).action_chantrea_retour_fournisseur()
        retour = env_pharmacien["chantrea.retour.fournisseur"].browse(action["res_id"])
        self.assertEqual((retour.partner_id, retour.motif), (self.fournisseur, "expired"),
                         "fournisseur de la réception d'origine, lot périmé")
        retour.ligne_ids.quantite = 60
        transfert = env_pharmacien["stock.picking"].browse(retour.action_preparer()["res_id"])
        self.assertEqual(transfert.state, "assigned")
        self.assertEqual((transfert.move_line_ids.lot_id, transfert.move_line_ids.quantity), (lot, 60))
        self.assertEqual(transfert.move_line_ids.location_id, self.pp.quarantaine_location_id)
        # Lot périmé : validé sans l'écran de confirmation des péremptions.
        self.assertIs(transfert.button_validate(), True)
        self.assertEqual(transfert.state, "done")
        self.assertEqual(quant.quantity, 40)

    def test_lot_sans_fournisseur_connu(self):
        """Lot entré par inventaire : pas de fournisseur proposé, à choisir avant de préparer le retour."""
        lot = self.env["stock.lot"].create({"name": "CET-INV", "product_id": self.medicament.id,
                                            "expiration_date": fields.Datetime.now() + timedelta(days=50)})
        self.env["stock.quant"]._update_available_quantity(self.medicament, self.pp.warehouse_id.lot_stock_id, 5, lot_id=lot)
        quant = self.env["stock.quant"].search([("lot_id", "=", lot.id)])
        env_pharmacien = self.en_tant_que(self.pharmacien_pp)
        retour = env_pharmacien["chantrea.retour.fournisseur"].browse(
            quant.with_env(env_pharmacien).action_chantrea_retour_fournisseur()["res_id"])
        self.assertFalse(retour.partner_id)
        self.assertEqual(retour.motif, "short")
        with self.assertRaisesRegex(UserError, "Choose the supplier"):
            retour.action_preparer()
        retour.partner_id = self.fournisseur
        self.assertEqual(env_pharmacien["stock.picking"].browse(retour.action_preparer()["res_id"]).partner_id,
                         self.fournisseur)

    def test_trop_rendre_refuse(self):
        self.reception([(self.medicament, "CET-RET2", 10, 400)]).button_validate()
        quant = self.env["stock.quant"].search([("lot_id.name", "=", "CET-RET2"), ("quantity", ">", 0)])
        env_pharmacien = self.en_tant_que(self.pharmacien_pp)
        retour = env_pharmacien["chantrea.retour.fournisseur"].browse(
            quant.with_env(env_pharmacien).action_chantrea_retour_fournisseur()["res_id"])
        retour.ligne_ids.quantite = 11
        with self.assertRaisesRegex(UserError, "only 10"):
            retour.action_preparer()
