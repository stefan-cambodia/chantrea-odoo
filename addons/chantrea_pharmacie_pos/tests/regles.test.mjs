// Tests des règles de la caisse de pharmacie, lancés par scripts/tests.sh (Node de l'image Odoo).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// Module ES servi par Odoo : chargé par son texte (Node de l'image Odoo).
const source = readFileSync(new URL("../static/src/js/regles.js", import.meta.url), "utf8");
const { enMillis, estPerime, lotsDisponibles, repartirSurLots, controleVisa, exigenceOrdonnance, erreursDelivrance, allergiesConcernees, besoinAccord, plafondAccord, accordCouvre, phrasePosologie, posologieDe, quantiteLisible, enChiffresKhmers, etiquettesDeLignes, contreIndications, interactionsTrouvees, contreIndicationsPatient, ageAu, cleInteraction, ajouterCles, produitsApprouves } = await import(
    "data:text/javascript," + encodeURIComponent(source)
);

const maintenant = Date.parse("2026-11-30T12:00:00Z");

test("dates du serveur, de la caisse (luxon) ou absentes", () => {
    assert.equal(enMillis("2026-11-30 12:00:00"), maintenant);
    assert.equal(enMillis({ toMillis: () => 42 }), 42);
    assert.equal(enMillis(false), null);
    assert.ok(estPerime("2026-11-30 11:59:59", maintenant));
    assert.ok(!estPerime("2026-11-30 12:00:01", maintenant));
    assert.ok(!estPerime(false, maintenant), "sans date de péremption : vendable");
});

test("FEFO : le premier à périmer d'abord, jamais un lot périmé ni épuisé", () => {
    const lots = [
        { name: "B", expiration_date: "2027-06-01 00:00:00", product_qty: 10 },
        { name: "PERIME", expiration_date: "2026-11-20 00:00:00", product_qty: 50 },
        { name: "A", expiration_date: "2026-12-20 00:00:00", product_qty: 5 },
        { name: "SANS-DATE", expiration_date: false, product_qty: 3 },
    ];
    assert.deepEqual(lotsDisponibles(lots, {}, maintenant).map((l) => l.name), ["A", "B", "SANS-DATE"]);
    // Les 5 unités du lot A sont déjà dans une commande en cours : on passe au lot B.
    assert.deepEqual(lotsDisponibles(lots, { A: 5 }, maintenant).map((l) => l.name), ["B", "SANS-DATE"]);
    // Lot A rappelé (D54) : jamais proposé, même avec du stock.
    lots[2].chantrea_rappele = true;
    assert.deepEqual(lotsDisponibles(lots, {}, maintenant).map((l) => l.name), ["B", "SANS-DATE"]);
});

test("contrôle du visa selon le réglage", () => {
    assert.equal(controleVisa("valide", "blocage"), null);
    assert.equal(controleVisa("expire", "aucun"), null);
    assert.equal(controleVisa("absent", "avertissement"), "avertissement");
    assert.equal(controleVisa("expire", "blocage"), "blocage");
    assert.equal(controleVisa(false, "blocage"), null, "pas un médicament");
});

test("ordonnance obligatoire, facultative ou non demandée selon les réglages", () => {
    // Par défaut au Cambodge : ordonnance facultative, stupéfiants toujours sur ordonnance.
    assert.equal(exigenceOrdonnance("ordonnance", "facultative", true), "facultative");
    assert.equal(exigenceOrdonnance("stupefiant", "facultative", true), "obligatoire");
    assert.equal(exigenceOrdonnance("ordonnance", "obligatoire", true), "obligatoire");
    assert.equal(exigenceOrdonnance("ordonnance", "aucune", true), null);
    assert.equal(exigenceOrdonnance("stupefiant", "aucune", true), "obligatoire");
    assert.equal(exigenceOrdonnance("stupefiant", "aucune", false), null);
    assert.equal(exigenceOrdonnance("stupefiant", "facultative", false), "facultative");
    assert.equal(exigenceOrdonnance("conseil", "obligatoire", true), null);
    assert.equal(exigenceOrdonnance("libre", "obligatoire", true), null);
});

test("ordonnance complète, dérogation motivée, jamais de dérogation pour un stupéfiant", () => {
    const ordonnance = { type: "ordonnance", patient_nom: "Sok", prescripteur_nom: "Dr Chan",
                         date_ordonnance: "2026-11-29", numero_ordonnance: "RX-1" };
    assert.deepEqual(erreursDelivrance(ordonnance, "ordonnance"), []);
    assert.deepEqual(erreursDelivrance({ ...ordonnance, numero_ordonnance: " " }, "ordonnance"), ["numero"]);
    const derogation = { type: "derogation", patient_nom: "Sok", motif_derogation: "Renewal, regular patient" };
    assert.deepEqual(erreursDelivrance(derogation, "ordonnance"), []);
    assert.deepEqual(erreursDelivrance({ ...derogation, motif_derogation: "" }, "ordonnance"), ["motif"]);
    assert.deepEqual(erreursDelivrance(derogation, "stupefiant"), ["stupefiant"]);
    assert.deepEqual(erreursDelivrance({ ...ordonnance, patient_nom: "" }, "stupefiant"), ["patient"]);
});

