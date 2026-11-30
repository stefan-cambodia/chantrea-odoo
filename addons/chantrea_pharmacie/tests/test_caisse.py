"""Caisses : rattachées à la pharmacie de leur branche, vendant depuis son entrepôt."""
from odoo.exceptions import ValidationError
from odoo.tests import tagged

from .common import PharmacieCase


@tagged("post_install", "-at_install", "chantrea")
class TestCaissePharmacie(PharmacieCase):

    def nouvelle_caisse(self, pharmacie):
        action = pharmacie.action_nouvelle_caisse()
        return self.env["pos.config"].browse(action["res_id"])

    def test_nouvelle_caisse(self):
        self.pp.pricelist_id = self.env["product.pricelist"].create(
            {"name": "Tarif Phnom Penh (test)", "company_id": self.pp.company_id.id})
        caisse = self.nouvelle_caisse(self.pp)
        self.assertEqual(caisse.chantrea_pharmacie_id, self.pp)
        self.assertEqual(caisse.company_id, self.pp.company_id)
        self.assertEqual(caisse.picking_type_id.warehouse_id, self.pp.warehouse_id)
        self.assertEqual(caisse.pricelist_id, self.pp.pricelist_id)
        self.assertTrue(caisse.payment_method_ids, "moyens de paiement créés pour la branche")
        self.assertTrue(all(pm.company_id == self.pp.company_id for pm in caisse.payment_method_ids
                            if pm.is_cash_count))
        self.assertTrue(caisse.name.startswith("TPP"))

    def test_plusieurs_caisses_par_pharmacie(self):
        caisses = self.nouvelle_caisse(self.pp) | self.nouvelle_caisse(self.pp)
        especes = [caisse.payment_method_ids.filtered("is_cash_count") for caisse in caisses]
        self.assertTrue(all(especes), "chaque caisse a ses espèces")
        self.assertNotEqual(especes[0].journal_id, especes[1].journal_id, "un tiroir (journal) par caisse")
        # Noms dans chaque langue installée, quelle que soit celle de la personne qui crée la caisse.
        self.assertEqual(especes[1].with_context(lang="en_US").name, f"Cash {caisses[1].name}")
        if "fr_FR" in dict(self.env["res.lang"].get_installed()):
            self.assertEqual(especes[0].with_context(lang="fr_FR").name, "Espèces")
            self.assertEqual(especes[1].with_context(lang="fr_FR").name, f"Espèces {caisses[1].name}")
        noms = caisses.payment_method_ids.with_context(lang="en_US").mapped("name")
        self.assertNotIn("Espèces", noms)
        self.assertNotIn("Carte", noms)
        self.assertEqual(self.pp.config_ids, caisses)
        self.assertEqual(self.pp.nb_caisses, 2)
        self.assertNotEqual(caisses[0].name, caisses[1].name)
        self.assertFalse(self.sr.config_ids)

    def test_caisse_dans_l_entrepot_de_sa_pharmacie(self):
        caisse = self.nouvelle_caisse(self.pp)
        with self.assertRaises(ValidationError):
            caisse.picking_type_id = self.sr.warehouse_id.pos_type_id

    def test_caisse_de_la_societe_mere_sans_pharmacie(self):
        caisse = self.env["pos.config"].create({"name": "Siège (test)"})
        self.assertFalse(caisse.chantrea_pharmacie_id)

    def test_caisse_existante_rejoint_sa_pharmacie(self):
        branche = self.env["res.company"].create({"name": "Kep (test)", "parent_id": self.mere.id})
        self.env.user.company_ids |= branche
        entrepot = self.env["stock.warehouse"].search([("company_id", "=", branche.id)], limit=1)
        caisse = self.env["pos.config"].with_company(branche).create(
            {"name": "Kep (test)", "picking_type_id": entrepot.pos_type_id.id})
        self.assertFalse(caisse.chantrea_pharmacie_id)
        kep = self.Pharmacie.create({"name": "Kep (test)", "code": "TKE", "company_id": branche.id,
                                     "warehouse_id": entrepot.id})
        self.assertEqual(caisse.chantrea_pharmacie_id, kep)

    def test_compteurs_de_la_fiche(self):
        caisse = self.nouvelle_caisse(self.pp)
        self.assertEqual(self.pp.nb_sessions_ouvertes, 0)
        caisse.with_company(self.pp.company_id).open_ui()
        self.pp.invalidate_recordset(["nb_sessions_ouvertes"])
        self.assertEqual(self.pp.nb_sessions_ouvertes, 1)
        self.assertEqual(self.pp.ventes_du_jour, 0.0)
