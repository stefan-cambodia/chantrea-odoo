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
 * Lots qu'on peut encore vendre (ni périmés, ni rappelés, ni épuisés), le premier à périmer en tête (FEFO).
 * @param {Array<{name: string, expiration_date: any, product_qty: number, chantrea_rappele?: boolean}>} lots
 * @param {Object<string, number>} utilises quantités déjà prises dans des commandes en cours, par lot
 * @param {number} maintenant millisecondes
 */
export function lotsDisponibles(lots, utilises, maintenant) {
    return lots
        .filter((lot) => !lot.chantrea_rappele && !estPerime(lot.expiration_date, maintenant))
        .filter((lot) => (lot.product_qty || 0) > (utilises[lot.name] || 0))
        .sort((a, b) => {
            const da = enMillis(a.expiration_date) ?? Infinity;
            const db = enMillis(b.expiration_date) ?? Infinity;
            return da - db || a.name.localeCompare(b.name);
        });
}

/**
 * Répartition d'une ligne sur les lots quand son lot n'en a plus assez : le lot de la ligne d'abord
 * (choisi à la caisse), puis les suivants dans l'ordre FEFO. Ce qui dépasse tout le stock reste sur le
 * lot de la ligne (la vente n'est jamais bloquée, D10 ; écart corrigé par un inventaire).
 * @param {number} quantite quantité de la ligne
 * @param {string} lotLigne lot de la ligne
 * @param {Array<{name: string, disponible: number}>} lots lots vendables, FEFO, avec ce qui reste
 *        pour cette ligne (déduction faite des autres lignes et des autres commandes en cours)
 * @returns {Array<{lot: string, quantite: number}>} le lot de la ligne en tête ; un seul élément si
 *          rien n'est à répartir
 */
export function repartirSurLots(quantite, lotLigne, lots) {
    const disponibles = new Map(lots.map((lot) => [lot.name, Math.max(lot.disponible || 0, 0)]));
    const enTete = Math.min(quantite, disponibles.get(lotLigne) || 0);
    const parts = [{ lot: lotLigne, quantite: enTete }];
    let reste = quantite - enTete;
    for (const lot of lots) {
        if (reste <= 0) {
            break;
        }
        const prise = Math.min(reste, disponibles.get(lot.name));
        if (lot.name !== lotLigne && prise > 0) {
            parts.push({ lot: lot.name, quantite: prise });
            reste -= prise;
        }
    }
    parts[0].quantite += reste;
    return parts[0].quantite > 0 ? parts : parts.slice(1);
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

/**
 * Accord d'un pharmacien nécessaire pour cette vente (D61) : remise au-delà du plafond (en %, 0 = pas
 * de contrôle) ou retour (réglage).
 * @param {Array<{qty: number, discount: number, nom: string}>} lignes
 * @returns {{remises: string[], retour: boolean, requis: boolean}}
 */
export function besoinAccord(lignes, remiseMax, retourAccord) {
    const remises = remiseMax
        ? lignes.filter((ligne) => ligne.qty > 0 && (ligne.discount || 0) > remiseMax).map((ligne) => ligne.nom)
        : [];
    const retour = Boolean(retourAccord) && lignes.some((ligne) => ligne.qty < 0);
    return { remises, retour, requis: remises.length > 0 || retour };
}