test("allergies du patient : classe (ou classe parente) et nom générique", () => {
    const allergies = { classes: [{ id: 7, nom: "J01 Antibacterials" }], dci: ["mefloquine", "aspirin"] };
    // Amoxicilline : classe J01C, sous-classe de J01 (7).
    assert.deepEqual(allergiesConcernees({ classes: [12, 7, 3], dci: "amoxicillin" }, allergies), ["J01 Antibacterials"]);
    assert.deepEqual(allergiesConcernees({ classes: [40], dci: "artesunate + mefloquine" }, allergies), ["mefloquine"]);
    assert.deepEqual(allergiesConcernees({ classes: [40], dci: "paracetamol" }, allergies), []);
    assert.deepEqual(allergiesConcernees(false, allergies), []);
    assert.deepEqual(allergiesConcernees({ classes: [7], dci: "" }, false), [], "patient sans allergie connue");
});

test("fin de lot : la ligne passe sur les lots suivants (FEFO), jamais bloquée", () => {
    const lots = [
        { name: "A", disponible: 5 },
        { name: "B", disponible: 10 },
        { name: "C", disponible: 100 },
    ];
    assert.deepEqual(repartirSurLots(4, "A", lots), [{ lot: "A", quantite: 4 }], "assez dans le lot");
    assert.deepEqual(repartirSurLots(12, "A", lots), [
        { lot: "A", quantite: 5 },
        { lot: "B", quantite: 7 },
    ]);
    assert.deepEqual(
        repartirSurLots(20, "C", lots),
        [{ lot: "C", quantite: 20 }],
        "lot choisi à la main qui suffit : gardé, même s'il périme plus tard"
    );
    assert.deepEqual(repartirSurLots(8, "ÉPUISÉ", lots), [{ lot: "A", quantite: 5 }, { lot: "B", quantite: 3 }],
        "lot de la ligne vidé entre-temps : il disparaît");
    assert.deepEqual(repartirSurLots(130, "A", lots), [
        { lot: "A", quantite: 20 },
        { lot: "B", quantite: 10 },
        { lot: "C", quantite: 100 },
    ], "au-delà de tout le stock : le surplus reste sur le lot de la ligne");
    assert.deepEqual(repartirSurLots(3, "X", []), [{ lot: "X", quantite: 3 }], "aucun stock connu");
});

test("accord d'un pharmacien : remise au-delà du plafond, retour", () => {
    const lignes = [
        { qty: 2, discount: 10, nom: "Paracetamol" },
        { qty: 1, discount: 15, nom: "Vitamin C" },
    ];
    assert.deepEqual(besoinAccord(lignes, 10, true), { remises: ["Vitamin C"], retour: false, requis: true });
    assert.equal(besoinAccord(lignes, 20, true).requis, false, "sous le plafond");
    assert.equal(besoinAccord(lignes, 0, true).requis, false, "0 : pas de contrôle des remises");
    const retour = [{ qty: -1, discount: 0, nom: "Paracetamol" }];
    assert.deepEqual(besoinAccord(retour, 10, true), { remises: [], retour: true, requis: true });
    assert.equal(besoinAccord(retour, 10, false).requis, false, "retours sans accord (réglage)");
});

test("accord d'un pharmacien : plafond approuvé, redemandé au-delà (audit du lot 16)", () => {
    const vente = [
        { qty: 2, discount: 15, price_unit: 1 },
        { qty: -3, discount: 10, price_unit: 2 },
    ];
    assert.equal(plafondAccord(vente), "15.00|5.40", "remise de 15 %, 3 × 2 × 0,9 rendus");
    assert.equal(accordCouvre("15.00|5.40", vente), true);
    assert.equal(accordCouvre("15.00|5.40", [...vente, { qty: 1, discount: 50, price_unit: 1 }]), false, "remise plus forte");
    assert.equal(accordCouvre("15.00|5.40", [...vente, { qty: -1, discount: 0, price_unit: 1 }]), false, "retour plus gros");
    assert.equal(accordCouvre("", vente), false, "pas d'accord");
    assert.equal(plafondAccord([{ qty: 1, discount: 0, price_unit: 1 }]), "0.00|0.00");
});

