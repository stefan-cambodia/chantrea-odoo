// Ticket de la pharmacie : en-tête bilingue (nom khmer et anglais, n° de licence), ordonnances
// et dérogations de la vente, police khmère choisie dans les réglages (D14).
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";

const FAMILLES = { sans: "Chantrea Khmer Sans", serif: "Chantrea Khmer Serif" };

patch(PosStore.prototype, {
    async afterProcessServerData() {
        const resultat = await super.afterProcessServerData(...arguments);
        // Police chargée tant que la caisse est en ligne : le ticket s'imprime ensuite hors ligne.
        const famille = this.config.chantrea_pharmacie_id && FAMILLES[this.config.chantrea_police_ticket];
        if (famille && document.fonts?.load) {
            for (const graisse of ["400", "700"]) {
                document.fonts.load(`${graisse} 12px "${famille}"`, "ឱសថ").catch(() => {});
            }
        }
        return resultat;
    },
});

patch(OrderReceipt.prototype, {
    get chantreaClassePolice() {
        const config = this.order.config;
        return config?.chantrea_pharmacie_id ? `chantrea-police-${config.chantrea_police_ticket || "sans"}` : "";
    },
    get chantreaDelivrances() {
        return this.order.chantrea_delivrance_ids || [];
    },
    chantreaDateOrdonnance(delivrance) {
        const date = delivrance.date_ordonnance;
        return date?.toFormat ? date.toFormat("dd/MM/yyyy") : date || "";
    },
});
