def post_init_hook(env):
    """Caisses de pharmacie existantes : connexion avec les employés (PIN des pharmaciens)."""
    caisses = env["pos.config"].search([("chantrea_pharmacie_id", "!=", False), ("module_pos_hr", "=", False)])
    for caisse in caisses:  # pos_hr n'écrit qu'une caisse à la fois
        caisse.module_pos_hr = True
