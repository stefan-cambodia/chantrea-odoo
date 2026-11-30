import logging

_logger = logging.getLogger(__name__)

# Langues proposées : khmer, anglais, français, chinois simplifié et russe.
LANGUES = ("fr_FR", "en_US", "km_KH", "zh_CN", "ru_RU")


def apres_plan_comptable(env, company):
    """Réglages qui dépendent du plan comptable.

    Appelée à l'installation du module ET juste après le chargement du plan
    comptable cambodgien (voir models/account_chart_template.py) : selon l'ordre
    d'installation, Odoo charge le plan après nos hooks et impose alors la
    devise du pays (KHR). Tout n'est modifiable que tant qu'aucune écriture
    comptable n'existe.
    """
    usd, khr = env.ref("base.USD"), env.ref("base.KHR")
    ecritures = env["account.move.line"].search_count([("company_id", "=", company.id)], limit=1)

    # Devise principale USD.
    if company.currency_id != usd:
        if ecritures:
            _logger.error(
                "chantrea_kh : la devise de la société est %s et des écritures existent ; "
                "passage en USD impossible.", company.currency_id.name)
        else:
            company.currency_id = usd
    khr.active = True

    # Listes de prix créées en KHR : passage en USD tant qu'aucune vente ne les utilise.
    # (Le modèle des devis n'existe que si l'application Ventes est installée.)
    for liste in env["product.pricelist"].with_context(active_test=False).search(
            [("currency_id", "=", khr.id), ("company_id", "in", [False, company.id])]):
        if "sale.order" in env and env["sale.order"].search_count([("pricelist_id", "=", liste.id)], limit=1):
            continue
        liste.currency_id = usd

    # Journal des ventes : code « INV » (préfixe des numéros de facture),
    # seulement s'il n'a encore servi à rien.
    journal = env["account.journal"].search(
        [("company_id", "=", company.id), ("type", "=", "sale")], limit=1)
    if journal and journal.code != "INV" and not env["account.move"].search_count(
            [("journal_id", "=", journal.id)], limit=1):
        journal.write({"code": "INV", "name": "Factures clients"})


def activer_langues(env):
    langs = env["res.lang"].with_context(active_test=False).search([("code", "in", LANGUES)])
    env["base.language.install"].create({
        "lang_ids": [(6, 0, langs.ids)],
        "overwrite": False,
    }).lang_install()


def post_init_hook(env):
    # Le riel reste actif, sans décimales (pas de sous-unité en pratique).
    env.ref("base.KHR").write({"active": True, "rounding": 1.0})
    apres_plan_comptable(env, env.ref("base.main_company"))
    activer_langues(env)
