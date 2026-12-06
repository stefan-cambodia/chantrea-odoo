"""Import en base de nos traductions des textes d'Odoo et de l'OCA (i18n_clients/*.po des modules maison).

Les textes stockés en base (menus, vues, champs, pages, pays, courriels) sont importés :

- en entier quand un module qui fournit des traductions est installé ou mis à jour (son
  ``data/traductions.xml``, qui appelle ``_charger``) ;
- pour un module d'origine donné, chaque fois qu'Odoo recharge les traductions de ce module
  (installation, mise à jour, activation d'une langue) ;
- pour le plan comptable, après son chargement.

Les textes du code Python et JavaScript sont lus dans les mêmes fichiers par ``traductions_odoo.py``.
"""
import logging

from odoo import api, models
from odoo.tools.translate import TranslationImporter

from ..traductions_odoo import fichiers_clients, proprietaire, references_par_module

_logger = logging.getLogger(__name__)


class ChantreaTraductionsOdoo(models.AbstractModel):
    _name = "chantrea.traductions.odoo"
    _description = "Chantrea: translations of Odoo/OCA texts missing in their modules"

    @api.model
    def _charger(self, modules=None, langues=None):
        """Importe les i18n_clients/*.po des modules maison présents dans la base.

        ``modules`` : modules d'origine des enregistrements à traduire ; ``langues`` : langues actives à
        traiter (toutes par défaut).
        """
        actives = set(self.env["res.lang"].search([]).mapped("code"))
        # Modules installés ou en cours d'installation (le fournisseur des traductions charge les siennes
        # pendant sa propre installation).
        self.env.cr.execute("SELECT name FROM ir_module_module WHERE state IN ('installed', 'to install', 'to upgrade')")
        presents = {nom for nom, in self.env.cr.fetchall()}
        for langue in sorted(actives if langues is None else actives & set(langues)):
            for fichier in fichiers_clients(langue):
                if proprietaire(fichier) not in presents:
                    continue
                xmlids = None
                if modules is not None:
                    index = references_par_module(fichier)
                    xmlids = set().union(*(index.get(module, ()) for module in modules))
                    if not xmlids:
                        continue
                importeur = TranslationImporter(self.env.cr, verbose=False)
                importeur.load_file(str(fichier), langue, xmlids=xmlids)
                # Nos fichiers font foi, y compris pour les enregistrements qu'Odoo protège des mises à
                # jour (modèles de courriel, étapes) : sans « force_overwrite », une traduction corrigée
                # après relecture ne remplacerait pas l'ancienne.
                importeur.save(overwrite=True, force_overwrite=True)
                _logger.info("Traductions chargées : %s/%s (%s%s)", proprietaire(fichier), fichier.name, langue,
                             "" if modules is None else ", " + ", ".join(modules))
        return True


class IrModuleModule(models.Model):
    _inherit = "ir.module.module"

    def _load_module_terms(self, modules, langs, overwrite=False):
        """Après les traductions d'un module, remet les nôtres pour ce module.

        Sans cela, un module installé ou mis à jour après le module maison qui le traduit, ou une langue
        réactivée, perdrait nos traductions.
        """
        resultat = super()._load_module_terms(modules, langs, overwrite=overwrite)
        self.env["chantrea.traductions.odoo"]._charger(modules=list(modules), langues=langs)
        return resultat
