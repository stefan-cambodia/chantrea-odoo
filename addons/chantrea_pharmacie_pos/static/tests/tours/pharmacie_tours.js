// Tours de la caisse de pharmacie (tests/test_tours.py) : vente libre, vente sur ordonnance
// validée par le PIN d'un pharmacien, paiement mixte en dollars et en riels.
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as PartnerList from "@point_of_sale/../tests/pos/tours/utils/partner_list_util";
import { registry } from "@web/core/registry";
import * as OfflineUtil from "@point_of_sale/../tests/generic_helpers/offline_util";
import { rpc } from "@web/core/network/rpc";

/** Ouverture de la caisse par la caissière (PIN 2222). */
function ouvrir() {
    return [
        Chrome.clickBtn("Open Register"),
        PosHr.loginScreenIsShown(),
        PosHr.login("Dara (caissier test)", "2222"),
        Dialog.confirm("Open Register"),
        ProductScreen.isShown(),
    ].flat();
}

function lotDeLaLigne(produit, lot) {
    return {
        content: `ligne ${produit} : lot ${lot}`,
        trigger: `.orderline:has(.product-name:contains("${produit}")) .lot-number:contains("${lot}")`,
    };
}

function payerEnEspeces() {
    return [
        ProductScreen.clickPayButton(),
        {
            // « Cash » seul : pas le bouton « Cash in dollars and riels » de chantrea_caisse.
            content: "espèces en dollars",
            trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
            run: "click",
        },
        PaymentScreen.clickValidate(),
        ReceiptScreen.isShown(),
    ].flat();
}

function saisir(id, valeur) {
    return { content: `saisir ${id}`, trigger: `.chantrea-delivrance-dialog #${id}`, run: `edit ${valeur}` };
}

function approuver() {
    return { content: "approuver la délivrance", trigger: ".modal-footer .btn-primary:contains(Approve)", run: "click" };
}

