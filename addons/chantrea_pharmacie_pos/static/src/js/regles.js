// Règles de la caisse de pharmacie, sans dépendance à Odoo (testées par tests/regles.test.mjs avec Node).

/** Délivrances qui exigent une ordonnance ou une dérogation validée par un pharmacien. */
export const DELIVRANCES_CONTROLEES = ["ordonnance", "stupefiant"];

/** Date de péremption → millisecondes : objet luxon (modèles de la caisse), texte UTC
 *  « AAAA-MM-JJ HH:MM:SS » (serveur) ou rien. */
export function enMillis(valeur) {
    if (!valeur) {
        return null;
    }
    if (typeof valeur.toMillis === "function") {
        return valeur.toMillis();
    }
    const texte = String(valeur);
    return Date.parse(texte.includes("T") ? texte : texte.replace(" ", "T") + "Z");
}

export function estPerime(peremption, maintenant) {
    const millis = enMillis(peremption);
    return millis !== null && millis < maintenant;
}

/**
 * Lots qu'on peut encore vendre, le premier à périmer en tête (FEFO).
 * @param {Array<{name: string, expiration_date: any, product_qty: number}>} lots
 * @param {Object<string, number>} utilises quantités déjà prises dans des commandes en cours, par lot
 * @param {number} maintenant millisecondes
 */
export function lotsDisponibles(lots, utilises, maintenant) {
    return lots
        .filter((lot) => !estPerime(lot.expiration_date, maintenant))
        .filter((lot) => (lot.product_qty || 0) > (utilises[lot.name] || 0))
        .sort((a, b) => {
            const da = enMillis(a.expiration_date) ?? Infinity;
            const db = enMillis(b.expiration_date) ?? Infinity;
            return da - db || a.name.localeCompare(b.name);
        });
}

/** Contrôle du visa à l'ajout d'un médicament : null (rien), « avertissement » ou « blocage ». */
export function controleVisa(etatVisa, reglage) {
    if (!etatVisa || etatVisa === "valide" || !reglage || reglage === "aucun") {
        return null;
    }
    return reglage;
}

/**
 * Ce que la caisse demande pour un médicament : « obligatoire » (ordonnance ou dérogation validée,
 * vente bloquée sans), « facultative » (ordonnance proposée, vente possible sans) ou null (rien).
 * Même règle que le serveur (pos.order._chantrea_exigence).
 * @param {string} classe délivrance du médicament (libre, conseil, ordonnance, stupefiant)
 * @param {string} mode réglage « Prescription-only medicines » : obligatoire, facultative, aucune
 * @param {boolean} stupefiantStrict réglage « Narcotics: prescription always required »
 */
export function exigenceOrdonnance(classe, mode, stupefiantStrict) {
    if (classe === "stupefiant" && stupefiantStrict) {
        return "obligatoire";
    }
    if (!DELIVRANCES_CONTROLEES.includes(classe) || !["obligatoire", "facultative"].includes(mode)) {
        return null;
    }
    return mode;
}

/**
 * Erreurs d'une délivrance saisie à la caisse, sous forme de codes (textes dans la fenêtre,
 * pour les traductions) : « stupefiant », « motif », « numero », « prescripteur », « date », « patient ».
 * @param {object} saisie {type, patient_nom, prescripteur_nom, date_ordonnance, numero_ordonnance, motif_derogation}
 * @param {string} delivrance « ordonnance » ou « stupefiant »
 */
export function erreursDelivrance(saisie, delivrance) {
    const vide = (valeur) => !(valeur || "").toString().trim();
    const erreurs = [];
    if (saisie.type === "derogation") {
        if (delivrance === "stupefiant") {
            erreurs.push("stupefiant");
        }
        if (vide(saisie.motif_derogation)) {
            erreurs.push("motif");
        }
    } else {
        for (const [champ, code] of [
            ["numero_ordonnance", "numero"],
            ["prescripteur_nom", "prescripteur"],
            ["date_ordonnance", "date"],
        ]) {
            if (vide(saisie[champ])) {
                erreurs.push(code);
            }
        }
    }
    if (vide(saisie.patient_nom)) {
        erreurs.push("patient");
    }
    return erreurs;
}

/**
 * Allergies du patient concernées par un médicament (libellés), vide sinon.
 * @param {{classes: number[], dci: string}|false} cles classe du médicament et ses parentes, DCI (minuscules)
 * @param {{classes: {id: number, nom: string}[], dci: string[]}|false} allergies du patient
 */
export function allergiesConcernees(cles, allergies) {
    if (!cles || !allergies) {
        return [];
    }
    const trouvees = (allergies.classes || [])
        .filter((classe) => (cles.classes || []).includes(classe.id))
        .map((classe) => classe.nom);
    for (const motCle of allergies.dci || []) {
        if (motCle && (cles.dci || "").includes(motCle)) {
            trouvees.push(motCle);
        }
    }
    return trouvees;
}
