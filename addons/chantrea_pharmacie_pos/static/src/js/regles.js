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
 * Stock des lots diminué des ventes payées que le stock lu ne compte pas encore (lot 37, D156) : vendues hors
 * ligne, ou reçues par le serveur après l'instantané. Un retour (quantité négative) rend la boîte au lot.
 * @param {Array<{name: string, product_qty: number}>} lots
 * @param {Object<string, number>} vendus quantité vendue par nom de lot
 * @returns {Array} copies des lots, quantités jamais négatives
 */
export function deduireVentes(lots, vendus) {
    return lots.map((lot) => ({
        ...lot,
        product_qty: Math.max((lot.product_qty || 0) - (vendus[lot.name] || 0), 0),
    }));
}

/**
 * Reprise d'une ordonnance déjà saisie dans la vente (lot 37, D159) : faut-il un nouvel accord du pharmacien ?
 * Oui pour un stupéfiant (ajouté, ou déjà sur cette ordonnance), ou si l'ordonnance porte déjà « seuil »
 * médicaments ou plus (0 : pas de limite).
 * @param {{stupefiant: boolean, stupefiantDejaSurOrdonnance: boolean, lignesSurOrdonnance: number, seuil: number}} r
 * @returns {string|null} « stupefiant », « seuil » ou null
 */
export function accordPourReprise({ stupefiant, stupefiantDejaSurOrdonnance, lignesSurOrdonnance, seuil }) {
    if (stupefiant || stupefiantDejaSurOrdonnance) {
        return "stupefiant";
    }
    if (seuil > 0 && lignesSurOrdonnance >= seuil) {
        return "seuil";
    }
    return null;
}

