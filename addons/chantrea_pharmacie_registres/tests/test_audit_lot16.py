"""Sécurité : failles trouvées au second audit (lot 16, docs/pharmacy/AUDIT_SECURITE.md), une attaque par test.

Chaque appel est celui qu'un utilisateur ferait directement (RPC), sans passer par les écrans."""
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from .test_reception import ReceptionCase
from .test_rappel import RappelCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditReceptionDestruction(ReceptionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env_pharmacien = cls.en_tant_que(cls.pharmacien_pp)

    def test_controle_de_reception_non_contournable(self):
        """S6 : le contexte skip_sanity_check ne fait plus entrer un lot périmé."""
        transfert = self.reception([(self.medicament, "CET-PERIME", 10, -5)], self.pharmacien_pp)
        with self.assertRaisesRegex(UserError, "CET-PERIME"):
            transfert.with_context(skip_sanity_check=True, skip_expired=True).button_validate()
        self.assertNotEqual(transfert.state, "done")

    def test_accord_peremption_courte_non_falsifiable(self):
        """S7 : l'accord du pharmacien ne s'écrit pas à la main, et vaut pour la quantité acceptée."""
        transfert = self.reception([(self.medicament, "CET-COURT", 2, 60)], self.pharmacien_pp)
        cle = self.env["stock.picking"]._chantrea_cle(transfert.move_line_ids)
        for utilisateur in (self.caissier_pp, self.pharmacien_pp):
            with self.assertRaises(AccessError):
                transfert.with_user(utilisateur).write({"chantrea_courtes_acceptees": f'["{cle}"]',
                                                        "chantrea_courtes_acceptees_par": self.pharmacien_pp.id})
        transfert.action_chantrea_accepter_courtes()
        transfert.move_line_ids.quantity = 200
        with self.assertRaisesRegex(UserError, "CET-COURT"):
            transfert.button_validate()

    def test_proces_verbal_de_destruction_fige(self):
        """S8 : un procès-verbal ne se crée pas « validé », et ne change plus une fois validé."""
        Destruction = self.env_pharmacien["chantrea.destruction"]
        with self.assertRaises(AccessError):
            Destruction.create({"pharmacie_id": self.pp.id, "state": "done", "name": "DEST/FAUX",
                                "pharmacien_id": self.manager.id, "temoin": "X"})
        self.reception([(self.medicament, "CET-PV", 30, 400)]).button_validate()
        lot = self.env["stock.lot"].search([("name", "=", "CET-PV")])
        destruction = Destruction.create({"pharmacie_id": self.pp.id, "temoin": "Dara", "ligne_ids": [(0, 0, {
            "product_id": self.medicament.id, "lot_id": lot.id, "location_id": self.pp.warehouse_id.lot_stock_id.id,
            "quantite": 5})]})
        destruction.action_valider()
        self.assertEqual(destruction.state, "done")
        with self.assertRaises(AccessError):
            destruction.write({"state": "draft"})
        with self.assertRaises(UserError):
            destruction.write({"temoin": "Quelqu'un d'autre"})
        with self.assertRaises(UserError):
            destruction.ligne_ids.write({"quantite": 1})
        with self.assertRaises(AccessError):
            destruction.ligne_ids.write({"cout_unitaire": 0})
        with self.assertRaises(UserError):
            destruction.ligne_ids.unlink()
        self.assertEqual(destruction.ligne_ids.quantite, 5)

    def test_retour_fournisseur_pour_une_autre_pharmacie(self):
        """S9 : l'assistant de retour créé par appel direct ne sort pas pour une pharmacie que l'on n'a pas."""
        self.reception([(self.medicament, "CET-RET", 30, 400)]).button_validate()
        quant = self.env["stock.quant"].search([("lot_id.name", "=", "CET-RET"), ("quantity", ">", 0)])
        partenaire = self.fournisseur
        assistant = self.env_pharmacien["chantrea.retour.fournisseur"].create({
            "pharmacie_id": self.sr.id, "partner_id": partenaire.id,
            "ligne_ids": [(0, 0, {"quant_id": quant.id, "quantite": 1})]})
        with self.assertRaises(AccessError):
            assistant.action_preparer()
        assistant = self.env["chantrea.retour.fournisseur"].create({
            "pharmacie_id": self.sr.id, "partner_id": partenaire.id,
            "ligne_ids": [(0, 0, {"quant_id": quant.id, "quantite": 1})]})
        with self.assertRaisesRegex(AccessError, "not in the stock"):
            assistant.action_preparer()


@tagged("post_install", "-at_install", "chantrea")
class TestAuditComptagesRappels(RappelCase):

    def test_ligne_de_comptage_sur_une_autre_pharmacie(self):
        """S10 : une ligne posée sur l'emplacement d'une autre pharmacie n'en lit ni n'en change le stock."""
        lot = self.creer_lot("AUD-SR")
        self.poser(self.sr, lot, 40)
        self.entrer(self.medicament, "AUD-PP", 10)
        feuille = self.feuille()
        with self.assertRaisesRegex(AccessError, "not a location of this pharmacy"):
            self.env_pharmacien["chantrea.inventaire.ligne"].create({
                "inventaire_id": feuille.id, "product_id": self.medicament.id, "lot_id": lot.id,
                "location_id": self.sr.warehouse_id.lot_stock_id.id, "quantite_comptee": 0})

    def test_ecarts_et_validation_non_falsifiables(self):
        """S11 : écart, coût, stupéfiant, validateur et approbateur ne s'écrivent pas à la main ; le compteur ne
        choisit pas l'heure du comptage."""
        lot = self.entrer(self.medicament, "AUD-ECART", 10)
        feuille = self.feuille(compteur_id=self.caissier_pp.id)
        ligne = self.ligne(feuille, lot)
        for champs in ({"stupefiant": True}, {"cout_unitaire": 0}, {"quantite_theorique": 10}):
            with self.assertRaises(AccessError):
                ligne.write(champs)
        with self.assertRaises(AccessError):
            feuille.write({"approuve_par_id": self.manager.id})
        with self.assertRaises(AccessError):
            self.env_caissier["chantrea.inventaire"].browse(feuille.id).write(
                {"date_reference": fields.Datetime.now() - timedelta(hours=2)})

    def test_rappel_lance_reste_aux_managers(self):
        """S12 : un pharmacien ne clôt, n'annule ni ne supprime un rappel lancé ou préparé par un autre."""
        lot = self.creer_lot("AUD-RCL")
        rappel = self.env_manager["chantrea.rappel"].create({
            "product_id": self.medicament.id, "lot_ids": [(6, 0, lot.ids)], "source": "ministry"})
        with self.assertRaises(AccessError):
            self.env_pharmacien["chantrea.rappel"].browse(rappel.id).unlink()
        rappel.action_lancer()
        pharmacien = self.env_pharmacien["chantrea.rappel"].browse(rappel.id)
        for champs in ({"state": "done"}, {"state": "cancel"}, {"lance_par_id": self.pharmacien_pp.id}):
            with self.assertRaises(AccessError):
                pharmacien.write(champs)
        with self.assertRaises(AccessError):
            self.env_pharmacien["chantrea.rappel"].create({"product_id": self.medicament.id, "state": "active"})
        self.assertEqual(rappel.state, "active")

    def test_depot_en_banque_valide_fige(self):
        """S13 : un dépôt ne se crée pas validé et ne change plus une fois validé."""
        Depot = self.env_pharmacien["chantrea.depot.banque"]
        with self.assertRaises(AccessError):
            Depot.create({"pharmacie_id": self.pp.id, "montant_usd": -100, "reference": "X", "state": "done"})
        depot = Depot.create({"pharmacie_id": self.pp.id, "montant_usd": 300, "reference": "SLIP-1"})
        depot.action_valider()
        with self.assertRaises(UserError):
            depot.write({"montant_usd": 5000})
        with self.assertRaises(AccessError):
            depot.write({"state": "draft"})
        with self.assertRaises(AccessError):
            Depot.create({"pharmacie_id": self.sr.id, "montant_usd": 10, "reference": "Y"})
        with self.assertRaises(AccessError):  # espèces du coffre : pas pour un caissier
            self.env_caissier["chantrea.pharmacie"].browse(self.pp.id).read(["a_deposer_valeur"])

    def test_effet_indesirable_envoye_fige(self):
        """S14 : le déclarant est celui qui déclare ; une déclaration envoyée ne change plus."""
        Effet = self.env_pharmacien["chantrea.effet.indesirable"]
        effet = Effet.create({"pharmacie_id": self.pp.id, "patient_nom": "S. D.", "product_id": self.medicament.id,
                              "description": "Rash", "declarant_id": self.manager.id})
        self.assertEqual(effet.declarant_id, self.pharmacien_pp)
        effet.date_envoi = fields.Date.today()
        effet.action_envoye()
        with self.assertRaises(UserError):
            effet.write({"description": "Rien"})
        with self.assertRaises(AccessError):
            effet.write({"state": "draft"})

    def test_r6_suggestion_parmi_ses_pharmacies(self):
        """R6 : la pharmacie qui vend plus vite n'est suggérée qu'à qui y a accès."""
        lot = self.creer_lot("AUD-RISQUE")
        ligne = self.env["chantrea.risque.peremption"].sudo().create({
            "pharmacie_id": self.pp.id, "product_id": self.medicament.id, "lot_id": lot.id, "quantite": 10,
            "chantrea_candidats": {str(self.sr.id): 5.0}})
        vue = self.env_pharmacien["chantrea.risque.peremption"].browse(ligne.id)
        self.assertFalse(vue.pharmacie_suggeree_id)
        self.assertNotIn(ligne, self.env_pharmacien["chantrea.risque.peremption"].search(
            [("pharmacie_suggeree_id", "!=", False)]))
        with self.assertRaises(AccessError):
            vue.read(["chantrea_candidats"])
        manager = self.env_manager["chantrea.risque.peremption"].browse(ligne.id)
        self.assertEqual((manager.pharmacie_suggeree_id, manager.moyenne_suggeree), (self.sr, 5.0))