test("posologie : phrases fixes en anglais et en khmer", () => {
    const poso = posologieDe({
        chantrea_poso_quantite: 1, chantrea_poso_unite: "tablet", chantrea_poso_matin: true,
        chantrea_poso_soir: true, chantrea_poso_repas: "apres", chantrea_poso_duree: 5,
    });
    assert.equal(phrasePosologie(poso, "en"), "1 tablet each time · morning, evening (2 times a day) · after meals · for 5 days");
    assert.equal(phrasePosologie(poso, "km"), "ម្តង ១ គ្រាប់ · ព្រឹក ល្ងាច (ថ្ងៃមួយ ២ ដង) · ក្រោយបាយ · រយៈពេល ៥ ថ្ងៃ");
    // Sirop : 5 ml trois fois par jour, note libre gardée telle quelle.
    const sirop = posologieDe({
        chantrea_poso_quantite: 5, chantrea_poso_unite: "ml", chantrea_poso_matin: true, chantrea_poso_midi: true,
        chantrea_poso_soir: true, chantrea_poso_note: "Shake well",
    });
    assert.equal(phrasePosologie(sirop, "en"), "5 ml each time · morning, noon, evening (3 times a day) · Shake well");
    assert.equal(phrasePosologie(posologieDe({}), "en"), "", "rien de saisi : pas de phrase");
    assert.equal(quantiteLisible(0.5), "½");
    assert.equal(quantiteLisible(1.5), "1½");
    assert.equal(quantiteLisible(2), "2");
    assert.equal(enChiffresKhmers("12 ml"), "១២ ml");
    assert.equal(phrasePosologie(posologieDe({ chantrea_poso_quantite: 2, chantrea_poso_unite: "tablet" }), "en"),
        "2 tablets each time");
});

test("étiquettes de délivrance : une par médicament vendu", () => {
    const poso = posologieDe({ chantrea_poso_quantite: 1, chantrea_poso_unite: "capsule", chantrea_poso_matin: true,
        chantrea_poso_soir: true, chantrea_poso_repas: "apres", chantrea_poso_duree: 7 });
    const etiquettes = etiquettesDeLignes(
        [
            { produit: "Amoxicillin 500 mg", dci: "Amoxicillin", dosage: "500 mg", quantite: 14, lot: "A1",
              peremption: "31/12/2027", poso },
            { produit: "Amoxicillin 500 mg", quantite: -1, poso },
        ],
        { pharmacieEn: "Phnom Penh Pharmacy", patient: "Sok Dara", date: "04/12/2026" }
    );
    assert.equal(etiquettes.length, 1, "pas d'étiquette pour un retour");
    const [e] = etiquettes;
    assert.equal(e.generique, "Amoxicillin 500 mg");
    assert.deepEqual(e.moments, { matin: true, midi: false, soir: true, coucher: false });
    assert.equal(e.repas, "apres");
    assert.equal(e.en, "1 capsule each time · morning, evening (2 times a day) · after meals · for 7 days");
    assert.equal(e.patient, "Sok Dara");
});

test("contre-indications du médicament", () => {
    assert.deepEqual(contreIndications({ chantrea_age_min: 12, chantrea_grossesse: "contre_indique" }),
        ["not for children under 12 years", "contraindicated in pregnancy"]);
    assert.deepEqual(contreIndications({}), []);
});

test("interactions : nom générique ou classe, dans les deux sens", () => {
    const interactions = [
        { a_dci: "Warfarin", a_classe: false, b_dci: false, b_classe: 7, gravite: "eviter", conseil_en: "Bleeding risk" },
    ];
    const warfarine = { nom: "Warfarin 5 mg", cles: { dci: "warfarin", classes: [3] } };
    const ibuprofene = { nom: "Ibuprofen 400 mg", cles: { dci: "ibuprofen", classes: [7, 2] }, source: "vente" };
    const paracetamol = { nom: "Paracetamol", cles: { dci: "paracetamol", classes: [9] }, source: "vente" };
    assert.equal(interactionsTrouvees(warfarine, [ibuprofene, paracetamol], interactions).length, 1);
    // Dans l'autre sens : l'ibuprofène ajouté après la warfarine (classe 7 = côté B).
    const [trouvee] = interactionsTrouvees(ibuprofene, [{ ...warfarine, source: "patient" }], interactions);
    assert.equal(trouvee.autre.nom, "Warfarin 5 mg");
    assert.equal(interactionsTrouvees(paracetamol, [warfarine], interactions).length, 0);
});

