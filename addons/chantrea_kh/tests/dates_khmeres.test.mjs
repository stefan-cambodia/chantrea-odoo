// Tests des dates khmères des navigateurs sans données khmères (static/src/js/dates_khmeres.js), lancés par
// scripts/tests.sh avec le Node de l'image Odoo.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(new URL("../static/src/js/dates_khmeres.js", import.meta.url), "utf8");
const { MOIS, JOURS, envelopper, estKhmer, installer } =
    await import("data:text/javascript," + encodeURIComponent(source));

const Format = envelopper(Intl.DateTimeFormat, "en-US");
const DATE = new Date(Date.UTC(2026, 11, 6, 6, 5)); // dimanche 6 décembre 2026, 6 h 05 UTC
const UTC = { timeZone: "UTC" };

test("mois identiques à ceux des documents imprimés (outils_km.py)", () => {
    const python = readFileSync(new URL("../outils_km.py", import.meta.url), "utf8");
    const bloc = python.match(/MOIS = \(([^)]*)\)/)[1];
    assert.deepEqual([...bloc.matchAll(/"([^"]+)"/g)].map((m) => m[1]), MOIS.long);
    assert.equal(JOURS.long.length, 7);
});

test("langue khmère reconnue", () => {
    for (const langue of ["km", "km-KH", "km_KH", "KM-kh", "km-KH-u-nu-latn"]) {
        assert.ok(estKhmer(langue), langue);
    }
    for (const langue of [undefined, "", "en-US", "kmr", "fr"]) {
        assert.ok(!estKhmer(langue), String(langue));
    }
});

test("mois et jours en khmer, jamais « M12 » ni l'anglais", () => {
    const f = (options) => new Format("km-KH", { ...UTC, ...options }).format(DATE);
    assert.equal(f({ month: "short", day: "numeric" }), "6 ធ្នូ");
    assert.equal(f({ year: "numeric", month: "short", day: "numeric" }), "6 ធ្នូ 2026");
    assert.equal(f({ dateStyle: "medium" }), "6 ធ្នូ 2026");
    assert.match(f({ dateStyle: "full" }), /^អាទិត្យ,? 6 ធ្នូ 2026$/); // virgule selon la version d'ICU
    assert.equal(f({ weekday: "short" }), "អាទិត្យ");
    assert.equal(f({ month: "narrow" }), "ធ");
    assert.equal(f({ month: "numeric", day: "numeric" }), "06/12"); // chiffres : rien à traduire
    for (let mois = 0; mois < 12; mois++) {
        const date = new Date(Date.UTC(2026, mois, 15));
        const texte = new Format("km", { ...UTC, month: "long" }).format(date);
        assert.equal(texte, MOIS.long[mois]);
    }
});

test("mois du fuseau demandé (minuit à Phnom Penh, encore la veille en UTC)", () => {
    const veille = new Date(Date.UTC(2026, 10, 30, 18)); // 1er décembre 1 h à Phnom Penh
    const f = new Format("km", { timeZone: "Asia/Phnom_Penh", month: "long", day: "numeric" });
    assert.equal(f.format(veille), "1 ធ្នូ");
});

test("heure sur 12 heures avec AM/PM, sauf si l'heure est demandée sur 24 heures", () => {
    const heure = new Format("km", { ...UTC, hour: "numeric", minute: "2-digit" }).format(DATE);
    assert.equal(heure.replace(/\s/g, " "), "6:05 AM"); // espace insécable selon la version d'ICU
    assert.equal(new Format("km", { ...UTC, hour: "2-digit", minute: "2-digit", hour12: false }).format(DATE), "06:05");
});

test("format lié, formatToParts, resolvedOptions et intervalles", () => {
    const dtf = new Format("km-KH", { ...UTC, month: "short", day: "numeric" });
    const format = dtf.format;
    assert.equal(format(DATE), "6 ធ្នូ");
    assert.equal(dtf.formatToParts(DATE).find((p) => p.type === "month").value, "ធ្នូ");
    assert.equal(dtf.resolvedOptions().locale, "km-KH");
    assert.equal(dtf.resolvedOptions().timeZone, "UTC");
    const fin = new Date(Date.UTC(2027, 0, 3));
    const intervalle = new Format("km", { ...UTC, month: "short", day: "numeric", year: "numeric" }).formatRange(DATE, fin);
    assert.equal(intervalle.replace(/\s/g, " "), "6 ធ្នូ 2026 – 3 មករា 2027"); // espaces fines selon la version d'ICU
});

test("autres langues : format du navigateur inchangé", () => {
    const options = { ...UTC, month: "short", day: "numeric" };
    assert.equal(new Format("en-US", options).format(DATE), new Intl.DateTimeFormat("en-US", options).format(DATE));
    assert.ok(new Format("fr", options) instanceof Intl.DateTimeFormat);
    assert.equal(Format("en-US", options).format(DATE), "Dec 6");
});

test("langue du navigateur khmère sans langue donnée", () => {
    const ParDefaut = envelopper(Intl.DateTimeFormat, "km");
    assert.equal(new ParDefaut(undefined, { ...UTC, month: "long" }).format(DATE), "ធ្នូ");
    assert.equal(new ParDefaut(undefined, UTC).resolvedOptions().locale, "km");
});

test("installé seulement si le navigateur n'a pas le khmer", () => {
    assert.equal(installer({ DateTimeFormat: { supportedLocalesOf: () => ["km"] } }, { language: "km" }), false);
    const NOMS = ["toLocaleString", "toLocaleDateString", "toLocaleTimeString"];
    const avant = Object.fromEntries(NOMS.map((nom) => [nom, Date.prototype[nom]]));
    const original = avant.toLocaleDateString;
    const faux = { DateTimeFormat: Intl.DateTimeFormat };
    faux.DateTimeFormat = Object.assign(
        function (l, o) { return new Intl.DateTimeFormat(l, o); },
        { supportedLocalesOf: () => [] },
    );
    try {
        assert.equal(installer(faux, { language: "en-US" }), true);
        assert.equal(new faux.DateTimeFormat("km", { ...UTC, month: "long" }).format(DATE), "ធ្នូ");
        assert.equal(DATE.toLocaleDateString("km-KH", { ...UTC, day: "numeric", month: "short" }), "6 ធ្នូ");
        assert.equal(DATE.toLocaleDateString("km-KH", UTC), "06/12/2026");
        assert.equal(DATE.toLocaleDateString("en-US", UTC), original.call(DATE, "en-US", UTC));
    } finally {
        Object.assign(Date.prototype, avant);
    }
});
