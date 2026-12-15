// Tours des clients pros (tests/test_tours.py) : crédit refusé à un patient, tarif de la clinique,
// accord du pharmacien au-delà du plafond (D67, D68).
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import * as OfflineUtil from "@point_of_sale/../tests/generic_helpers/offline_util";

registry.category("web_tour.tours").add("ChantreaClientsCredit", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            // Patient : pas de crédit.
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Patient (test)"),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "1", "0.05"),
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Customer Account"),
            PaymentScreen.clickValidate(),
            { content: "crédit refusé", trigger: ".modal:contains(is not allowed credit)" },
            Dialog.confirm("Ok"),
            // Clinique : son tarif, puis accord au-delà du plafond.
            PaymentScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Clinique Sokha (test)"),
            PaymentScreen.clickBack(),
            {
                // Au retour de l'écran de paiement, aucune ligne n'est sélectionnée.
                content: "tarif de la clinique",
                trigger: ".orderline:has(.product-name:contains(Paracetamol 500 mg)):has(.price:contains(0.04))",
                run: "click",
            },
            ProductScreen.clickNumpad("2", "0"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "20", "0.80"),
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Customer Account"),
            PaymentScreen.clickValidate(),
            { content: "accord demandé", trigger: ".chantrea-accord-dialog:contains(Credit limit)" },
            { content: "motif", trigger: ".chantrea-accord-dialog #chantrea_accord_motif", run: "edit Monthly order" },
            { content: "code de la pharmacienne", trigger: ".chantrea-accord-dialog #chantrea_pin", run: "edit 135790" },
            { content: "approuver", trigger: ".modal-footer .btn-primary:contains(Approve)", run: "click" },
            ReceiptScreen.isShown(),
        ].flat(),
});

// Règlement d'une dette à la caisse (lot 30, D134) : facture de la clinique payée en partie, en espèces.
registry.category("web_tour.tours").add("ChantreaClientsReglement", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Clinique Sokha (test)"),
            { content: "régler une dette", trigger: ".chantrea-reglement-bouton", run: "click" },
            { content: "facture listée", trigger: ".modal .chantrea-reglement td:contains(INV/)" },
            { content: "montant", trigger: ".modal #chantrea_reglement_montant", run: "edit 0.60" },
            { content: "payé maintenant", trigger: ".modal .chantrea-reglement td.fw-bold:contains(0.60)" },
            { content: "encaisser", trigger: ".modal-footer .btn-primary:contains(Take the payment)", run: "click" },
            {
                content: "espèces en dollars",
                trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
                run: "click",
            },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            { content: "reçu du règlement", trigger: ".pos-receipt .chantrea-ticket-reglement:contains(Debt payment)" },
        ].flat(),
});

// Crédit hors ligne (lot 37, D158) : dans le crédit disponible gardé par la caisse, la vente passe sans accord ; la
// seconde le dépasse avec la première, accord du pharmacien (PIN de la caisse, faute de réseau).
function venteACredit(quantite) {
    return [
        ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
        ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "1"),
        ProductScreen.clickNumpad(...String(quantite).split("")),
        ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", String(quantite)),
        ProductScreen.clickPayButton(),
        PaymentScreen.clickPaymentMethod("Customer Account"),
        PaymentScreen.clickValidate(),
    ].flat();
}

registry.category("web_tour.tours").add("ChantreaClientsCreditHorsLigne", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            OfflineUtil.setOfflineMode(),
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Clinique Sokha (test)"),
            venteACredit(10), // 0,40 sur 1,00 disponible
            { content: "pas d'accord demandé", trigger: "body:not(:has(.chantrea-accord-dialog))" },
            ReceiptScreen.isShown(),
            // Première vente envoyée sans réseau : Odoo prévient une fois par session.
            Dialog.confirm("Continue with limited functionality"),
            ReceiptScreen.clickNextOrder(),
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Clinique Sokha (test)"),
            venteACredit(20), // 0,40 + 0,80 > 1,00
            { content: "accord demandé", trigger: ".chantrea-accord-dialog:contains(credit limit)" },
            { content: "motif", trigger: ".chantrea-accord-dialog #chantrea_accord_motif", run: "edit Monthly order" },
            { content: "code de la pharmacienne", trigger: ".chantrea-accord-dialog #chantrea_pin", run: "edit 135790" },
            { content: "approuver", trigger: ".modal-footer .btn-primary:contains(Approve)", run: "click" },
            { content: "hors ligne", trigger: ".chantrea-accord-dialog .alert-danger:contains(Offline)" },
            { content: "PIN de la caisse", trigger: ".chantrea-accord-dialog #chantrea_pin", run: "edit 1111" },
            { content: "approuver", trigger: ".modal-footer .btn-primary:contains(Approve)", run: "click" },
            ReceiptScreen.isShown(),
            OfflineUtil.setOnlineMode(),
            {
                content: "les deux ventes arrivent au serveur",
                trigger: "body",
                run: async () => {
                    for (let i = 0; i < 60; i++) {
                        const n = await rpc("/web/dataset/call_kw/pos.order/search_count", {
                            model: "pos.order",
                            method: "search_count",
                            args: [[["partner_id.name", "=", "Clinique Sokha (test)"], ["state", "=", "paid"]]],
                            kwargs: {},
                        });
                        if (n >= 2) {
                            return;
                        }
                        await new Promise((r) => setTimeout(r, 500));
                    }
                    throw new Error("les ventes hors ligne ne sont jamais arrivées au serveur");
                },
            },
        ].flat(),
});