registry.category("web_tour.tours").add("ChantreaPharmacieVenteLibre", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            // Lot qui périme le premier, choisi d'office ; jamais le lot périmé.
            lotDeLaLigne("Paracetamol 500 mg (test)", "PROCHE"),
            { content: "pas de fenêtre d'ordonnance", trigger: "body:not(:has(.chantrea-delivrance-dialog))" },
            payerEnEspeces(),
            {
                content: "ticket : nom khmer de la pharmacie",
                trigger: ".pos-receipt.chantrea-police-sans .chantrea-ticket-pharmacie:contains(ឱសថស្ថាន)",
            },
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieVenteOrdonnance", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "fenêtre d'ordonnance", trigger: ".chantrea-delivrance-dialog" },
            saisir("chantrea_patient_nom", "Sok Dara"),
            saisir("chantrea_prescripteur", "Dr Chan"),
            saisir("chantrea_etablissement", "Calmette Hospital"),
            saisir("chantrea_numero", "RX-TOUR-1"),
            {
                // Champ date : valeur ISO posée directement (l'outil « edit » des tours ne la gère pas).
                content: "date de l'ordonnance",
                trigger: ".chantrea-delivrance-dialog #chantrea_date",
                run: function () {
                    this.anchor.value = "2026-11-29";
                    this.anchor.dispatchEvent(new Event("input", { bubbles: true }));
                },
            },
            // Code de validation vérifié par le serveur (D43) : un faux code est refusé.
            { content: "code de validation demandé", trigger: ".chantrea-delivrance-dialog label:contains(validation code)" },
            saisir("chantrea_pin", "999999"),
            approuver(),
            { content: "code refusé", trigger: ".chantrea-delivrance-dialog .alert-danger:contains(Wrong validation code)" },
            saisir("chantrea_pin", "135790"),
            approuver(),
            {
                content: "ordonnance sous la ligne, avec le pharmacien",
                trigger: ".orderline .chantrea-delivrance-ligne:contains(RX-TOUR-1):contains(Sokha)",
            },
            lotDeLaLigne("Amoxicillin 500 mg (test)", "PROCHE"),
            // Stupéfiant : pas de dérogation possible ; même ordonnance reprise.
            ProductScreen.clickDisplayedProduct("Diazepam 5 mg (test)"),
            {
                content: "stupéfiant : pas de bouton « dérogation »",
                trigger: ".chantrea-delivrance-dialog .alert-danger:contains(no exception)",
            },
            {
                content: "même ordonnance proposée",
                trigger: ".chantrea-delivrance-dialog #chantrea_reprise:has(option:contains(RX-TOUR-1))",
            },
            // Stupéfiant sur une ordonnance déjà saisie : le pharmacien approuve à nouveau (lot 37, D159).
            {
                content: "nouvel accord demandé",
                trigger: ".chantrea-delivrance-dialog .chantrea-reprise-accord:contains(approves again)",
            },
            saisir("chantrea_pin", "135790"),
            approuver(),
            {
                content: "diazépam sur la même ordonnance",
                trigger: ".orderline:has(.product-name:contains(Diazepam)) .chantrea-delivrance-ligne:contains(RX-TOUR-1)",
            },
            payerEnEspeces(),
            {
                content: "ticket : ordonnance et pharmacien",
                trigger: ".pos-receipt .chantrea-ticket-delivrance:contains(RX-TOUR-1):contains(Sokha)",
            },
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieMixteUsdKhr", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            ProductScreen.clickPayButton(),
            {
                content: "espèces en dollars et en riels",
                trigger: ".paymentmethods .chantrea-especes-riels",
                run: "click",
            },
            { content: "3 dollars", trigger: "#chantrea_usd", run: "edit 3" },
            { content: "2 100 riels", trigger: "#chantrea_khr", run: "edit 2100" },
            { content: "confirmer", trigger: ".modal-footer .chantrea-confirmer", run: "click" },
            {
                content: "monnaie à rendre affichée sans signe moins (Odoo 19 l'affiche négative)",
                trigger: ".payment-status-amount:contains(Change) .amount:not([amount*='-'])",
            },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            {
                content: "ticket : riels reçus",
                trigger: ".pos-receipt .chantrea-ticket-recu:contains(2,100)",
            },
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieSansOrdonnanceBoite", {
    steps: () =>
        [
            ouvrir(),
            // Vente par boîte entière (le stock est au comprimé).
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            { content: "bouton conditionnement", trigger: ".chantrea-conditionnement", run: "click" },
            { content: "boîte de 30", trigger: ".modal .selection-item:contains(Box of 30)", run: "click" },
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "30"),
            // Ordonnance facultative (réglage par défaut) : vente possible sans.
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "pas de dérogation à choisir", trigger: ".chantrea-delivrance-dialog:not(:has(.btn-group))" },
            { content: "vendre sans ordonnance", trigger: ".modal-footer .chantrea-sans-ordonnance", run: "click" },
            lotDeLaLigne("Amoxicillin 500 mg (test)", "PROCHE"),
            payerEnEspeces(),
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieAllergie", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickPartnerButton(),
            PartnerList.clickPartner("Sok Dara (patient test)"),
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            {
                content: "alerte d'allergie",
                trigger: ".modal:contains(Allergy):contains(J01)",
            },
            Dialog.confirm(),
            { content: "vendre sans ordonnance", trigger: ".modal-footer .chantrea-sans-ordonnance", run: "click" },
            lotDeLaLigne("Amoxicillin 500 mg (test)", "PROCHE"),
            payerEnEspeces(),
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieFinDeLot", {
    steps: () =>
        [
            ouvrir(),
            // 45 comprimés : le lot qui périme le premier n'en a que 30.
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.clickNumpad("4", "5"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "45"),
            ProductScreen.clickPayButton(),
            {
                content: "espèces en dollars",
                trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
                run: "click",
            },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieSansCodeDeValidation", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "fenêtre d'ordonnance", trigger: ".chantrea-delivrance-dialog" },
            saisir("chantrea_patient_nom", "Sok Dara"),
            saisir("chantrea_prescripteur", "Dr Chan"),
            saisir("chantrea_numero", "RX-TOUR-2"),
            {
                content: "date de l'ordonnance",
                trigger: ".chantrea-delivrance-dialog #chantrea_date",
                run: function () {
                    this.anchor.value = "2026-11-29";
                    this.anchor.dispatchEvent(new Event("input", { bubbles: true }));
                },
            },
            // Pharmacien sans code de validation : PIN de la caisse, délivrance signalée ensuite.
            { content: "PIN de la caisse demandé", trigger: ".chantrea-delivrance-dialog label:contains(till PIN)" },
            saisir("chantrea_pin", "1111"),
            approuver(),
            {
                content: "ordonnance sous la ligne",
                trigger: ".orderline .chantrea-delivrance-ligne:contains(RX-TOUR-2):contains(Sokha)",
            },
            payerEnEspeces(),
        ].flat(),
});


