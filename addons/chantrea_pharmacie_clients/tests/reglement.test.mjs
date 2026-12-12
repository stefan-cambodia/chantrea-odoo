// Tests de la répartition d'un règlement de dette (lot 30, D134), lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(new URL("../static/src/js/regles_reglement.js", import.meta.url), "utf8");
const { repartirReglement, erreurReglement } = await import("data:text/javascript," + encodeURIComponent(source));

const dettes = [
    { id: 11, nom: "INV/1", reste: 1.0 },
    { id: 12, nom: "INV/2", reste: 0.5 },
    { id: 0, nom: "Not invoiced", reste: 0.25 },
];

test("plus anciennes d'abord, la dernière en partie", () => {
    assert.deepEqual(repartirReglement(dettes, 1.2), [
        { id: 11, nom: "INV/1", paye: 1.0, reste: 0 },
        { id: 12, nom: "INV/2", paye: 0.2, reste: 0.3 },
    ]);
    assert.equal(repartirReglement(dettes, 1.75).length, 3);
    assert.deepEqual(repartirReglement(dettes, 0), []);
});

test("arrondis au cent", () => {
    const parts = repartirReglement([{ id: 1, nom: "A", reste: 0.1 }, { id: 2, nom: "B", reste: 0.2 }], 0.3);
    assert.deepEqual(parts.map((p) => p.reste), [0, 0]);
});

test("choix refusés : rien, montant nul, acompte", () => {
    assert.equal(erreurReglement([], 1), "aucune");
    assert.equal(erreurReglement(dettes, 0), "montant");
    assert.equal(erreurReglement(dettes, -1), "montant");
    assert.equal(erreurReglement(dettes, 1.76), "trop");
    assert.equal(erreurReglement(dettes, 1.75), null);
});
