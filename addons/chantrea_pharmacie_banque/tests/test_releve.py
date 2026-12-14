"""Relevé bancaire KHQR (lot 30, D138) : paiements des caisses retrouvés par la référence Bakong, sinon par montant et
heure ; paiements absents du relevé et encaissements sans paiement signalés ; réservé aux managers."""
import base64
from collections import defaultdict
from datetime import timedelta

import pytz

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged

from odoo.addons.chantrea_pharmacie_banque.models.releve import fuseau_de
from odoo.addons.chantrea_pharmacie_pos.tests.common import VenteCaisseCase


class ReleveCase(VenteCaisseCase):
    """Moyens KHQR de Phnom Penh, ventes payées par KHQR et relevé importé par un manager."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pp.chantrea_bakong_id = "pharmacie_pp@aclb"
        cls.pp.action_configurer_khqr()
        methodes = cls.pp.chantrea_khqr_methode_ids
        cls.khqr_usd = methodes.filtered(lambda m: not m.chantrea_khqr_riels)
        cls.khqr_khr = methodes.filtered("chantrea_khqr_riels")
        cls.format = cls.env.ref("chantrea_pharmacie_banque.format_type")
        cls.fuseau = fuseau_de(cls.pp)

    def vente_khqr(self, quantite, methode=None, il_y_a=timedelta(hours=2), reference=None, riels=0):
        ligne = self.ligne(self.paracetamol, self.lots[(self.paracetamol, "LOIN")], quantite)
        total = ligne[0]["price_subtotal_incl"]
        commande = self.commande([ligne], payment_ids=[[0, 0, {
            "payment_method_id": (methode or self.khqr_usd).id, "amount": total, "chantrea_montant_khr": riels,
            "chantrea_khqr_md5": f"md5-{quantite}-{il_y_a}", "name": fields.Datetime.now()}]])
        paiement = commande.payment_ids
        paiement.sudo().write({"payment_date": fields.Datetime.now() - il_y_a,
                               "transaction_id": reference or False})
        return paiement

    def heure_locale(self, paiement, decalage=timedelta()):
        instant = pytz.utc.localize(paiement.payment_date + decalage).astimezone(self.fuseau)
        return instant.strftime("%d/%m/%Y %H:%M:%S")

    def releve(self, lignes, utilisateur=None, format_=None):
        texte = "Date,Credit,Debit,Currency,Reference,Description\n" + "\n".join(lignes) + "\n"
        env = self.en_tant_que(utilisateur or self.manager)
        releve = env["chantrea.releve"].create({
            "pharmacie_id": self.pp.id, "format_id": (format_ or self.format).id,
            "fichier": base64.b64encode(texte.encode()), "nom_fichier": "aba.csv"})
        releve.action_importer()
        return releve



@tagged("post_install", "-at_install", "chantrea")
class TestReleve(ReleveCase):

    def test_paiements_retrouves_et_manquants(self):
        par_reference = self.vente_khqr(10, reference="a1b2c3d4e5f6a7b8c9d0", il_y_a=timedelta(hours=5))
        par_montant = self.vente_khqr(6, il_y_a=timedelta(hours=4))
        en_riels = self.vente_khqr(20, methode=self.khqr_khr, riels=4100, il_y_a=timedelta(hours=3))
        absent = self.vente_khqr(8, il_y_a=timedelta(hours=2))
        dernier = self.vente_khqr(4, il_y_a=timedelta(hours=1))
        releve = self.releve([
            # Référence Bakong tronquée à 8 caractères, et montant différent : retrouvé quand même.
            f"{self.heure_locale(par_reference, timedelta(minutes=50))},0.55,,USD,A1B2C3D4,KHQR SOK",
            f"{self.heure_locale(par_montant, timedelta(minutes=3))},0.30,,USD,FT123,KHQR",
            f"{self.heure_locale(en_riels, timedelta(minutes=-2))},4100,,KHR,FT124,KHQR",
            f"{self.heure_locale(absent, timedelta(minutes=20))},9.99,,USD,FT125,Transfer from a customer",
            f"{self.heure_locale(dernier, timedelta(minutes=1))},0.20,,USD,FT126,KHQR",
            f"{self.heure_locale(dernier, timedelta(minutes=2))},,5.00,USD,FT127,Bank fee",
        ])
        self.assertEqual(releve.state, "rapproche")
        self.assertEqual(len(releve.ligne_ids), 5, "l'argent sorti n'est pas lu")
        trouves = {l.paiement_id: l.appariement for l in releve.ligne_ids if l.paiement_id}
        self.assertEqual(trouves, {par_reference: "reference", par_montant: "montant", en_riels: "montant",
                                   dernier: "montant"})
        self.assertEqual(releve.manquant_ids.paiement_id, absent)
        self.assertEqual((releve.nb_apparies, releve.nb_manquants, releve.nb_seules), (4, 1, 1))
        self.assertEqual((releve.manquant_ids.montant, releve.manquant_ids.devise_id.name), (0.4, "USD"))

        # Tableau de bord : un point d'attention par sorte d'écart, jusqu'à leur explication.
        vide = defaultdict(lambda: defaultdict(float))
        Pharmacie = self.env["chantrea.pharmacie"].with_env(self.en_tant_que(self.manager))
        textes = [p["texte"] for p in Pharmacie._points_attention(self.pp, vide, vide)]
        self.assertIn("1 KHQR payment(s) not found on the bank statement", textes)
        self.assertIn("1 bank receipt(s) without a till payment", textes)
        releve.with_env(self.en_tant_que(self.manager)).manquant_ids.explication = "Paid in cash in the end"
        releve.ligne_ids.filtered(lambda l: not l.paiement_id).with_env(
            self.en_tant_que(self.manager)).explication = "Transfer of a clinic"
        textes = [p["texte"] for p in Pharmacie._points_attention(self.pp, vide, vide)]
        self.assertFalse([t for t in textes if "bank" in t])

    def test_un_paiement_retrouve_plus_tard(self):
        # Relevés au jour (sans heure) : un paiement du jour absent du premier, présent sur le suivant.
        format_jour = self.format.copy({"name": "Day only", "formats_date": "%d/%m/%Y"})
        retard = self.vente_khqr(5, il_y_a=timedelta(days=2))
        autre = self.vente_khqr(3, il_y_a=timedelta(days=2, minutes=1))
        jour = pytz.utc.localize(retard.payment_date).astimezone(self.fuseau).strftime("%d/%m/%Y")
        premier = self.releve([f"{jour},0.15,,USD,FT1,KHQR"], format_=format_jour)
        self.assertEqual(premier.ligne_ids.paiement_id, autre)
        self.assertEqual(premier.manquant_ids.paiement_id, retard)
        second = self.releve([f"{jour},0.25,,USD,FT2,KHQR"], format_=format_jour)
        self.assertEqual(second.ligne_ids.paiement_id, retard)
        self.assertFalse(second.manquant_ids, "le paiement retrouvé sur le premier relevé ne manque pas au second")
        self.assertTrue(premier.manquant_ids.retrouve)

    def test_formats_de_banque(self):
        format_ = self.format.copy({"name": "ACLEDA", "separateur": ";", "separateur_decimal": ",",
                                    "lignes_ignorees": 2, "col_montant": "Montant", "col_devise": False,
                                    "devise_id": self.env.ref("base.KHR").id, "formats_date": "%Y-%m-%d %H:%M"})
        contenu = "Relevé ACLEDA\nCompte 0001\nDate;Montant;Reference\n2026-12-01 10:15;1.234,50;X\n" \
                  "2026-12-01 11:00;(20,00);Y\n\n"
        lignes = format_._lire(contenu.encode())
        self.assertEqual(len(lignes), 1)
        self.assertEqual((lignes[0]["montant"], lignes[0]["devise"].name, lignes[0]["a_heure"]), (1234.5, "KHR", True))
        with self.assertRaisesRegex(UserError, "Column « Credit » not found"):
            self.format._lire(b"Date,Amount\n01/12/2026,1\n")
        with self.assertRaisesRegex(UserError, "Line 2: date « 2026/12/01 » not understood"):
            self.format._lire(b"Date,Credit,Currency\n2026/12/01,1,USD\n")
        with self.assertRaisesRegex(UserError, "currency « EUR » unknown"):
            self.format._lire(b"Date,Credit,Currency\n01/12/2026,1,EUR\n")

    def test_reserve_aux_managers(self):
        self.vente_khqr(5)
        with self.assertRaises(AccessError):
            self.releve(["01/12/2026 10:00:00,1,,USD,X,Y"], utilisateur=self.pharmacien_pp)
        releve = self.releve(["01/12/2026 10:00:00,1,,USD,X,Y"])
        # Le pharmacien le lit, sans rien y changer.
        comme_pharmacien = releve.with_env(self.en_tant_que(self.pharmacien_pp))
        self.assertEqual(comme_pharmacien.nb_lignes, 1)
        with self.assertRaises(AccessError):
            comme_pharmacien.ligne_ids.explication = "rien"
        # Manager : ni les champs du rapprochement, ni les moyens d'une autre pharmacie.
        comme_manager = releve.with_env(self.en_tant_que(self.manager))
        with self.assertRaises(AccessError):
            comme_manager.ligne_ids.paiement_id = self.vente_khqr(6)
        with self.assertRaises(AccessError):
            comme_manager.write({"state": "brouillon"})
        self.sr.chantrea_bakong_id = "pharmacie_sr@aclb"
        caisse_sr = self.env["pos.config"].browse(self.sr.action_nouvelle_caisse()["res_id"])
        self.sr.action_configurer_khqr()
        self.assertTrue(self.sr.chantrea_khqr_methode_ids <= caisse_sr.payment_method_ids)
        comme_manager.action_brouillon()
        with self.assertRaisesRegex(UserError, "not a KHQR payment method of a till of"):
            comme_manager.methode_ids = [(4, self.sr.chantrea_khqr_methode_ids[0].id)]
