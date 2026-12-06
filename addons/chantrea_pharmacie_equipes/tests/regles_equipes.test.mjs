// Pharmacien présent (D104) : node --test addons/chantrea_pharmacie_equipes/tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte (Node de l'image Odoo).
const source = readFileSync(new URL("../static/src/js/regles_equipes.js", import.meta.url), "utf8");
const { accordSansPharmacienRequis } = await import("data:text/javascript," + encodeURIComponent(source));

const medicament = (delivrance) => ({ chantrea_medicament: true, chantrea_delivrance: delivrance });

test("sans pharmacien pointé : accord exigé pour conseil, ordonnance, stupéfiant", () => {
    for (const delivrance of ["conseil", "ordonnance", "stupefiant"]) {
        assert.equal(accordSansPharmacienRequis(medicament(delivrance), [], false), true, delivrance);
    }
    assert.equal(accordSansPharmacienRequis(medicament("ordonnance"), undefined, false), true, "liste jamais reçue");
});

test("vente libre, produit hors médicament, pharmacien pointé ou accord déjà donné : rien à demander", () => {
    assert.equal(accordSansPharmacienRequis(medicament("libre"), [], false), false);
    assert.equal(accordSansPharmacienRequis({ chantrea_delivrance: "ordonnance" }, [], false), false);
    assert.equal(accordSansPharmacienRequis(medicament("ordonnance"), [7], false), false);
    assert.equal(accordSansPharmacienRequis(medicament("stupefiant"), [], true), false);
    assert.equal(accordSansPharmacienRequis(undefined, [], false), false);
});
