"""Bases déjà installées : active le chinois simplifié et le russe. Les langues ne sont
activées qu'à l'installation du module (post_init_hook) : une mise à jour ne le refait pas."""
from odoo import SUPERUSER_ID, api

from odoo.addons.chantrea_base.hooks import activer_langues


def migrate(cr, version):
    activer_langues(api.Environment(cr, SUPERUSER_ID, {}))
