"""Caisse hors ligne plus juste (lot 37) : instantané du stock rechargé par la caisse (D156), lot vendu au-delà du
stock signalé, ordonnance reprise sans nouvel accord du pharmacien signalée (D159)."""
from odoo.exceptions import AccessError
from odoo.tests import new_test_user, tagged

from .common import VenteCaisseCase


@tagged("post_install", "-at_install", "chantrea")
class TestHorsLigneLot37(VenteCaisseCase):

    def instantane(self, utilisateur, **demande):
        config = self.caisse.with_user(utilisateur).with_company(self.pp.company_id)
        return config.chantrea_instantane_hors_ligne(demande)

    def quantites(self, instantane):
        return {lot["name"]: lot["_chantrea_quantite"] for lot in instantane["stock.lot"]}

    # --- Stock (D156) ------------------------------------------------------------------------------
    def test_instantane_du_stock_recharge(self):
        """La caisse relit le stock de ses lots : ventes reçues déduites, lot épuisé relu à 0, lots d'un autre
        médicament demandés par leur id écartés."""
        loin = self.lots[(self.paracetamol, "LOIN")]
        proche = self.lots[(self.paracetamol, "PROCHE")]
        avant = self.quantites(self.instantane(self.caissier_pp, produits=[self.paracetamol.id]))
        self.assertEqual(avant[loin.name], 100)
        self.commande([self.ligne(self.paracetamol, loin, 2), self.ligne(self.paracetamol, proche, 30)])
        connus = [loin.id, proche.id, self.lots[(self.diazepam, "LOIN")].id]
        apres = self.quantites(self.instantane(self.caissier_pp, produits=[self.paracetamol.id], lots=connus))
        self.assertEqual(apres[loin.name], 98)
        self.assertEqual(apres[proche.name], 0, "épuisé : relu à 0 pour que la caisse ne le propose plus")
        self.assertNotIn(self.lots[(self.diazepam, "LOIN")].name, apres, "médicament non demandé")

    def test_instantane_reserve_a_la_caisse(self):
        employe = new_test_user(self.env, login="employe_lot37", groups="base.group_user",
                                company_id=self.pp.company_id.id)
        with self.assertRaises(AccessError):
            self.instantane(employe, produits=[self.paracetamol.id])

    def test_lot_vendu_au_dela_du_stock_signale(self):
        """Deux caisses hors ligne ont vendu le même lot : la vente passe, le stock devient négatif, elle est signalée."""
        lot = self.lots[(self.paracetamol, "PROCHE")]  # 30 boîtes
        dans_le_stock = self.commande([self.ligne(self.paracetamol, lot, 25)])
        self.assertNotIn("beyond the pharmacy's stock", dans_le_stock.chantrea_anomalie or "")
        au_dela = self.commande([self.ligne(self.paracetamol, lot, 8)])
        self.assertEqual(au_dela.state, "paid")
        self.assertIn("sold beyond the pharmacy's stock (3", au_dela.chantrea_anomalie)
        self.assertIn("lot", au_dela.chantrea_ecart_ids.mapped("cause"))

    # --- Même ordonnance (D159) --------------------------------------------------------------------
    def vente_sur_une_ordonnance(self, produits, **copies):
        """Une ordonnance pour tous les produits, sauf ceux de « copies » (nom: produit), chacun sur sa propre saisie
        de la même ordonnance, approuvée à nouveau."""
        principale = self.delivrance()
        delivrances, lignes = [principale], []
        for produit in produits:
            lignes.append(self.ligne(produit, self.lots[(produit, "LOIN")], 1, principale["uuid"]))
        for produit in copies.values():
            copie = self.delivrance()
            delivrances.append(copie)
            lignes.append(self.ligne(produit, self.lots[(produit, "LOIN")], 1, copie["uuid"]))
        return self.commande(lignes, delivrances)

    def test_stupefiant_sur_une_ordonnance_partagee_signale(self):
        commande = self.vente_sur_une_ordonnance([self.amoxicilline, self.diazepam])
        self.assertIn("(narcotic or psychotropic) shares one pharmacist's approval", commande.chantrea_anomalie)
        self.assertIn("delivrance", commande.chantrea_ecart_ids.mapped("cause"))
        approuve = self.vente_sur_une_ordonnance([self.amoxicilline], stupefiant=self.diazepam)
        self.assertFalse(approuve.chantrea_a_verifier, approuve.chantrea_anomalie)

    def test_au_dela_du_seuil_sans_accord_signale(self):
        trois = [self.amoxicilline, self.paracetamol, self.amoxicilline]
        self.assertFalse(self.vente_sur_une_ordonnance(trois).chantrea_a_verifier)
        quatre = self.vente_sur_une_ordonnance(trois + [self.paracetamol])
        self.assertIn("more than 3 on one approval", quatre.chantrea_anomalie)
        approuve = self.vente_sur_une_ordonnance(trois, quatrieme=self.paracetamol)
        self.assertFalse(approuve.chantrea_a_verifier, approuve.chantrea_anomalie)
        self.pp.company_id.root_id.chantrea_ordonnance_reprise_max = 0
        self.assertFalse(self.vente_sur_une_ordonnance(trois + [self.paracetamol]).chantrea_a_verifier, "pas de limite")

    def test_reglage_envoye_a_la_caisse(self):
        self.pp.company_id.root_id.chantrea_ordonnance_reprise_max = 5
        self.assertEqual(self.caisse.chantrea_ordonnance_reprise_max, 5)
