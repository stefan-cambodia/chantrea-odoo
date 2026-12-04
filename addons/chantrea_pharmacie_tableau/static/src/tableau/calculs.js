/**
 * Calculs purs du tableau de bord (lot 14, D73), sans dépendance : testés avec Node
 * (tests/calculs.test.mjs).
 */

/**
 * Évolution d'un indicateur par rapport à une référence : en pourcentage, ou en points pour un taux.
 * @returns {{ ecart: number, unite: "%" | "pt" } | null} null sans référence, ou si la référence est nulle.
 */
export function evolution(valeur, reference, format) {
    if (reference === null || reference === undefined) {
        return null;
    }
    if (format === "pourcent") {
        return { ecart: arrondi(valeur - reference, 1), unite: "pt" };
    }
    if (!reference) {
        return null;
    }
    return { ecart: arrondi((100 * (valeur - reference)) / Math.abs(reference), 0), unite: "%" };
}

/**
 * Couleur d'une évolution : « bon », « mauvais » ou « neutre », selon le sens de l'indicateur
 * (1 : plus haut est mieux ; -1 : plus bas est mieux ; 0 : sans jugement).
 */
export function tendance(evo, sens) {
    if (!evo || !sens || !evo.ecart) {
        return "neutre";
    }
    return evo.ecart * sens > 0 ? "bon" : "mauvais";
}

/**
 * Texte d'une évolution : « +12 % », « −3 % », « +1,5 pt » (séparateur décimal de la langue). Une langue
 * que le navigateur ne connaît pas (le khmer dans Chrome de bureau) passe en anglais, pas en celle du système.
 */
export function texteEvolution(evo, locale = "en-US") {
    if (!evo) {
        return "–";
    }
    const connue = Intl.NumberFormat.supportedLocalesOf([locale]).length ? locale : "en-US";
    const nombre = new Intl.NumberFormat(connue, {
        maximumFractionDigits: evo.unite === "pt" ? 1 : 0,
        signDisplay: "exceptZero",
    }).format(evo.ecart);
    return `${nombre} ${evo.unite}`;
}

function arrondi(valeur, decimales) {
    const facteur = 10 ** decimales;
    return Math.round(valeur * facteur) / facteur;
}
