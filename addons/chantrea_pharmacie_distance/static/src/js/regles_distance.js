// Règle des médicaments sous ordonnance commandés à distance (lot 19, D98), calcul pur testé avec Node.
// La caisse l'applique en ajoutant un médicament à une préparation ; le serveur la revérifie à « Prête ».

/**
 * Refus pour un médicament de classe `classe` ("libre", "conseil", "ordonnance", "stupefiant") selon la règle
 * des réglages ("photo", "comptoir", "aucune") : "aucune" ou "stupefiant" (vente refusée), "photo" (ordonnance
 * pas encore vérifiée par un pharmacien : avertissement), null (accepté).
 */
export function refusDistance(classe, regle, ordonnanceVerifiee) {
    if (regle === "aucune" && (classe === "ordonnance" || classe === "stupefiant")) {
        return "aucune";
    }
    if (regle === "photo" && classe === "stupefiant") {
        return "stupefiant";
    }
    if (regle === "photo" && classe === "ordonnance" && !ordonnanceVerifiee) {
        return "photo";
    }
    return null;
}
