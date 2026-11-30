import base64

from odoo.tools import file_open


def configurer_societe(env):
    """Identité de Chantrea Systems, appliquée à l'installation du module.

    Les réglages communs à toutes les bases au Cambodge (USD, riel, langues)
    sont faits par chantrea_kh. Société en cours d'immatriculation : numéro
    d'enregistrement et numéro de TVA restent vides. Aucune donnée réelle n'est écrite ici.
    """
    company = env.ref("base.main_company")
    company.write({
        "name": "Chantrea Systems",
        "city": "Kampot",
        "country_id": env.ref("base.kh").id,
        "vat": False,
        "company_registry": False,
        # Couleurs de la charte du site (vert et or).
        "primary_color": "#1f6b3c",
        "secondary_color": "#d9a441",
    })
    # Logo « pingouin dans le croissant » du site chantrea (version claire).
    with file_open("chantrea_base/static/img/logo_chantrea.png", "rb") as logo:
        company.logo = base64.b64encode(logo.read())


def post_init_hook(env):
    configurer_societe(env)
    # Interface interne en français pour l'administrateur.
    env.ref("base.user_admin").write({"lang": "fr_FR", "tz": "Asia/Phnom_Penh"})
