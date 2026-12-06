// Règles pures de la présence d'un pharmacien (D104), testées avec Node (tests/regles_equipes.test.mjs).

/** Classes de délivrance qui demandent un pharmacien pointé dans la pharmacie. */
export const DELIVRANCES_PHARMACIEN = ["conseil", "ordonnance", "stupefiant"];

/** Vrai si la vente de ce médicament demande l'accord d'un manager : il exige un pharmacien, aucun n'est pointé
 *  (d'après la dernière liste reçue du serveur), et la vente n'a pas déjà cet accord. */
export function accordSansPharmacienRequis(modele, pharmaciensPresents, accordDejaDonne) {
    if (!modele?.chantrea_medicament || !DELIVRANCES_PHARMACIEN.includes(modele.chantrea_delivrance)) {
        return false;
    }
    if (accordDejaDonne) {
        return false;
    }
    return !(pharmaciensPresents && pharmaciensPresents.length);
}