/** D58 : fond de caisse en dollars et en riels, clôture comptée dans les deux devises ; au-delà du seuil
 *  de 2 $, la note de clôture est exigée. */
registry.category("web_tour.tours").add("ChantreaPharmacieClotureDeuxDevises", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Vibol (manager test)", "9999"),
            { content: "fond : 20 dollars", trigger: ".chantrea-fond-usd", run: "edit 20" },
            { content: "fond : 40 000 riels", trigger: ".chantrea-fond-khr", run: "edit 40000" },
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            payerEnEspeces(),
            Chrome.clickMenuOption("Close Register"),
            { content: "riels attendus : le fond", trigger: ".chantrea-cloture-riels:contains(40,000)" },
            { content: "dollars attendus : fond + vente", trigger: ".chantrea-cloture-dollars:contains(22.50)" },
            { content: "rapport de clôture disponible", trigger: ".chantrea-rapport-cloture" },
            // Il manque 12 000 riels (3 $) : au-delà du seuil, la note est exigée.
            { content: "dollars comptés", trigger: ".chantrea-compte-usd", run: "edit 22.50" },
            { content: "riels comptés", trigger: ".chantrea-compte-khr", run: "edit 28000" },
            { content: "écart affiché", trigger: ".chantrea-ecarts:contains(12,000)" },
            Dialog.confirm("Close Register"),
            { content: "motif exigé", trigger: ".modal-body:contains(Write the reason in the closing note)" },
            Dialog.confirm("Ok"),
            { content: "motif", trigger: ".closing-notes", run: "edit Riels given back twice" },
            Dialog.confirm("Close Register"),
            { content: "écart accepté", trigger: ".modal .btn-primary:contains(Proceed Anyway)", run: "click" },
            // R9 : l'employé qui clôture confirme avec son code de validation, vérifié par le serveur.
            { content: "qui clôture", trigger: ".chantrea-cloture-dialog select:has(option:contains(Vibol))" },
            { content: "code faux", trigger: "#chantrea_cloture_code", run: "edit 111111" },
            { content: "confirmer", trigger: ".modal .btn-primary:contains(Confirm and close)", run: "click" },
            { content: "code refusé", trigger: ".chantrea-cloture-dialog .alert-danger:contains(Wrong validation code)" },
            { content: "bon code", trigger: "#chantrea_cloture_code", run: "edit 246810" },
            {
                content: "clôture confirmée",
                trigger: ".modal .btn-primary:contains(Confirm and close)",
                run: "click",
                expectUnloadPage: true,
            },
        ].flat(),
});

/** D61 : ligne effacée journalisée ; remise de 20 % approuvée par le code de la pharmacienne. */
registry.category("web_tour.tours").add("ChantreaPharmacieRemiseAccord", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            ProductScreen.addDiscount("20"),
            ProductScreen.selectedOrderlineHas("Thermometer (test)", "1", "2.00"),
            // Ligne saisie puis effacée : journalisée avec la vente.
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.clickNumpad("⌫"),
            ProductScreen.clickNumpad("⌫"),
            ProductScreen.selectedOrderlineHas("Thermometer (test)", "1", "2.00"),
            ProductScreen.clickPayButton(),
            {
                content: "espèces en dollars",
                trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
                run: "click",
            },
            PaymentScreen.clickValidate(),
            { content: "accord demandé", trigger: ".chantrea-accord-dialog:contains(Discount above 10)" },
            { content: "motif", trigger: ".chantrea-accord-dialog #chantrea_accord_motif", run: "edit Regular customer" },
            { content: "code de la pharmacienne", trigger: ".chantrea-accord-dialog #chantrea_pin", run: "edit 135790" },
            approuver(),
            ReceiptScreen.isShown(),
        ].flat(),
});

