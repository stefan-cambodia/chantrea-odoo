// Tests des calculs du tableau de bord, lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte.
const source = readFileSync(new URL("../static/src/tableau/calculs.js", import.meta.url), "utf8");
const { evolution, tendance, texteEvolution } = await import(
    "data:text/javascript," + encodeURIComponent(source)
);

test("évolution en pourcentage, en points pour un taux, rien sans référence", () => {
    assert.deepEqual(evolution(110, 100, "monetaire"), { ecart: 10, unite: "%" });
    assert.deepEqual(evolution(-50, -100, "monetaire"), { ecart: 50, unite: "%" }, "écart négatif qui se réduit");
    assert.deepEqual(evolution(31.25, 30, "pourcent"), { ecart: 1.3, unite: "pt" });
    assert.equal(evolution(10, 0, "monetaire"), null);
    assert.equal(evolution(10, null, "nombre"), null, "année : pas de période précédente");
});

test("couleur selon le sens de l'indicateur", () => {
    assert.equal(tendance({ ecart: 5 }, 1), "bon");
    assert.equal(tendance({ ecart: 5 }, -1), "mauvais", "pertes en hausse");
    assert.equal(tendance({ ecart: -5 }, -1), "bon");
    assert.equal(tendance({ ecart: 5 }, 0), "neutre");
    assert.equal(tendance({ ecart: 0 }, 1), "neutre");
    assert.equal(tendance(null, 1), "neutre");
});

test("textes des évolutions", () => {
    assert.equal(texteEvolution({ ecart: 12, unite: "%" }), "+12 %");
    assert.equal(texteEvolution({ ecart: -3, unite: "%" }), "-3 %");
    assert.equal(texteEvolution({ ecart: 1.5, unite: "pt" }, "fr-FR"), "+1,5 pt");
    assert.equal(texteEvolution({ ecart: 0, unite: "%" }), "0 %");
    assert.equal(texteEvolution(null), "–");
    assert.equal(texteEvolution({ ecart: 1.5, unite: "pt" }, "xx-XX"), "+1.5\u00a0pt", "langue inconnue : anglais");
});
