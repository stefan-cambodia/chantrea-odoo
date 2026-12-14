"""Cinquième audit de sécurité (lot 33, D146) : relevé bancaire KHQR du lot 30. Une attaque par test, jouée avec les
droits de l'attaquant (manager d'une seule pharmacie, fichier piégé)."""
import base64
from datetime import timedelta

from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import new_test_user, tagged

from .test_releve import ReleveCase


@tagged("post_install", "-at_install", "chantrea")
class TestAuditLot33Banque(ReleveCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.manager_pp = new_test_user(
            cls.env, login="manager_pp_banque33", groups="chantrea_pharmacie.groupe_manager",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)])

    def releve_sr(self):
        """Relevé de Siem Reap (brouillon), créé par un manager des deux pharmacies."""
        return self.env["chantrea.releve"].with_env(self.en_tant_que(self.manager)).create({
            "pharmacie_id": self.sr.id, "format_id": self.format.id,
            "fichier": base64.b64encode(b"Date,Credit,Debit,Currency,Reference,Description\n"),
            "nom_fichier": "sr.csv"})

    def test_s102_actions_sur_le_releve_d_une_autre_pharmacie(self):
        """Les boutons écrivent en sudo : un manager de Phnom Penh remettait en brouillon ou rapprochait à nouveau le
        relevé de Siem Reap, qu'il ne voit pas."""
        releve = self.releve_sr()
        sien = releve.with_env(self.en_tant_que(self.manager_pp))
        for action in (sien.action_brouillon, sien.action_rapprocher, sien.action_importer):
            with self.assertRaises(AccessError):
                action()

    def test_s103_format_partage(self):
        """Le format d'une banque sert à toutes les pharmacies : un manager de Phnom Penh élargissait sa tolérance
        à plusieurs jours, et un paiement absent du relevé de Siem Reap trouvait toujours une ligne du même montant."""
        self.releve_sr()
        format_ = self.format.with_env(self.en_tant_que(self.manager_pp))
        with self.assertRaises(AccessError):
            format_.write({"tolerance_minutes": 60 * 24 * 30})
        with self.assertRaises(AccessError):
            format_.unlink()
        # Son propre format, oui ; mais une tolérance de plusieurs jours n'a pas de sens.
        sien = format_.copy({"name": "ABA (Phnom Penh)"})
        with self.assertRaises(ValidationError):
            sien.write({"tolerance_minutes": 60 * 24 * 30})

    def test_s104_montants_non_finis(self):
        """« nan », « inf » ou 1e400 étaient lus comme des montants (float) : ligne impossible à apparier, ou valeur
        infinie enregistrée."""
        paiement = self.vente_khqr(6)
        for valeur in ("nan", "inf", "-inf", "1e400", "1e15"):
            with self.assertRaises(UserError):
                self.releve([f"{self.heure_locale(paiement)},{valeur},,USD,,"])

    def test_s105_fichier_remplace_sans_trace(self):
        """Un relevé remis en brouillon recevait un autre fichier (retouché : paiement absent ajouté) : le premier
        disparaissait sans trace. Chaque fichier importé reste dans l'historique avec son empreinte."""
        paiement = self.vente_khqr(6, il_y_a=timedelta(hours=1))
        releve = self.releve([f"{self.heure_locale(paiement)},9.99,,USD,X,autre"])
        self.assertEqual(len(releve.manquant_ids), 1)
        releve.with_env(self.en_tant_que(self.manager)).action_brouillon()
        retouche = f"Date,Credit,Debit,Currency,Reference,Description\n{self.heure_locale(paiement)},{paiement.amount},,USD,,\n"
        releve.with_env(self.en_tant_que(self.manager)).write({
            "fichier": base64.b64encode(retouche.encode()), "nom_fichier": "retouche.csv"})
        releve.with_env(self.en_tant_que(self.manager)).action_importer()
        self.assertFalse(releve.manquant_ids)
        pieces = releve.message_ids.attachment_ids
        self.assertEqual(sorted(pieces.mapped("name")), ["aba.csv", "retouche.csv"])
        self.assertEqual(len(releve.message_ids.filtered(lambda m: "SHA-256" in (m.body or ""))), 2)

    def test_s112_releve_importe_supprime(self):
        """Un manager supprimait un relevé importé : fichier, paiements absents et historique disparaissaient avec
        lui. Seul un relevé jamais importé se supprime."""
        paiement = self.vente_khqr(6, il_y_a=timedelta(hours=1))
        releve = self.releve([f"{self.heure_locale(paiement)},9.99,,USD,X,autre"])
        moi = releve.with_env(self.en_tant_que(self.manager))
        with self.assertRaises(UserError):
            moi.unlink()
        moi.action_brouillon()
        with self.assertRaises(UserError):
            moi.unlink()
        self.assertTrue(releve.exists())
        neuf = self.releve_sr()
        neuf.with_env(self.en_tant_que(self.manager)).unlink()
        self.assertFalse(neuf.exists(), "un relevé jamais importé se supprime")

    def test_s113_explication_sans_trace(self):
        """Un manager expliquait un paiement KHQR absent du relevé (« payé autrement ») : l'écart disparaissait sans
        que l'on sache qui l'avait expliqué. Chaque explication reste dans l'historique du relevé."""
        paiement = self.vente_khqr(6, il_y_a=timedelta(hours=1))
        releve = self.releve([f"{self.heure_locale(paiement)},9.99,,USD,X,autre"])
        manquant = releve.manquant_ids.with_env(self.en_tant_que(self.manager_pp))
        manquant.explication = "Paid in cash"
        releve.ligne_ids.with_env(self.en_tant_que(self.manager_pp)).explication = "Transfer"
        notes = releve.message_ids.filtered(lambda m: "Paid in cash" in (m.body or "") or "Transfer" in (m.body or ""))
        self.assertEqual(len(notes), 2)
        self.assertTrue(all(self.manager_pp.name in n.body for n in notes))

    def test_s115_formule_dans_le_fichier(self):
        """Le libellé et la référence viennent du fichier de la banque (texte d'un tiers) ; exportés vers Excel par
        Odoo, « =HYPERLINK(…) » devenait une formule. Ils sont gardés en texte."""
        releve = self.releve(['01/12/2026 10:00:00,25.00,,USD,=1+1,"=HYPERLINK(""http://exemple.invalid"",""Ok"")"',
                              "01/12/2026 11:00:00,30.00,,USD,+ABC,@SUM(A1)"])
        self.assertEqual(sorted(releve.ligne_ids.mapped("reference")), ["'+ABC", "'=1+1"])
        self.assertTrue(all(l.startswith("'") for l in releve.ligne_ids.mapped("libelle")))
