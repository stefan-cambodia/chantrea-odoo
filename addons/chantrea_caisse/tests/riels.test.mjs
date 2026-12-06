// Tests des calculs en riels de la caisse, lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// riels.js est un module ES servi par Odoo ; Node 18 (image Odoo) ne le lit pas comme tel
// depuis un fichier .js : on le charge par son texte.
const source = readFileSync(new URL("../static/src/js/riels.js", import.meta.url), "utf8");
const { arrondirRiels, aPayerEnRiels, valeurEnDollars, montantRecu, renduMonnaie, ecartsDuTiroir, valeurDuTiroir } = await import(
    "data:text/javascript," + encodeURIComponent(source)
);

test("arrondi au billet de 100 riels", () => {
    assert.equal(arrondirRiels(50787.5, 100, "haut"), 50800);
    assert.equal(arrondirRiels(50800, 100, "haut"), 50800);
    assert.equal(arrondirRiels(50801, 100, "haut"), 50900);
    assert.equal(arrondirRiels(3049, 100), 3000);
    assert.equal(arrondirRiels(3050, 100), 3100);
    // Imprécision des nombres à virgule : 0.1 * 3 * 1000 vaut 300.00000000000006.
    assert.equal(arrondirRiels(0.1 * 3 * 1000, 100, "haut"), 300);
});

test("total à payer en riels, arrondi au billet supérieur", () => {
    assert.equal(aPayerEnRiels(12.5, 4000), 50000);
    assert.equal(aPayerEnRiels(12.5, 4063), 50800); // 50 787,5
    assert.equal(aPayerEnRiels(0, 4063), 0);
    assert.equal(aPayerEnRiels(12.5, 0), 0, "sans taux, rien n'est inventé");
});

test("riels remis convertis en dollars", () => {
    assert.equal(valeurEnDollars(50000, 4000), 12.5);
    assert.equal(valeurEnDollars(50800, 4063), 12.5); // 12,5031 → 12,50
    assert.equal(montantRecu(10, 10000, 4000), 12.5);
    assert.equal(montantRecu(0, 0, 4000), 0);
});

test("monnaie rendue : dollars entiers + centimes en riels", () => {
    assert.deepEqual(renduMonnaie(1.75, 4000), { usd: 1, khr: 3000 });
    assert.deepEqual(renduMonnaie(1.75, 4063), { usd: 1, khr: 3000 }); // 3 047 → 3 000
    assert.deepEqual(renduMonnaie(2, 4063), { usd: 2, khr: 0 });
    assert.deepEqual(renduMonnaie(0.01, 4063), { usd: 0, khr: 0 }); // 41 riels : rien à rendre
    assert.deepEqual(renduMonnaie(1.9999999, 4000), { usd: 2, khr: 0 });
});

test("monnaie rendue tout en riels ou tout en dollars", () => {
    assert.deepEqual(renduMonnaie(1.75, 4000, 100, "riels"), { usd: 0, khr: 7000 });
    assert.deepEqual(renduMonnaie(1.75, 4063, 100, "riels"), { usd: 0, khr: 7100 }); // 7 110
    assert.deepEqual(renduMonnaie(1.75, 4063, 100, "dollars"), { usd: 1.75, khr: 0 });
    assert.deepEqual(renduMonnaie(0, 4063), { usd: 0, khr: 0 });
});

test("arrondi de 500 riels si la caisse le demande", () => {
    assert.deepEqual(renduMonnaie(1.75, 4000, 500), { usd: 1, khr: 3000 });
    assert.equal(aPayerEnRiels(1.1, 4000, 500), 4500);
});

test("écarts du tiroir en dollars, en riels et en valeur", () => {
    // Tout est là : aucun écart.
    assert.deepEqual(ecartsDuTiroir(48, 8200, 48, 8200, 4100), { usd: 0, khr: 0, valeur: 0 });
    // Il manque 1 $ et 4 100 ៛ : 2 $ en tout.
    assert.deepEqual(ecartsDuTiroir(47, 4100, 48, 8200, 4100), { usd: -1, khr: -4100, valeur: -2 });
    // Monnaie rendue en dollars au lieu de riels : les écarts se compensent presque.
    assert.deepEqual(ecartsDuTiroir(47, 12300, 48, 8200, 4100), { usd: -1, khr: 4100, valeur: 0 });
    // Sans taux, la valeur ne compte que les dollars.
    assert.deepEqual(ecartsDuTiroir(10, 500, 10, 0, 0), { usd: 0, khr: 500, valeur: 0 });
});

test("valeur du tiroir compté : les riels du fond gardent leur valeur d'ouverture", () => {
    // Fond 50 $ + 100 000 ៛ à 4 072 (74,56 $) ; session : 2,55 $ nets en tout, dont -8 000 ៛ (taux de session 4 000).
    // Attendu d'Odoo 77,11 $ : 60,55 $ et 92 000 ៛ dans le tiroir. Compté exact : 77,11 $, aucun écart.
    assert.equal(valeurDuTiroir(60.55, 92000, 60.55, 92000, 4000, 77.11), 77.11);
    // Il manque 4 000 ៛ : 1 $ de moins.
    assert.equal(valeurDuTiroir(60.55, 88000, 60.55, 92000, 4000, 77.11), 76.11);
});
