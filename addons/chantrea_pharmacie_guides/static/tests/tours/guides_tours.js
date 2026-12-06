// Lien « Cashier guide » dans le menu ☰ de la caisse (lot 22, D110).
import * as PosHr from "@pos_hr/../tests/tours/utils/pos_hr_helpers";
import * as ProductScreen from "@point_of_sale/../tests/pos/tours/utils/product_screen_util";
import * as Chrome from "@point_of_sale/../tests/pos/tours/utils/chrome_util";
import * as Dialog from "@point_of_sale/../tests/generic_helpers/dialog_util";
import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("ChantreaGuideCaisse", {
    steps: () =>
        [
            Chrome.clickBtn("Open Register"),
            PosHr.loginScreenIsShown(),
            PosHr.login("Dara (caissier test)", "2222"),
            Dialog.confirm("Open Register"),
            ProductScreen.isShown(),
            Chrome.clickMenuButton(),
            {
                content: "lien vers le guide du caissier",
                trigger: ".pos-burger-menu-items .chantrea-guide-caisse:contains(Cashier guide)",
            },
        ].flat(),
});
