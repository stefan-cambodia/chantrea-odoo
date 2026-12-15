// Tests du crédit hors ligne d'un client pro (lot 37, D158), lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(new URL("../static/src/js/regles_credit.js", import.meta.url), "utf8");
const { motifsCreditHorsLigne } = await import("data:text/javascript," + encodeURIComponent(source));

const types = (motifs) => motifs.map((m) => m.type);

test("crédit hors ligne dans le disponible : sans accord", () => {
    assert.deepEqual(motifsCreditHorsLigne({ disponible: 100, retard: false }, 40, 50), []);
    assert.deepEqual(motifsCreditHorsLigne({ disponible: 100, retard: false }, 50, 50), [], "pile au plafond");
});

test("crédit hors ligne au-delà, en retard ou inconnu : accord du pharmacien", () => {
    assert.deepEqual(types(motifsCreditHorsLigne({ disponible: 100, retard: false }, 40, 70)), ["plafond"]);
    assert.deepEqual(types(motifsCreditHorsLigne({ disponible: -5, retard: false }, 1, 0)), ["plafond"], "déjà au-delà");
    assert.deepEqual(types(motifsCreditHorsLigne({ disponible: 100, retard: true }, 1, 0)), ["retard"]);
    assert.deepEqual(types(motifsCreditHorsLigne(null, 1, 0)), ["hors_ligne"], "caisse ancienne ou client inconnu");
});
