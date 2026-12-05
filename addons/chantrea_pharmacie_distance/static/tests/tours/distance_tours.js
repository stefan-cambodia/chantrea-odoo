// Tour de caisse des commandes à distance (lot 19, D97, D99) : une commande nouvelle préparée puis « prête »,
// une commande payée par KHQR remise (préparation rechargée, paiement vérifié repris).
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as PaymentScreen from "@point_of_sale/../tests/pos/tours/utils/payment_screen_util";
import * as ReceiptScreen from "@point_of_sale/../tests/pos/tours/utils/receipt_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";

function ouvrirCommande(patient, action) {
    return [
        { content: "commandes à distance", trigger: ".chantrea-distance-bouton", run: "click" },
        {
            content: `commande de ${patient}`,
            trigger: `.chantrea-distance .list-group-item:contains(${patient}) [role=button]`,
            run: "click",
        },
        {
            content: action,
            trigger: `.chantrea-distance .list-group-item:contains(${patient}) button:contains(${action})`,
            run: "click",
        },
    ];
}

registry.category("web_tour.tours").add("ChantreaDistance", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            { content: "une nouvelle commande", trigger: ".chantrea-distance-bouton .badge:contains(1)" },
            ...ouvrirCommande("Sophea (tour)", "Prepare"),
            { content: "demande du patient", trigger: ".modal:contains(Paracetamol for my child)" },
            Dialog.confirm("Ok"),
            ProductScreen.clickDisplayedProduct("Paracetamol 500 mg (test)"),
            ProductScreen.clickNumpad("1", "0"),
            ProductScreen.selectedOrderlineHas("Paracetamol 500 mg (test)", "10"),
            { content: "commande prête", trigger: ".chantrea-distance-prete", run: "click" },
            Dialog.confirm("Ok"),
            { content: "montant au patient", trigger: ".o_notification:contains(is ready)" },
            ...ouvrirCommande("Chan (tour)", "Hand over"),
            { content: "paiement KHQR repris", trigger: ".paymentline:contains(KHQR in dollars):contains(0.50)" },
            PaymentScreen.clickValidate(),
            ReceiptScreen.isShown(),
        ].flat(),
});