/** D63 : posologie habituelle préremplie, modifiée par « Posology », sur l'écran et le ticket. */
registry.category("web_tour.tours").add("ChantreaPharmaciePosologie", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            { content: "posologie habituelle", trigger: ".orderline .chantrea-posologie-ligne:contains(for 3 days)" },
            { content: "bouton Posology", trigger: ".chantrea-posologie", run: "click" },
            { content: "durée", trigger: ".chantrea-posologie-dialog #chantrea_poso_duree", run: "edit 5" },
            { content: "midi en plus", trigger: ".chantrea-posologie-dialog .chantrea-poso-moment[data-moment=midi]", run: "click" },
            { content: "aperçu khmer", trigger: ".chantrea-poso-apercu .chantrea-poso-km:contains(រយៈពេល ៥ ថ្ងៃ)" },
            Dialog.confirm("Save"),
            {
                content: "posologie modifiée sur la ligne",
                trigger: ".orderline .chantrea-posologie-ligne:contains(3 times a day):contains(for 5 days)",
            },
            payerEnEspeces(),
            { content: "ticket : posologie en khmer", trigger: ".pos-receipt .chantrea-posologie-ligne:contains(ថ្ងៃមួយ ៣ ដង)" },
            { content: "bouton des étiquettes (D64)", trigger: ".chantrea-imprimer-etiquettes" },
            {
                content: "gabarit de l'étiquette : posologie khmère et pictogrammes",
                trigger: ".receipt-screen",
                run: () => {
                    const { renderToElement } = odoo.loader.modules.get("@web/core/utils/render");
                    const element = renderToElement("chantrea_pharmacie_pos.EtiquetteContenu", {
                        e: {
                            pharmacieEn: "Phnom Penh (test)", pharmacieKm: "", date: "04/12/2026", produit: "Paracetamol",
                            quantite: 6, generique: "Paracetamol 500 mg", patient: "Sok", km: "ម្តង ១ គ្រាប់",
                            en: "1 tablet each time", lot: "L1", peremption: "31/12/2027", pharmacien: "",
                            moments: { matin: true, midi: false, soir: true, coucher: false }, repas: "apres",
                        },
                    });
                    if (!element.textContent.includes("ក្រោយបាយ") || element.querySelectorAll(".chantrea-picto-oui").length !== 2) {
                        throw new Error("Étiquette mal rendue : " + element.textContent);
                    }
                },
            },
        ].flat(),
});

/** D65 : médicament sans stock, équivalent proposé ; puis remplacement par le bouton « Equivalents ». */
registry.category("web_tour.tours").add("ChantreaPharmacieEquivalents", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Paracetamol generic (test)"),
            { content: "équivalents proposés", trigger: ".modal:contains(out of stock: equivalent medicines in stock)" },
            { content: "choisir Paracetamol 500 mg", trigger: ".modal .selection-item:contains(Paracetamol 500 mg (test))", run: "click" },
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "1"),
            { content: "bouton Equivalents", trigger: ".chantrea-equivalents", run: "click" },
            { content: "choisir Panadol", trigger: ".modal .selection-item:contains(Panadol 500 mg (test))", run: "click" },
            ProductScreen.selectedOrderlineHas("Panadol 500 mg (test)", "1"),
            payerEnEspeces(),
        ].flat(),
});

/** D66 : contre-indication rappelée, interaction signalée ; le pharmacien confirme, c'est noté. */
registry.category("web_tour.tours").add("ChantreaPharmacieInteractions", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            { content: "contre-indication", trigger: ".modal:contains(not for children under 12 years)" },
            Dialog.confirm("Checked, sell"),
            ProductScreen.clickDisplayedProduct("Ibuprofen 400 mg (test)"),
            { content: "interaction", trigger: ".modal:contains(Test advice: not together)" },
            Dialog.confirm("Checked, sell"),
            ProductScreen.selectedOrderlineHas("Ibuprofen 400 mg (test)", "1"),
            payerEnEspeces(),
        ].flat(),
});

/** Lot 34 (D149, D151) : patiente choisie après l'ibuprofène ; la caisse demande sa date de naissance et
 *  l'allaitement (la grossesse est sur sa fiche), revérifie la ligne, et l'accord de la pharmacienne est exigé
 *  pour un médicament contre-indiqué pendant la grossesse. */
