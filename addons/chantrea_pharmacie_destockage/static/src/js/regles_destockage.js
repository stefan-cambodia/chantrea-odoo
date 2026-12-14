// Remise de déstockage à la caisse (lot 32, D142), sans dépendance à Odoo (testée par
// tests/destockage.test.mjs avec Node).

/**
 * Remise (%) qui mène du prix de la ligne au prix réduit validé, arrondie au centième inférieur (le client ne
 * paie jamais moins que le prix réduit) ; 0 si le prix de la ligne est déjà plus bas (tarif d'un client pro :
 * le prix le plus bas des deux).
 */
export function remiseDestockage(prixUnitaire, prixReduit) {
    if (!(prixUnitaire > 0) || !(prixReduit >= 0) || prixReduit >= prixUnitaire) {
        return 0;
    }
    return Math.floor((1 - prixReduit / prixUnitaire) * 10000 + 1e-6) / 100;
}

/**
 * Nouvelle remise d'une ligne quand sa remise de déstockage passe de `ancienne` à `nouvelle` : une remise
 * manuelle en plus (au-delà de l'ancienne remise de déstockage) est gardée en plus ; une remise baissée à la
 * main sous la remise de déstockage la retrouve (remise d'office).
 */
export function remiseLigne(discount, ancienne, nouvelle) {
    const manuelle = Math.max(0, (discount || 0) - (ancienne || 0));
    return Math.min(100, Math.round((nouvelle + manuelle) * 100) / 100);
}

/** Part de la remise donnée à la caisse, soumise au plafond et à l'accord d'un pharmacien (D61). */
export function remiseSoumiseAccord(qty, discount, remiseDestockage) {
    if (!(qty > 0) || !remiseDestockage) {
        return discount || 0;
    }
    return Math.max(0, Math.round(((discount || 0) - remiseDestockage) * 100) / 100);
}

/** Remise en cours pour ce produit et ce lot parmi celles chargées par la caisse, ou null. */
export function destockageDuLot(destockages, produitId, lot) {
    if (!lot) {
        return null;
    }
    return (
        destockages
            .filter((d) => d.produitId === produitId && d.lot === lot)
            .sort((a, b) => a.prixReduit - b.prixReduit)[0] || null
    );
}
