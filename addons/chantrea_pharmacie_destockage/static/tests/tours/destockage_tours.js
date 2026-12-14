// Tour du déstockage à la caisse (tests/test_tours.py, lot 32, D142) : le lot FEFO en déstockage reçoit d'office
// sa remise, sans code de pharmacien ; le ticket porte « Short expiry −X % » et la date de péremption.
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("ChantreaDestockageCaisse", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            {
                content: "remise de déstockage posée d'office sur le lot",
                trigger: '.orderline:has(.lot-number:contains("PROCHE")) .chantrea-destockage-ligne:contains("Short expiry −40 %")',
            },
            ProductScreen.clickPayButton(),
            { content: "pas d'accord de pharmacien demandé", trigger: "body:not(:has(.modal-dialog))" },
            {
                content: "espèces en dollars",
                trigger: ".paymentmethods .button.paymentmethod:not(.chantrea-especes-riels) .payment-name:contains(Cash)",
                run: "click",
            },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
            {
                content: "ticket : mention bilingue et date de péremption",
                trigger: '.pos-receipt .chantrea-destockage-ligne:contains("ជិតផុតកំណត់"):contains("Exp.")',
            },
        ].flat(),
});