registry.category("web_tour.tours").add("ChantreaPharmaciePatientApres", {
    steps: () =>
        [
            ouvrir(),
            ProductScreen.clickDisplayedProduct("Ibuprofen 400 mg (test)"),
            { content: "rappel sans patient", trigger: ".modal:contains(not for children under 12 years)" },
            Dialog.confirm("Checked, sell"),
            ProductScreen.clickPartnerButton(),
            PartnerList.clickPartner("Srey (patiente test)"),
            { content: "questions au patient", trigger: ".chantrea-sante-dialog:contains(Ibuprofen 400 mg (test))" },
            {
                // « edit » des tours ne sait pas remplir un champ date : valeur posée, événement « input ».
                content: "date de naissance",
                trigger: ".chantrea-sante-dialog #chantrea_sante_naissance",
                run: function (helpers) {
                    const champ = helpers?.anchor || this.anchor;
                    champ.value = "1990-05-01";
                    champ.dispatchEvent(new Event("input", { bubbles: true }));
                },
            },
            {
                content: "n'allaite pas",
                trigger: ".chantrea-sante-dialog div:has(> .form-label:contains(Breastfeeding)) button:contains(No)",
                run: "click",
            },
            { content: "continuer", trigger: ".modal-footer button:contains(Continue)", run: "click" },
            { content: "revérifié pour la patiente", trigger: ".modal:contains(contraindicated in pregnancy (patient))" },
            Dialog.confirm("Checked, sell"),
            { content: "accord demandé", trigger: ".chantrea-accord-dialog:contains(contraindicated in pregnancy)" },
            { content: "motif", trigger: ".chantrea-accord-dialog #chantrea_accord_motif", run: "edit Prescribed by her doctor" },
            { content: "code de la pharmacienne", trigger: ".chantrea-accord-dialog #chantrea_pin", run: "edit 135790" },
            approuver(),
            ProductScreen.selectedOrderlineHas("Ibuprofen 400 mg (test)", "1"),
            payerEnEspeces(),
        ].flat(),
});

// --- Caisse hors ligne (lot 23, D114) : coupure simulée par l'utilitaire d'Odoo (OfflineUtil) --------------
/** Réseau rétabli (juste avant) : la caisse renvoie sa file, on attend que le serveur ait reçu la vente. */
function attendreLaSynchronisation(modele, domaine) {
    return {
        content: "attendre la synchronisation",
        trigger: "body",
        run: async () => {
            for (let i = 0; i < 60; i++) {
                const n = await rpc(`/web/dataset/call_kw/${modele}/search_count`, {
                    model: modele,
                    method: "search_count",
                    args: [domaine],
                    kwargs: {},
                });
                if (n) {
                    return;
                }
                await new Promise((r) => setTimeout(r, 500));
            }
            throw new Error("la vente hors ligne n'est jamais arrivée au serveur");
        },
    };
}

registry.category("web_tour.tours").add("ChantreaPharmacieVenteHorsLigne", {
    steps: () =>
        [
            ouvrir(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "fenêtre d'ordonnance", trigger: ".chantrea-delivrance-dialog" },
            saisir("chantrea_patient_nom", "Sok Dara"),
            saisir("chantrea_prescripteur", "Dr Chan"),
            saisir("chantrea_etablissement", "Calmette Hospital"),
            saisir("chantrea_numero", "RX-OFF-1"),
            {
                content: "date de l'ordonnance",
                trigger: ".chantrea-delivrance-dialog #chantrea_date",
                run: function () {
                    this.anchor.value = "2026-11-29";
                    this.anchor.dispatchEvent(new Event("input", { bubbles: true }));
                },
            },
            // Le serveur est injoignable : le code de validation ne peut pas être vérifié.
            saisir("chantrea_pin", "135790"),
            approuver(),
            { content: "message hors ligne", trigger: ".chantrea-delivrance-dialog .alert-danger:contains(Offline)" },
            // Repli : PIN de la caisse du pharmacien.
            saisir("chantrea_pin", "1111"),
            approuver(),
            {
                content: "ordonnance sous la ligne, avec le pharmacien",
                trigger: ".orderline .chantrea-delivrance-ligne:contains(RX-OFF-1):contains(Sokha)",
            },
            payerEnEspeces(),
            OfflineUtil.setOnlineMode(),
            attendreLaSynchronisation("chantrea.delivrance", [["numero_ordonnance", "=", "RX-OFF-1"]]),
        ].flat(),
});

/** Code de validation refusé faute de réseau, puis PIN de la caisse du pharmacien (repli, D43). */
function approuverAuPinDeLaCaisse() {
    return [
        saisir("chantrea_pin", "135790"),
        approuver(),
        { content: "message hors ligne", trigger: ".chantrea-delivrance-dialog .alert-danger:contains(Offline)" },
        saisir("chantrea_pin", "1111"),
        approuver(),
    ];
}

