// Règlement des dettes à la caisse (lot 30, D134) : calculs sans dépendance à Odoo, testés par
// tests/reglement.test.mjs avec Node. Même répartition que le serveur (models/reglement.py, repartir).

const arrondi = (valeur) => Math.round(valeur * 100) / 100;

/** Montant réparti sur les dettes choisies, dans leur ordre (les plus anciennes d'abord) : la dernière payée peut
 * l'être en partie. Rend [{id, nom, paye, reste}] des dettes touchées. */
export function repartirReglement(dettes, montant) {
    const parts = [];
    let disponible = arrondi(montant);
    for (const dette of dettes) {
        if (disponible <= 0.005) {
            break;
        }
        const paye = arrondi(Math.min(dette.reste, disponible));
        if (paye > 0) {
            parts.push({ id: dette.id, nom: dette.nom, paye, reste: arrondi(dette.reste - paye) });
            disponible = arrondi(disponible - paye);
        }
    }
    return parts;
}

/** Erreur du choix (texte à traduire par l'appelant) ou null : au moins une dette, un montant positif, pas plus
 * que le dû choisi (pas d'acompte, D134). */
export function erreurReglement(choisies, montant) {
    if (!choisies.length) {
        return "aucune";
    }
    if (!(montant > 0)) {
        return "montant";
    }
    const maximum = arrondi(choisies.reduce((total, dette) => total + dette.reste, 0));
    if (montant > maximum + 0.005) {
        return "trop";
    }
    return null;
}
