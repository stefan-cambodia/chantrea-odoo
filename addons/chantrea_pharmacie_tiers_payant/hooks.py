def post_init_hook(env):
    """Le moyen « Tiers payant » sur toutes les caisses des pharmacies (D85)."""
    env["pos.config"].search([("chantrea_pharmacie_id", "!=", False)])._chantrea_assurer_tiers_payant()
