def post_init_hook(env):
    """Le moyen « Customer Account » sur toutes les caisses des pharmacies (D67)."""
    env["pos.config"].search([("chantrea_pharmacie_id", "!=", False)])._chantrea_assurer_compte_client()
