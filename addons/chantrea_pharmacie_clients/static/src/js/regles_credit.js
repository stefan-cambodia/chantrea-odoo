// Crédit d'un client pro hors ligne (lot 37, D158), sans dépendance : testé avec Node (tests/credit.test.mjs).

/**
 * Motifs d'un accord du pharmacien pour une vente à crédit faite hors ligne. La caisse garde, sans l'afficher, le
 * crédit encore disponible du client et « facture en retard » (rechargés toutes les 5 minutes en ligne).
 * @param {{disponible: number, retard: boolean}|null|undefined} situation ce que la caisse garde ; absent : inconnu
 * @param {number} credit crédit de cette vente
 * @param {number} pris crédits des ventes de la caisse à ce client que la situation ne compte pas encore
 * @returns {Array<{type: string}>} « hors_ligne » (rien de connu), « plafond », « retard » ; vide : la vente passe
 */
export function motifsCreditHorsLigne(situation, credit, pris) {
    if (!situation || typeof situation.disponible !== "number") {
        return [{ type: "hors_ligne" }];
    }
    const motifs = [];
    if (credit + (pris || 0) > situation.disponible + 0.005) {
        motifs.push({ type: "plafond" });
    }
    if (situation.retard) {
        motifs.push({ type: "retard" });
    }
    return motifs;
}
