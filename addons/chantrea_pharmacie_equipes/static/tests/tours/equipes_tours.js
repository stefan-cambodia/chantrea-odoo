// Tour de caisse du lot 21 (D103, D104) : sans pharmacien pointé, un médicament sur ordonnance demande l'accord
// d'un manager ; le caissier pointe son arrivée à la caisse.
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("ChantreaEquipes", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            // Dara n'est pas pointé : la caisse propose de pointer.
            { content: "proposition de pointer", trigger: ".modal:contains(is not checked in)" },
            Dialog.confirm("Ok"),
            {
                content: "Dara choisie d'office dans la liste (pas la première option)",
                trigger: ".chantrea-pointage-dialog select",
                run() {
                    const liste = document.querySelector(".chantrea-pointage-dialog select");
                    const choisie = liste.options[liste.selectedIndex]?.text || "";
                    if (!choisie.includes("Dara")) {
                        throw new Error(`Employé affiché : ${choisie}`);
                    }
                },
            },
            {
                content: "code de Dara",
                trigger: ".chantrea-pointage-dialog #chantrea_pointage_code",
                run: "edit 112233",
            },
            { content: "pointer", trigger: ".modal .chantrea-pointer", run: "click" },
            { content: "arrivée enregistrée", trigger: ".o_notification:contains(checked in)" },
            ProductScreen.isShown(),
            { content: "alerte sans pharmacien", trigger: ".chantrea-sans-pharmacien" },
            ProductScreen.clickDisplayedProduct("Amoxicillin 500 mg (test)"),
            { content: "accord demandé", trigger: ".modal:contains(No pharmacist checked in)" },
            {
                content: "motif",
                trigger: ".modal #chantrea_sans_pharmacien_motif",
                run: "edit Emergency",
            },
            { content: "code du manager", trigger: ".modal #chantrea_pin", run: "edit 246802" },
            { content: "autoriser", trigger: ".modal .btn-primary:contains(Allow)", run: "click" },
            { content: "accord accepté", trigger: "body:not(:has(.chantrea-sans-pharmacien-dialog))" },
            // Ensuite la délivrance habituelle (ordonnance facultative par défaut) : vendue sans.
            { content: "vendre sans ordonnance", trigger: ".modal-footer .chantrea-sans-ordonnance", run: "click" },
            ProductScreen.selectedOrderlineHas("Amoxicillin 500 mg (test)", "1"),
            // Un seul accord par vente : le second médicament ne le redemande pas.
            ProductScreen.clickDisplayedProduct("Diazepam 5 mg (test)"),
            { content: "pas de second accord", trigger: ".chantrea-delivrance-dialog" },
            { content: "fermer", trigger: ".modal-footer .btn-secondary:contains(Cancel)", run: "click" },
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
