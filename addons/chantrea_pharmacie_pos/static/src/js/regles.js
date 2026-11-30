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

/** La délivrance doit-elle être validée par un pharmacien ? */
export function exigeDelivrance(delivrance) {
    return DELIVRANCES_CONTROLEES.includes(delivrance);
}

/**
 * Erreurs d'une délivrance saisie à la caisse (textes anglais, traduits par l'appelant).
 * @param {object} saisie {type, patient_nom, prescripteur_nom, date_ordonnance, numero_ordonnance, motif_derogation}
 * @param {string} delivrance « ordonnance » ou « stupefiant »
 */
export function erreursDelivrance(saisie, delivrance) {
    const erreurs = [];
    if (saisie.type === "derogation") {
        if (delivrance === "stupefiant") {
            erreurs.push("No exception is allowed for a narcotic or psychotropic: a prescription is required.");
        }
        if (!(saisie.motif_derogation || "").trim()) {
            erreurs.push("Give the reason for the exception.");
        }
    } else {
        for (const [champ, message] of [
            ["numero_ordonnance", "Enter the prescription number."],
            ["prescripteur_nom", "Enter the prescriber."],
            ["date_ordonnance", "Enter the prescription date."],
        ]) {
            if (!(saisie[champ] || "").toString().trim()) {
                erreurs.push(message);
            }
        }
    }
    if (!(saisie.patient_nom || "").trim()) {
        erreurs.push("Enter the patient's name.");
    }
    return erreurs;
}
