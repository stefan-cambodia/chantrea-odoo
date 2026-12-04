// Tests des règles du crédit (D68), lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte (Node de l'image Odoo).
const source = readFileSync(new URL("../static/src/js/regles_credit.js", import.meta.url), "utf8");
const { motifsCredit } = await import("data:text/javascript," + encodeURIComponent(source));

test("crédit sous le plafond, sans retard : pas d'accord", () => {
    assert.deepEqual(motifsCredit({ plafond: 500, dette: 300, credit: 150, retard: 10, retardMax: 60 }), []);
});

test("plafond dépassé et facture en retard", () => {
    const motifs = motifsCredit({ plafond: 500, dette: 450, credit: 80, retard: 75, retardMax: 60 });
    assert.deepEqual(motifs.map((m) => m.type), ["plafond", "retard"]);
});

test("retard sans contrôle (0)", () => {
    assert.deepEqual(motifsCredit({ plafond: 500, dette: 0, credit: 10, retard: 400, retardMax: 0 }), []);
});
