// Tests de la règle hors ligne du tiers payant, lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(new URL("../static/src/js/regles_tiers.js", import.meta.url), "utf8");
const { partHorsLigne } = await import("data:text/javascript," + encodeURIComponent(source));

const produits = {
    1: { product_tmpl_id: { chantrea_medicament: true, chantrea_cles_allergie: { classes: [10, 11] } } },
    2: { product_tmpl_id: { chantrea_medicament: false } },
};
const produit = (id) => produits[id];

test("part du tiers hors ligne : médicaments, ordonnance, classes exclues, plafond de la vente", () => {
    const tiers = { taux: 80, plafond_vente: 0, ordonnance_requise: false, medicaments_seulement: true, classe_exclue_ids: [] };
    const lignes = [
        { product_id: 1, montant: 1.0, ordonnance: false },
        { product_id: 2, montant: 2.0, ordonnance: false },
    ];
    assert.deepEqual(partHorsLigne(tiers, lignes, produit), { montant: 0.8, base: 1.0 });
    assert.equal(partHorsLigne({ ...tiers, ordonnance_requise: true }, lignes, produit).montant, 0);
    assert.equal(partHorsLigne({ ...tiers, classe_exclue_ids: [10] }, lignes, produit).montant, 0, "classe parente exclue");
    assert.equal(partHorsLigne({ ...tiers, plafond_vente: 0.5 }, lignes, produit).montant, 0.5);
    assert.equal(partHorsLigne({ ...tiers, medicaments_seulement: false }, lignes, produit).montant, 2.4);
    assert.equal(partHorsLigne(undefined, lignes, produit).montant, 0);
});

// Lot 37 (D157) : plafond annuel hors ligne, reste caché chargé par la caisse.
const { plafondAnnuelHorsLigne } = await import("data:text/javascript," + encodeURIComponent(source));

test("plafond annuel hors ligne : reste diminué des ventes de la session", () => {
    assert.deepEqual(plafondAnnuelHorsLigne(5, null, 0), { montant: 5, atteint: false }, "pas de plafond");
    assert.deepEqual(plafondAnnuelHorsLigne(5, undefined, 0), { montant: 5, atteint: false }, "caisse ancienne");
    assert.deepEqual(plafondAnnuelHorsLigne(5, 20, 10), { montant: 5, atteint: false });
    assert.deepEqual(plafondAnnuelHorsLigne(5, 20, 17.5), { montant: 2.5, atteint: true });
    assert.deepEqual(plafondAnnuelHorsLigne(5, 20, 30), { montant: 0, atteint: true }, "jamais négatif");
});
