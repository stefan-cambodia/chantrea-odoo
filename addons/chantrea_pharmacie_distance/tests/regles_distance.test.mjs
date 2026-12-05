// Règle des ordonnances à distance (D98) : node --test addons/chantrea_pharmacie_distance/tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte (Node de l'image Odoo).
const source = readFileSync(new URL("../static/src/js/regles_distance.js", import.meta.url), "utf8");
const { refusDistance } = await import("data:text/javascript," + encodeURIComponent(source));

test("photo vérifiée : stupéfiants refusés, ordonnance à vérifier", () => {
    assert.equal(refusDistance("stupefiant", "photo", true), "stupefiant");
    assert.equal(refusDistance("ordonnance", "photo", false), "photo");
    assert.equal(refusDistance("ordonnance", "photo", true), null);
    assert.equal(refusDistance("libre", "photo", false), null);
});

test("aucune : ni ordonnance ni stupéfiant", () => {
    assert.equal(refusDistance("ordonnance", "aucune", true), "aucune");
    assert.equal(refusDistance("stupefiant", "aucune", true), "aucune");
    assert.equal(refusDistance("conseil", "aucune", false), null);
});

test("comme au comptoir : rien de plus", () => {
    assert.equal(refusDistance("stupefiant", "comptoir", false), null);
    assert.equal(refusDistance("ordonnance", "comptoir", false), null);
});
