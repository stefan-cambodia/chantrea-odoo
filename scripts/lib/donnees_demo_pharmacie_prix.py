# Démo pharmacie, lot 27 (prix de vente et étiquettes), à lancer après la démo des achats (lot 15) :
#   CHANTREA_ENV=.env.pharmacie scripts/donnees_demo_pharmacie.sh --prix
# - politique : coefficient 1,6 par défaut, antibiotiques (J01) 1,5, diabète (A10) 1,4, asthme (R03) 1,5 ; les
#   médicaments de la démo se vendent au comprimé (0,04 à 0,12 $) : pas d'arrondi de 0,01 $ pour la catégorie
#   « Medicines » (0,05 $ ferait passer un comprimé de 0,07 à 0,10 $) ;
# - calcul de la nuit : prix changés proposés ; le manager en applique une partie (un prix ajusté à la main), en refuse
#   un : historique et étiquettes à réimprimer ; les autres restent à valider.
Changement = env["chantrea.prix.changement"]
manager = env["res.users"].search([("login", "=", "manager@demo.example")], limit=1)
Classe = env["chantrea.pharmacie.classe"]

if Changement.search_count([]):
    print("Lot 27 : prix de démo déjà chargés.")
elif not manager:
    print("Lot 27 : pas de manager de démo, rien à faire.")
else:
    env.company.root_id.write({"chantrea_prix_coefficient": 1.6, "chantrea_prix_arrondi": 0.05,
                               "chantrea_prix_seuil": 3.0})
    env["product.category"].search([("name", "=", "Medicines")]).write({"chantrea_prix_arrondi": 0.01})
    for code, valeurs in (("J01", {"chantrea_prix_coefficient": 1.5}),
                          ("A10", {"chantrea_prix_coefficient": 1.4}),
                          ("R03", {"chantrea_prix_coefficient": 1.5})):
        Classe.search([("code", "=", code)]).write(valeurs)
    propositions = env["product.template"]._cron_prix()
    du_manager = propositions.with_user(manager).with_context(allowed_company_ids=manager.company_ids.ids)
    antibiotiques = du_manager.filtered(lambda c: c.classe_id.code == "J01")
    ajuste = antibiotiques.filtered(lambda c: abs(c.prix_calcule + 0.01 - c.ancien_prix) > 0.001)[:1]
    if ajuste:
        ajuste.nouveau_prix = ajuste.prix_calcule + 0.01  # ajusté par le manager
    if antibiotiques:
        antibiotiques.action_appliquer()
    refus = (du_manager - antibiotiques).filtered(lambda c: c.ecart < 0)[:1]
    if refus:
        refus.motif_refus = "Keep the price: competitor across the street (demo)"
        refus.action_refuser()
    env.cr.commit()
    print(f"Lot 27 : {len(propositions)} prix changés proposés, {len(antibiotiques)} appliqués (antibiotiques), "
          f"{len(refus)} refusé, {Changement.search_count([('state', '=', 'proposee')])} à valider ; "
          f"{env['product.template'].search_count([('chantrea_etiquette_a_imprimer', '=', True)])} étiquette(s) "
          f"à réimprimer.")