registry.category("web_tour.tours").add("ChantreaPharmacieDerogationHorsLigne", {
    steps: () =>
        [
            ouvrir(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "fenêtre d'ordonnance", trigger: ".chantrea-delivrance-dialog" },
            {
                content: "dérogation sans ordonnance",
                trigger: ".chantrea-delivrance-dialog .btn:contains(Exception without prescription)",
                run: "click",
            },
            saisir("chantrea_patient_nom", "Sok Dara"),
            { content: "motif", trigger: ".chantrea-delivrance-dialog #chantrea_motif", run: "edit Renouvellement OFF-DER" },
            approuverAuPinDeLaCaisse(),
            {
                content: "dérogation sous la ligne",
                trigger: ".orderline .chantrea-delivrance-ligne:contains(Sokha)",
            },
            payerEnEspeces(),
            OfflineUtil.setOnlineMode(),
            attendreLaSynchronisation("chantrea.delivrance", [["motif_derogation", "=", "Renouvellement OFF-DER"]]),
        ].flat(),
});

registry.category("web_tour.tours").add("ChantreaPharmacieStupefiantHorsLigne", {
    steps: () =>
        [
            ouvrir(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickDisplayedProduct("Diazepam 5 mg (test)"),
            { content: "fenêtre d'ordonnance", trigger: ".chantrea-delivrance-dialog" },
            {
                content: "stupéfiant : pas de bouton « dérogation »",
                trigger: ".chantrea-delivrance-dialog .alert-danger:contains(no exception)",
            },
            saisir("chantrea_patient_nom", "Sok Dara"),
            saisir("chantrea_prescripteur", "Dr Chan"),
            saisir("chantrea_etablissement", "Calmette Hospital"),
            saisir("chantrea_numero", "RX-OFF-STUP"),
            {
                content: "date de l'ordonnance",
                trigger: ".chantrea-delivrance-dialog #chantrea_date",
                run: function () {
                    this.anchor.value = "2026-11-29";
                    this.anchor.dispatchEvent(new Event("input", { bubbles: true }));
                },
            },
            approuverAuPinDeLaCaisse(),
            {
                content: "ordonnance sous la ligne, avec le pharmacien",
                trigger: ".orderline .chantrea-delivrance-ligne:contains(RX-OFF-STUP):contains(Sokha)",
            },
            payerEnEspeces(),
            OfflineUtil.setOnlineMode(),
            attendreLaSynchronisation("chantrea.delivrance", [["numero_ordonnance", "=", "RX-OFF-STUP"]]),
        ].flat(),
});

// --- Tickets abandonnés (lot 25, D123) ------------------------------------------------------------------
/** Ticket supprimé avec un article pendant une coupure : il quitte l'écran et arrive au serveur au retour du
 *  réseau, comme vente annulée. */
registry.category("web_tour.tours").add("ChantreaPharmacieTicketAbandonne", {
    steps: () =>
        [
            ouvrir(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            ProductScreen.clickControlButton("Cancel Order"),
            Dialog.confirm(),
            ProductScreen.orderIsEmpty(),
            OfflineUtil.setOnlineMode(),
            attendreLaSynchronisation("pos.order", [
                ["chantrea_abandon", "=", true],
                ["state", "=", "cancel"],
            ]),
        ].flat(),
});

// --- Caisse hors ligne plus juste (lot 37, D156) ---------------------------------------------------------------
/** Deux ventes pendant une coupure : la seconde ne reprend pas le lot que la première a vidé. */
registry.category("web_tour.tours").add("ChantreaPharmacieStockHorsLigne", {
    steps: () =>
        [
            ouvrir(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            lotDeLaLigne("Paracetamol 500 mg (test)", "PROCHE"),
            ProductScreen.clickNumpad("3", "0"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "30"),
            payerEnEspeces(),
            // Première vente envoyée sans réseau : Odoo prévient une fois par session.
            Dialog.confirm("Continue with limited functionality"),
            ReceiptScreen.clickNextOrder(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            lotDeLaLigne("Paracetamol 500 mg (test)", "LOIN"),
            payerEnEspeces(),
            OfflineUtil.setOnlineMode(),
            attendreLaSynchronisation("pos.order", [["lines.pack_lot_ids.lot_name", "ilike", "LOIN"]]),
        ].flat(),
});
