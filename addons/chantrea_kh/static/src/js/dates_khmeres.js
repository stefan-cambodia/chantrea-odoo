/** @odoo-module */
/**
 * Dates en khmer quand le navigateur ne les connaît pas.
 *
 * Odoo écrit les dates avec Intl (luxon : listes « 6 Dec », jetons MMM, horloge de la caisse). Chrome sur
 * ordinateur n'embarque pas les données khmères (Intl.DateTimeFormat.supportedLocalesOf(["km"]) est vide) :
 * le mois sort alors « M12 » (forme générique) ou en anglais. Pour une langue khmère que le navigateur ne
 * connaît pas, Intl.DateTimeFormat est enveloppé : mise en forme jour-mois-année (en-GB), noms des mois et
 * des jours remplacés par les noms khmers (CLDR, ceux des documents imprimés : outils_km.py), AM/PM et
 * horloge sur 12 heures comme le khmer de CLDR. Sans effet dans les autres langues ni dans un navigateur
 * qui a les données khmères.
 */

export const MOIS = {
    long: ["មករា", "កុម្ភៈ", "មីនា", "មេសា", "ឧសភា", "មិថុនា", "កក្កដា", "សីហា", "កញ្ញា", "តុលា", "វិច្ឆិកា", "ធ្នូ"],
    narrow: ["ម", "ក", "ម", "ម", "ឧ", "ម", "ក", "ស", "ក", "ត", "វ", "ធ"],
};
MOIS.short = MOIS.long;
// Dimanche en premier (ordre de Date.getDay()).
export const JOURS = {
    long: ["អាទិត្យ", "ចន្ទ", "អង្គារ", "ពុធ", "ព្រហស្បតិ៍", "សុក្រ", "សៅរ៍"],
    short: ["អាទិត្យ", "ចន្ទ", "អង្គារ", "ពុធ", "ព្រហ", "សុក្រ", "សៅរ៍"],
    narrow: ["អ", "ច", "អ", "ព", "ព", "ស", "ស"],
};
const JOURS_EN = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
// Largeur du mois et du jour écrits par dateStyle (short : chiffres seulement).
const MOIS_DU_STYLE = { full: "long", long: "long", medium: "short" };
const JOUR_DU_STYLE = { full: "long" };

function premiereLangue(langues) {
    const langue = Array.isArray(langues) ? langues[0] : langues;
    return langue === undefined ? undefined : String(langue);
}

export function estKhmer(langue) {
    return Boolean(langue) && /^km(-|_|$)/i.test(langue);
}

/**
 * Renvoie une classe qui remplace Intl.DateTimeFormat : en khmer, mise en forme khmère ; sinon, l'originale.
 * `Origine` : le Intl.DateTimeFormat du navigateur. `langueParDefaut` : celle du navigateur (sans langue donnée).
 */
