"""Deux pharmacies (Phnom Penh, Siem Reap) et trois utilisateurs, communs aux tests."""
from odoo.tests import TransactionCase, new_test_user


class PharmacieCase(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mere = cls.env.company.root_id
        cls.kh = cls.env.ref("base.kh")
        cls.Pharmacie = cls.env["chantrea.pharmacie"]
        cls.pp = cls.Pharmacie.create({"name": "Phnom Penh (test)", "code": "tpp", "city": "Phnom Penh"})
        cls.sr = cls.Pharmacie.create({"name": "Siem Reap (test)", "code": "TSR", "city": "Siem Reap"})
        cls.manager = new_test_user(
            cls.env, login="manager_pharmacies", groups="chantrea_pharmacie.groupe_manager",
            company_id=cls.mere.id, company_ids=[(6, 0, (cls.mere | cls.pp.company_id | cls.sr.company_id).ids)])
        cls.pharmacien_pp = new_test_user(
            cls.env, login="pharmacien_pp", groups="chantrea_pharmacie.groupe_pharmacien",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)])
        cls.caissier_pp = new_test_user(
            cls.env, login="caissier_pp", groups="chantrea_pharmacie.groupe_assistant",
            company_id=cls.pp.company_id.id, company_ids=[(6, 0, cls.pp.company_id.ids)])

    @classmethod
    def en_tant_que(cls, utilisateur):
        """Environnement de l'utilisateur, avec toutes ses sociétés autorisées actives."""
        return cls.env(user=utilisateur, context=dict(cls.env.context, allowed_company_ids=utilisateur.company_ids.ids))
