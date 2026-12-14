// Tests de la remise de déstockage à la caisse (lot 32), lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte (Node de l'image Odoo).
const source = readFileSync(new URL("../static/src/js/regles_destockage.js", import.meta.url), "utf8");
const { remiseDestockage, remiseLigne, remiseSoumiseAccord, destockageDuLot } = await import(
    "data:text/javascript," + encodeURIComponent(source)
);

test("remise jusqu'au prix réduit, jamais en dessous", () => {
    assert.equal(remiseDestockage(10, 8), 20);
    // 3,35 $ → 2,70 $ : 19,40 % (19,41 % ferait payer 2,6998 $)
    assert.equal(remiseDestockage(3.35, 2.7), 19.4);
    for (const [prix, reduit] of [[3.35, 2.7], [1.15, 0.6], [7.99, 4.0], [0.35, 0.25], [12.4, 6.2]]) {
        const remise = remiseDestockage(prix, reduit);
        assert.ok(prix * (1 - remise / 100) >= reduit - 1e-9, `${prix} → ${reduit} : ${remise}`);
        assert.ok(prix * (1 - remise / 100) < reduit + 0.01, `${prix} → ${reduit} : au centime près`);
    }
});

test("prix de la ligne déjà plus bas (client pro) ou données absentes : pas de remise", () => {
    assert.equal(remiseDestockage(2.5, 2.7), 0);
    assert.equal(remiseDestockage(2.7, 2.7), 0);
    assert.equal(remiseDestockage(0, 2), 0);
    assert.equal(remiseDestockage(undefined, 2), 0);
});

test("remise manuelle en plus gardée, remise baissée à la main rétablie", () => {
    assert.equal(remiseLigne(0, 0, 20), 20, "lot posé : remise d'office");
    assert.equal(remiseLigne(25, 20, 18), 23, "5 points en plus, gardés");
    assert.equal(remiseLigne(10, 20, 20), 20, "baissée à la main : rétablie");
    assert.equal(remiseLigne(20, 20, 0), 0, "lot changé pour un lot sans remise");
    assert.equal(remiseLigne(95, 20, 50), 100);
});

test("seule la remise en plus demande l'accord d'un pharmacien (D61)", () => {
    assert.equal(remiseSoumiseAccord(1, 20, 20), 0);
    assert.equal(remiseSoumiseAccord(1, 35, 20), 15);
    assert.equal(remiseSoumiseAccord(1, 15, 0), 15);
    assert.equal(remiseSoumiseAccord(-1, 20, 20), 20, "retour : remise entière");
});

test("remise du lot vendu, la plus forte s'il y en a deux", () => {
    const remises = [
        { produitId: 1, lot: "A", prixReduit: 3 },
        { produitId: 1, lot: "A", prixReduit: 2.5 },
        { produitId: 2, lot: "A", prixReduit: 1 },
    ];
    assert.equal(destockageDuLot(remises, 1, "A").prixReduit, 2.5);
    assert.equal(destockageDuLot(remises, 1, "B"), null);
    assert.equal(destockageDuLot(remises, 1, ""), null);
});
