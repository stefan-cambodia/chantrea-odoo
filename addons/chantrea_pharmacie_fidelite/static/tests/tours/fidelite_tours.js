// Tour de la fidélité hors médicaments (tests/test_fidelite.py, D70).
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import * as PosLoyalty from "@pos_loyalty/../tests/tours/utils/pos_loyalty_util";
import { registry } from "@web/core/registry";

function payerEnEspeces() {
    return [
        ProductScreen.clickPayButton(),
        {
            content: "espèces en dollars",
            trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
            run: "click",
        },
        PaymentScreen.clickValidate(),
        ReceiptScreen.isShown(),
    ].flat();
}

registry.category("web_tour.tours").add("ChantreaFidelite", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Patient fidèle (test)"),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.clickNumpad("2", "0"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "20", "1.00"),
            PosLoyalty.pointsAwardedAre("25"),
            payerEnEspeces(),
            ReceiptScreen.clickNextOrder(),
            // Client pro : pas de points.
            ProductScreen.clickPartnerButton(),
            ProductScreen.clickCustomer("Clinique (test)"),
            ProductScreen.clickDisplayedProduct("Thermometer (test)"),
            PosLoyalty.isPointsDisplayed(false),
            payerEnEspeces(),
        ].flat(),
});
