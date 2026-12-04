// Règles du crédit (D68), sans dépendance : testées avec Node (tests/regles_credit.test.mjs).

/**
 * Ce qui demande l'accord d'un pharmacien pour une vente à crédit.
 * @param {{plafond: number, dette: number, retard: number, credit: number, retardMax: number}} situation
 * @returns {Array<{type: "plafond"|"retard"}>}
 */
export function motifsCredit({ plafond = 0, dette = 0, retard = 0, credit = 0, retardMax = 0 }) {
    const motifs = [];
    if (dette + credit > plafond + 0.005) {
        motifs.push({ type: "plafond", plafond, dette, credit });
    }
    if (retardMax && retard > retardMax) {
        motifs.push({ type: "retard", retard });
    }
    return motifs;
}
