// Règle du tiers payant hors ligne (D85), sans dépendance : testée avec Node (tests/regles_tiers.test.mjs). Même
// calcul que le serveur (adhesion.py, _calculer_part), sans le plafond annuel (le serveur le vérifie à la réception).

/**
 * @param {{taux: number, plafond_vente: number, ordonnance_requise: boolean, medicaments_seulement: boolean,
 *          classe_exclue_ids: Array}} tiers organisme chargé par la caisse
 * @param {Array<{product_id: number, montant: number, ordonnance: boolean}>} lignes
 * @param {(id: number) => object} produit produit chargé (product_tmpl_id.chantrea_medicament, chantrea_cles_allergie)
 * @returns {{montant: number, base: number}}
 */
export function partHorsLigne(tiers, lignes, produit) {
    if (!tiers) {
        return { montant: 0, base: 0 };
    }
    const exclues = new Set((tiers.classe_exclue_ids || []).map((c) => (typeof c === "object" ? c.id : c)));
    let base = 0;
    for (const ligne of lignes) {
        const modele = produit(ligne.product_id)?.product_tmpl_id;
        if (!(ligne.montant > 0) || !modele) {
            continue;
        }
        if (tiers.medicaments_seulement && !modele.chantrea_medicament) {
            continue;
        }
        if (tiers.ordonnance_requise && !ligne.ordonnance) {
            continue;
        }
        const classes = modele.chantrea_cles_allergie?.classes || [];
        if (classes.some((c) => exclues.has(c))) {
            continue;
        }
        base += ligne.montant;
    }
    let montant = (base * tiers.taux) / 100;
    if (tiers.plafond_vente && montant > tiers.plafond_vente) {
        montant = tiers.plafond_vente;
    }
    return { montant: Math.round(montant * 100) / 100, base };
}

/**
 * Plafond annuel hors ligne (lot 37, D157) : la part ne dépasse pas le reste chargé par la caisse (jamais affiché),
 * diminué des parts de ses ventes que ce reste ne compte pas encore.
 * @param {number} montant part calculée par partHorsLigne
 * @param {number|null|undefined} reste reste du plafond annuel ; null ou absent : pas de plafond connu
 * @param {number} pris parts des ventes de la caisse sur cette carte, pas encore comptées
 * @returns {{montant: number, atteint: boolean}}
 */
export function plafondAnnuelHorsLigne(montant, reste, pris) {
    if (reste === null || reste === undefined) {
        return { montant, atteint: false };
    }
    const disponible = Math.max(reste - (pris || 0), 0);
    if (montant > disponible + 0.000001) {
        return { montant: Math.round(disponible * 100) / 100, atteint: true };
    }
    return { montant, atteint: false };
}
