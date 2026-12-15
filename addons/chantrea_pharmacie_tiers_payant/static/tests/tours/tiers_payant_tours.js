// Tour de caisse du tiers payant (lot 17, D85) : patient sans carte refusé ; patient avec carte : la part de
// l'assureur (80 %) mise en paiement par le serveur, le reste en espèces.
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import * as OfflineUtil from "@point_of_sale/../tests/generic_helpers/offline_util";

registry.category("web_tour.tours").add("ChantreaTiersPayant", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.clickNumpad("2", "0"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "20", "1.00"),
            // Sans patient : la carte est sur sa fiche.
            ProductScreen.clickPayButton(),
            PaymentScreen.clickPaymentMethod("Third-party payer"),
            { content: "patient d'abord", trigger: ".modal:contains(Choose the patient first)" },
            Dialog.confirm("Ok"),
            PaymentScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Sok Dara (adherent tour)"),
            PaymentScreen.clickPaymentMethod("Third-party payer"),
            { content: "part de l'assureur : 80 %", trigger: ".paymentline:contains(Third-party payer):contains(0.80)" },
            {
                content: "le reste en espèces",
                trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
                run: "click",
            },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
        ].flat(),
});

// Plafond annuel hors ligne (lot 37, D157) : 1,00 $ par an ; la première vente en prend 0,80, la seconde n'a plus
// que 0,20 (reste gardé par la caisse, diminué de la vente de la session).
function venteTiers(part, message) {
    return [
        ProductScreen.clickPartnerButton(),
        ProductScreen.clickCustomer("Sok Dara (adherent tour)"),
        ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
        ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "1"),
        ProductScreen.clickNumpad("2", "0"),
        ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "20"),
        ProductScreen.clickPayButton(),
        PaymentScreen.clickPaymentMethod("Third-party payer"),
        { content: "message hors ligne", trigger: `.modal:contains(${message})` },
        Dialog.confirm("Ok"),
        { content: `part de l'assureur : ${part}`, trigger: `.paymentline:contains(Third-party payer):contains(${part})` },
        {
            content: "le reste en espèces",
            trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
            run: "click",
        },
        PaymentScreen.clickValidate(),
        ReceiptScreen.isShown(),
    ].flat();
}

registry.category("web_tour.tours").add("ChantreaTiersPayantHorsLigne", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            OfflineUtil.setOfflineMode(),
            venteTiers("0.80", "checked when the sale reaches the server"),
            // Première vente envoyée sans réseau : Odoo prévient une fois par session.
            Dialog.confirm("Continue with limited functionality"),
            ReceiptScreen.clickNextOrder(),
            venteTiers("0.20", "yearly limit of this card is reached"),
            OfflineUtil.setOnlineMode(),
            {
                content: "les deux ventes arrivent au serveur",
                trigger: "body",
                run: async () => {
                    for (let i = 0; i < 60; i++) {
                        const n = await rpc("/web/dataset/call_kw/pos.order/search_count", {
                            model: "pos.order",
                            method: "search_count",
                            args: [[["partner_id.name", "=", "Sok Dara (adherent tour)"], ["state", "=", "paid"]]],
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
