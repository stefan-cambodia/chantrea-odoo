// Tour de caisse du tiers payant (lot 17, D85) : patient sans carte refusé ; patient avec carte : la part de
// l'assureur (80 %) mise en paiement par le serveur, le reste en espèces.
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";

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