test("âge, grossesse et allaitement du patient (D151)", () => {
    const ibuprofene = { chantrea_age_min: 12, chantrea_grossesse: "contre_indique", chantrea_allaitement: "deconseille" };
    // Rien de connu : tout est demandé, rien n'est signalé.
    assert.deepEqual(contreIndicationsPatient(ibuprofene, { age: null, enceinte: null, allaite: null }),
        { alertes: [], manque: ["age", "grossesse", "allaitement"] });
    // Enfant de 8 ans, ni enceinte ni allaitante (répondu à la caisse).
    const enfant = contreIndicationsPatient(ibuprofene, { age: 8, enceinte: false, allaite: false });
    assert.deepEqual(enfant.manque, []);
    assert.deepEqual(enfant.alertes.map((a) => [a.cle, a.niveau]), [["age", "contre_indique"]]);
    // Adulte enceinte, allaitement inconnu.
    const enceinte = contreIndicationsPatient(ibuprofene, { age: 30, enceinte: true, allaite: null });
    assert.deepEqual(enceinte.manque, ["allaitement"]);
    assert.deepEqual(enceinte.alertes.map((a) => [a.cle, a.niveau]), [["grossesse", "contre_indique"]]);
    // Médicament sans mention : rien à demander.
    assert.deepEqual(contreIndicationsPatient({}, null), { alertes: [], manque: [] });
    assert.equal(contreIndicationsPatient({ chantrea_age_min: 12 }, { age: 12 }).alertes.length, 0, "12 ans : permis");
});

test("âge en années révolues", () => {
    assert.equal(ageAu("2014-12-16", "2026-12-15"), 11);
    assert.equal(ageAu("2014-12-15", "2026-12-15"), 12);
    assert.equal(ageAu("2014-11-30", "2026-12-15"), 12);
    assert.equal(ageAu("", "2026-12-15"), null);
});

test("clés des contrôles confirmés et médicaments approuvés (D149)", () => {
    assert.equal(cleInteraction(4, 17), "i4:17");
    assert.equal(ajouterCles("", ["age", null, "i4:17"]), "age,i4:17");
    assert.equal(ajouterCles("age,i4:17", ["age", "grossesse"]), "age,i4:17,grossesse");
    assert.equal(produitsApprouves("", [12, 3]), "3|12");
    assert.equal(produitsApprouves("3|12", [5, 12]), "3|5|12");
});

// Lot 37 : caisse hors ligne plus juste (D156, D159).
const { deduireVentes, accordPourReprise, cleOrdonnance } = await import(
    "data:text/javascript," + encodeURIComponent(source)
);

test("stock hors ligne : ventes payées pas encore comptées déduites, retours rendus (D156)", () => {
    const lots = [
        { name: "A", product_qty: 5 },
        { name: "B", product_qty: 2 },
        { name: "C", product_qty: 1 },
    ];
    const resultat = deduireVentes(lots, { A: 3, B: 4, C: -2 });
    assert.deepEqual(resultat.map((l) => l.product_qty), [2, 0, 3]);
    assert.equal(lots[0].product_qty, 5, "l'instantané n'est pas modifié");
    assert.deepEqual(lotsDisponibles(resultat, {}, maintenant).map((l) => l.name), ["A", "C"], "B épuisé, plus proposé");
});

test("même ordonnance : nouvel accord pour un stupéfiant ou au-delà du seuil (D159)", () => {
    const base = { stupefiant: false, stupefiantDejaSurOrdonnance: false, lignesSurOrdonnance: 1, seuil: 3 };
    assert.equal(accordPourReprise(base), null);
    assert.equal(accordPourReprise({ ...base, lignesSurOrdonnance: 2 }), null, "troisième médicament : sans accord");
    assert.equal(accordPourReprise({ ...base, lignesSurOrdonnance: 3 }), "seuil", "quatrième : accord");
    assert.equal(accordPourReprise({ ...base, stupefiant: true }), "stupefiant");
    assert.equal(accordPourReprise({ ...base, stupefiantDejaSurOrdonnance: true }), "stupefiant");
    assert.equal(accordPourReprise({ ...base, lignesSurOrdonnance: 30, seuil: 0 }), null, "0 : pas de limite");
});

test("clé d'une ordonnance : casse et espaces près, date du serveur ou de la caisse", () => {
    const a = cleOrdonnance({ numero_ordonnance: " rx-1 ", prescripteur_nom: "DR  Chan", date_ordonnance: "2026-12-01" });
    const b = cleOrdonnance({
        numero_ordonnance: "RX-1",
        prescripteur_nom: "Dr Chan",
        date_ordonnance: { toISODate: () => "2026-12-01" },
    });
    assert.equal(a, b);
    assert.notEqual(a, cleOrdonnance({ numero_ordonnance: "RX-1", prescripteur_nom: "Dr Sok", date_ordonnance: "2026-12-01" }));
});