/** Clé d'une ordonnance : n°, prescripteur et date, casse et espaces près (comme le registre). */
export function cleOrdonnance(delivrance) {
    const normal = (texte) => String(texte || "").split(/\s+/).filter(Boolean).join(" ").toLowerCase();
    const date = delivrance.date_ordonnance;
    const jour = date?.toISODate ? date.toISODate() : String(date || "").slice(0, 10);
    return [normal(delivrance.numero_ordonnance), normal(delivrance.prescripteur_nom), jour].join("|");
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

/**
 * Ce que le pharmacien approuve (signé par le jeton du serveur) : « plus grande remise|montant rendu hors
 * taxes », même calcul que le serveur (pos_order.py, _chantrea_au_dela_de_l_accord).
 * @param {Array<{qty: number, discount: number, price_unit: number}>} lignes
 */
export function plafondAccord(lignes) {
    const remise = Math.max(0, ...lignes.filter((l) => l.qty > 0).map((l) => l.discount || 0));
    const retour = lignes
        .filter((l) => l.qty < 0)
        .reduce((total, l) => total + Math.abs(l.qty) * (l.price_unit || 0) * (1 - (l.discount || 0) / 100), 0);
    return `${remise.toFixed(2)}|${retour.toFixed(2)}`;
}

/** L'accord donné (plafond) couvre-t-il encore la vente ? Sinon, la caisse le redemande. */
export function accordCouvre(plafond, lignes) {
    const [remise, retour] = (plafond || "").split("|").map(Number);
    if (!plafond || Number.isNaN(remise) || Number.isNaN(retour)) {
        return false;
    }
    const [remiseVente, retourVente] = plafondAccord(lignes).split("|").map(Number);
    return remiseVente <= remise + 0.001 && retourVente <= retour + 0.01;
}

// ---------------------------------------------------------------------------
// Posologie (D63) : phrases fixes en khmer et en anglais, jamais traduites automatiquement.
// Le khmer de ces phrases est à faire relire avec docs/RELECTURE_KM.md.
// ---------------------------------------------------------------------------
export const UNITES_PRISE = {
    tablet: { en: ["tablet", "tablets"], km: "គ្រាប់" },
    capsule: { en: ["capsule", "capsules"], km: "គ្រាប់" },
    ml: { en: ["ml", "ml"], km: "ml" },
    sachet: { en: ["sachet", "sachets"], km: "កញ្ចប់" },
    drop: { en: ["drop", "drops"], km: "ដំណក់" },
    puff: { en: ["puff", "puffs"], km: "បាញ់" },
    application: { en: ["application", "applications"], km: "ដងលាប" },
    suppository: { en: ["suppository", "suppositories"], km: "គ្រាប់រុញ" },
};
export const MOMENTS = [
    ["matin", { en: "morning", km: "ព្រឹក" }],
    ["midi", { en: "noon", km: "ថ្ងៃត្រង់" }],
    ["soir", { en: "evening", km: "ល្ងាច" }],
    ["coucher", { en: "bedtime", km: "មុនចូលគេង" }],
];
export const REPAS = {
    avant: { en: "before meals", km: "មុនបាយ" },
    pendant: { en: "with meals", km: "ពេលបាយ" },
    apres: { en: "after meals", km: "ក្រោយបាយ" },
};
const CHIFFRES_KHMERS = "០១២៣៤៥៦៧៨៩";

/** Chiffres arabes → khmers (le reste du texte est gardé). */
export function enChiffresKhmers(texte) {
    return String(texte).replace(/[0-9]/g, (chiffre) => CHIFFRES_KHMERS[Number(chiffre)]);
}

/** Quantité lisible : demis en « ½ » (½, 1½), sinon le nombre tel quel. */
export function quantiteLisible(quantite) {
    const entier = Math.floor(quantite);
    const reste = Math.round((quantite - entier) * 100) / 100;
    if (reste === 0.5) {
        return entier ? `${entier}½` : "½";
    }
    return String(Math.round(quantite * 100) / 100);
}

/** Posologie d'un enregistrement (fiche produit ou ligne de vente) : champs chantrea_poso_*. */
export function posologieDe(enregistrement) {
    const champ = (nom) => enregistrement?.[`chantrea_poso_${nom}`];
    return {
        quantite: champ("quantite") || 0,
        unite: champ("unite") || "",
        matin: Boolean(champ("matin")),
        midi: Boolean(champ("midi")),
        soir: Boolean(champ("soir")),
        coucher: Boolean(champ("coucher")),
        repas: champ("repas") || "",
        duree: champ("duree") || 0,
        note: champ("note") || "",
    };
}

export function posologieVide(poso) {
    return !(poso.quantite || poso.unite || poso.repas || poso.duree || poso.note || MOMENTS.some(([cle]) => poso[cle]));
}

/** Phrase de posologie en « en » ou « km », parties séparées par « · » ; vide si rien n'est saisi. */
export function phrasePosologie(poso, langue) {
    if (posologieVide(poso)) {
        return "";
    }
    const km = langue === "km";
    const parties = [];
    if (poso.quantite) {
        const quantite = quantiteLisible(poso.quantite);
        const unite = UNITES_PRISE[poso.unite];
        if (km) {
            parties.push(enChiffresKhmers(`ម្តង ${quantite}${unite ? " " + unite.km : ""}`));
        } else {
            const mot = unite ? " " + unite.en[poso.quantite > 1 ? 1 : 0] : "";
            parties.push(`${quantite}${mot} each time`);
        }
    }
    const moments = MOMENTS.filter(([cle]) => poso[cle]).map(([, mots]) => (km ? mots.km : mots.en));
    if (moments.length) {
        const fois = moments.length;
        parties.push(
            km
                ? enChiffresKhmers(`${moments.join(" ")} (ថ្ងៃមួយ ${fois} ដង)`)
                : `${moments.join(", ")} (${fois} time${fois > 1 ? "s" : ""} a day)`
        );
    }
    if (REPAS[poso.repas]) {
        parties.push(km ? REPAS[poso.repas].km : REPAS[poso.repas].en);
    }
    if (poso.duree) {
        parties.push(
            km ? enChiffresKhmers(`រយៈពេល ${poso.duree} ថ្ងៃ`) : `for ${poso.duree} day${poso.duree > 1 ? "s" : ""}`
        );
    }
    if (poso.note) {
        parties.push(poso.note);
    }
    return parties.join(" · ");
}

/**
 * Étiquettes de délivrance (D64) : une par ligne de médicament.
 * @param {Array<{produit: string, dci?: string, dosage?: string, quantite: number, lot?: string,
 *                peremption?: string, poso: object}>} lignes
 * @param {{pharmacieKm?: string, pharmacieEn: string, patient?: string, date: string, pharmacien?: string}} contexte
 */
export function etiquettesDeLignes(lignes, contexte) {
    return lignes
        .filter((ligne) => ligne.quantite > 0)
        .map((ligne) => ({
            ...contexte,
            produit: ligne.produit,
            generique: [ligne.dci, ligne.dosage].filter(Boolean).join(" "),
            quantite: ligne.quantite,
            lot: ligne.lot || "",
            peremption: ligne.peremption || "",
            km: phrasePosologie(ligne.poso, "km"),
            en: phrasePosologie(ligne.poso, "en"),
            moments: Object.fromEntries(MOMENTS.map(([cle]) => [cle, Boolean(ligne.poso[cle])])),
            repas: ligne.poso.repas || "",
        }));
}

// ---------------------------------------------------------------------------
// Contre-indications et interactions (D66). Aucune donnée clinique ici : la liste des interactions est
// tenue par les pharmaciens (chantrea.interaction), chargée par la caisse.
// ---------------------------------------------------------------------------
/** Ce qu'il faut vérifier avant de vendre ce médicament : phrases en anglais (vides si rien). */
export function contreIndications(modele) {
    const textes = [];
    if (modele?.chantrea_age_min) {
        textes.push(`not for children under ${modele.chantrea_age_min} years`);
    }
    const niveau = { deconseille: "not recommended", contre_indique: "contraindicated" };
    if (niveau[modele?.chantrea_grossesse]) {
        textes.push(`${niveau[modele.chantrea_grossesse]} in pregnancy`);
    }
    if (niveau[modele?.chantrea_allaitement]) {
        textes.push(`${niveau[modele.chantrea_allaitement]} when breastfeeding`);
    }
    return textes;
}

/** Un côté d'interaction ({dci, classe}) correspond-il à ces clés ({dci, classes}) ? */
function coteCorrespond(dci, classe, cles) {
    if (!cles) {
        return false;
    }
    if (dci && (cles.dci || "") === dci.trim().toLowerCase()) {
        return true;
    }
    return Boolean(classe && (cles.classes || []).includes(classe));
}

/**
 * Interactions entre un médicament et d'autres (vente en cours, médicaments récents du patient).
 * @param {{nom: string, cles: {dci: string, classes: number[]}}} nouveau
 * @param {Array<{nom: string, cles: object, source: string}>} autres
 * @param {Array<{a_dci, a_classe, b_dci, b_classe, gravite, conseil_en, conseil_km}>} interactions
 * @returns {Array<{interaction: object, autre: object}>}
 */
export function interactionsTrouvees(nouveau, autres, interactions) {
    const trouvees = [];
    for (const interaction of interactions) {
        const aNouveau = coteCorrespond(interaction.a_dci, interaction.a_classe, nouveau.cles);
        const bNouveau = coteCorrespond(interaction.b_dci, interaction.b_classe, nouveau.cles);
        for (const autre of autres) {
            const croise =
                (aNouveau && coteCorrespond(interaction.b_dci, interaction.b_classe, autre.cles)) ||
                (bNouveau && coteCorrespond(interaction.a_dci, interaction.a_classe, autre.cles));
            if (croise) {
                trouvees.push({ interaction, autre });
            }
        }
    }
    return trouvees;
}

// ---------------------------------------------------------------------------
// Âge, grossesse et allaitement du patient (lot 34, D151) ; clés des contrôles confirmés (D149).
// ---------------------------------------------------------------------------
const NIVEAUX_CI = { deconseille: "not recommended", contre_indique: "contraindicated" };

/**
 * Contre-indications d'un médicament pour ce patient.
 * @param {object} modele médicament (chantrea_age_min, chantrea_grossesse, chantrea_allaitement)
 * @param {{age: number|null, enceinte: boolean|null, allaite: boolean|null}} sante null : inconnu
 * @returns {{alertes: Array<{cle: string, niveau: string, texte: string}>, manque: string[]}}
 *   « manque » : ce qu'il faut demander (age, grossesse, allaitement).
 */
export function contreIndicationsPatient(modele, sante) {
    const resultat = { alertes: [], manque: [] };
    const patient = sante || {};
    const ageMin = modele?.chantrea_age_min;
    if (ageMin) {
        if (patient.age === null || patient.age === undefined) {
            resultat.manque.push("age");
        } else if (patient.age < ageMin) {
            resultat.alertes.push({
                cle: "age",
                niveau: "contre_indique",
                texte: `not for children under ${ageMin} years (patient: ${patient.age} years)`,
            });
        }
    }
    for (const [cle, champ, etat, phrase] of [
        ["grossesse", "chantrea_grossesse", "enceinte", "in pregnancy"],
        ["allaitement", "chantrea_allaitement", "allaite", "when breastfeeding"],
    ]) {
        const niveau = modele?.[champ];
        if (!NIVEAUX_CI[niveau]) {
            continue;
        }
        if (patient[etat] === null || patient[etat] === undefined) {
            resultat.manque.push(cle);
        } else if (patient[etat]) {
            resultat.alertes.push({ cle, niveau, texte: `${NIVEAUX_CI[niveau]} ${phrase} (patient)` });
        }
    }
    return resultat;
}

/** Âge en années révolues à une date (AAAA-MM-JJ), null si la date manque ou n'est pas lisible. */
export function ageAu(naissance, aujourdhui) {
    const n = /^(\d{4})-(\d{2})-(\d{2})$/.exec(naissance || "");
    const a = /^(\d{4})-(\d{2})-(\d{2})$/.exec(aujourdhui || "");
    if (!n || !a) {
        return null;
    }
    let age = Number(a[1]) - Number(n[1]);
    if (Number(a[2]) < Number(n[2]) || (a[2] === n[2] && Number(a[3]) < Number(n[3]))) {
        age -= 1;
    }
    return age;
}

/** Clé d'une interaction confirmée avec un médicament de l'historique du patient (vérifiée par le serveur). */
export function cleInteraction(interactionId, medicamentId) {
    return `i${interactionId}:${medicamentId}`;
}

/** Clés confirmées d'une ligne (texte « a,b,c ») plus les nouvelles, sans doublon. */
export function ajouterCles(texte, nouvelles) {
    const cles = new Set((texte || "").split(",").filter(Boolean));
    for (const cle of nouvelles) {
        if (cle) {
            cles.add(cle);
        }
    }
    return [...cles].join(",");
}

/** Médicaments approuvés malgré une contre-indication : les anciens plus les nouveaux, triés (« 3|12 »). */
export function produitsApprouves(texte, nouveaux) {
    const ids = new Set((texte || "").split("|").filter(Boolean).map(Number));
    for (const id of nouveaux) {
        ids.add(Number(id));
    }
    return [...ids].sort((a, b) => a - b).join("|");
}
