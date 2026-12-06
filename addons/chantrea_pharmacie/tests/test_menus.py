"""Chaque menu Pharmacies s'ouvre pour chaque rôle, sans erreur d'accès (lot 22).

Défaut trouvé en préparant les guides : « Expiring soon » lisait un réglage de la société mère, que le
pharmacien d'une seule pharmacie ne peut pas lire. Ce test ouvre, comme l'utilisateur, tous les menus
qu'il atteint (modules installés au moment du test) : action serveur exécutée, vues chargées, premières
lignes de la liste lues avec leurs colonnes.
"""
import logging

from odoo.tests import tagged
from odoo.tools.safe_eval import safe_eval

from .common import PharmacieCase

_logger = logging.getLogger(__name__)


@tagged("post_install", "-at_install", "chantrea")
class TestMenusParRole(PharmacieCase):

    def _menus_atteints(self, env):
        """Menus sous « Pharmacies » que l'utilisateur voit, parents compris (comme le client web)."""
        menus = env["ir.ui.menu"].load_menus(False)
        racine = self.env.ref("chantrea_pharmacie.menu_racine").id
        a_voir, atteints = [racine], []
        while a_voir:
            menu = menus.get(a_voir.pop())
            if not menu:
                continue
            atteints.append(menu["id"])
            a_voir.extend(menu["children"])
        return env["ir.ui.menu"].browse(atteints)

    def _ouvrir(self, env, menu):
        """Ce que fait le client web à l'ouverture du menu, en plus simple."""
        action = menu.sudo().action
        if not action:
            return
        if action._name == "ir.actions.server":
            resultat = action.with_env(env).run()
            if not resultat or resultat.get("type") != "ir.actions.act_window":
                return
            modele, domaine, contexte = resultat["res_model"], resultat.get("domain") or [], resultat.get("context") or {}
            vues = [(vue, mode) for vue, mode in resultat.get("views", [])] or [(False, "list")]
        elif action._name == "ir.actions.act_window":
            evaluation = dict(env["ir.actions.actions"]._get_eval_context(), allowed_company_ids=env.companies.ids,
                              context=env.context)
            modele = action.res_model
            domaine = safe_eval(action.domain or "[]", evaluation)
            contexte = safe_eval(action.context or "{}", evaluation) if isinstance(action.context, str) else {}
            vues = [(False, mode) for mode in action.view_mode.split(",") if mode in ("list", "form", "kanban")]
        else:
            return  # actions client (tableau de bord : ses propres tests), adresses
        Modele = env[modele].with_context(**{k: v for k, v in contexte.items() if not k.startswith("search_default")})
        donnees = Modele.get_views(vues or [(False, "list")])
        if isinstance(domaine, str):
            domaine = safe_eval(domaine, {"uid": env.uid, "allowed_company_ids": env.companies.ids})
        champs = donnees["models"][modele]["fields"]
        Modele.web_search_read(domaine, {nom: {} for nom in champs}, limit=20)

    def test_menus_ouverts_par_chaque_role(self):
        for utilisateur in (self.caissier_pp, self.pharmacien_pp, self.manager):
            env = self.en_tant_que(utilisateur)
            menus = self._menus_atteints(env)
            self.assertTrue(menus, utilisateur.login)
            for menu in menus:
                with self.subTest(utilisateur=utilisateur.login, menu=menu.complete_name):
                    self._ouvrir(env, menu)
            _logger.info("%s : %s menus ouverts", utilisateur.login, len(menus))