export function envelopper(Origine, langueParDefaut) {
    function DateTimeFormatKhmer(langues, options) {
        const langue = premiereLangue(langues) ?? langueParDefaut;
        if (!estKhmer(langue)) {
            return new Origine(langues, options);
        }
        if (!new.target) {
            return new DateTimeFormatKhmer(langues, options);
        }
        const choix = { ...(options || {}) };
        const avecHeure = choix.hour !== undefined || choix.timeStyle !== undefined;
        if (avecHeure && choix.hour12 === undefined && choix.hourCycle === undefined) {
            choix.hour12 = true; // khmer de CLDR : 6:00 AM
        }
        const interne = new Origine("en-GB", choix);
        const zone = interne.resolvedOptions().timeZone;
        const numeros = new Origine("en-US", { timeZone: zone, month: "numeric", weekday: "short" });
        const largeurMois = typeof choix.month === "string" ? choix.month : MOIS_DU_STYLE[choix.dateStyle];
        const largeurJour = choix.weekday ?? JOUR_DU_STYLE[choix.dateStyle];

        const traduire = (partie, date) => {
            if (partie.type === "month" && MOIS[largeurMois] && !/^\d+$/.test(partie.value)) {
                const mois = Number(numeros.formatToParts(date).find((p) => p.type === "month").value);
                return { ...partie, value: MOIS[largeurMois][mois - 1] };
            }
            if (partie.type === "weekday" && JOURS[largeurJour]) {
                const jour = JOURS_EN.indexOf(numeros.formatToParts(date).find((p) => p.type === "weekday").value);
                return { ...partie, value: JOURS[largeurJour][jour] };
            }
            if (partie.type === "dayPeriod" && /^[ap]\.?m\.?$/i.test(partie.value)) {
                return { ...partie, value: partie.value.replace(/\./g, "").toUpperCase() };
            }
            return partie;
        };
        const enDate = (valeur) => (valeur === undefined ? new Date() : new Date(valeur));

        this.formatToParts = (valeur) => {
            const date = enDate(valeur);
            return interne.formatToParts(date).map((partie) => traduire(partie, date));
        };
        // Lié comme celui du navigateur (« const f = dtf.format; f(date) »).
        this.format = (valeur) => this.formatToParts(valeur).map((partie) => partie.value).join("");
        this.formatRangeToParts = (debut, fin) => {
            const [a, b] = [enDate(debut), enDate(fin)];
            return interne.formatRangeToParts(a, b).map((partie) =>
                traduire(partie, partie.source === "endRange" ? b : a)
            );
        };
        this.formatRange = (debut, fin) =>
            this.formatRangeToParts(debut, fin).map((partie) => partie.value).join("");
        this.resolvedOptions = () => ({ ...interne.resolvedOptions(), locale: langue.replace("_", "-") });
    }
    DateTimeFormatKhmer.supportedLocalesOf = (langues, options) => {
        const liste = Array.isArray(langues) ? langues : langues === undefined ? [] : [langues];
        const connues = Origine.supportedLocalesOf(liste.filter((l) => !estKhmer(l)), options);
        return liste.filter((l) => estKhmer(l) || connues.includes(l));
    };
    return DateTimeFormatKhmer;
}

/** Méthodes toLocale…String de Date dans une langue khmère, par le format enveloppé (mêmes valeurs par défaut). */
function installerDate(Format) {
    const origines = {
        toLocaleString: [Date.prototype.toLocaleString, "any", "all"],
        toLocaleDateString: [Date.prototype.toLocaleDateString, "date", "date"],
        toLocaleTimeString: [Date.prototype.toLocaleTimeString, "time", "time"],
    };
    const CHAMPS = { date: ["weekday", "year", "month", "day"], time: ["dayPeriod", "hour", "minute", "second"] };
    for (const [nom, [origine, requis, defaut]] of Object.entries(origines)) {
        Date.prototype[nom] = function (langues, options) {
            if (!estKhmer(premiereLangue(langues)) || Number.isNaN(this.getTime())) {
                return origine.call(this, langues, options);
            }
            const choix = { ...(options || {}) };
            const present = (champs) => champs.some((c) => choix[c] !== undefined);
            const aucun = !present(CHAMPS.date) && !present(CHAMPS.time) && !choix.dateStyle && !choix.timeStyle;
            if (aucun || (requis === "date" && !present(CHAMPS.date) && !choix.dateStyle) ||
                (requis === "time" && !present(CHAMPS.time) && !choix.timeStyle)) {
                if (defaut !== "time") {
                    Object.assign(choix, { year: "numeric", month: "numeric", day: "numeric" });
                }
                if (defaut !== "date") {
                    Object.assign(choix, { hour: "numeric", minute: "2-digit", second: "2-digit" });
                }
            }
            return new Format(langues, choix).format(this);
        };
    }
}

export function installer(intl = globalThis.Intl, navigateur = globalThis.navigator) {
    if (intl.DateTimeFormat.supportedLocalesOf(["km"]).length) {
        return false; // le navigateur connaît le khmer
    }
    const Format = envelopper(intl.DateTimeFormat, navigateur?.language);
    intl.DateTimeFormat = Format;
    installerDate(Format);
    return true;
}

if (globalThis.window && globalThis.Intl) {
    installer();
}
