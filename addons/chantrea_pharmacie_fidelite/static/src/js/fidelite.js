// Fidélité hors médicaments (D70) : les lignes de médicaments ne rapportent pas de points et ne sont pas
// remisées par une récompense ; les clients pros (tarif négocié) n'accumulent pas de points.
import { patch } from "@web/core/utils/patch";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";

function estMedicament(line) {
    return Boolean(line.order_id?.config?.chantrea_pharmacie_id && line.product_id?.product_tmpl_id?.chantrea_medicament);
}

patch(PosOrder.prototype, {
    isLineValidForLoyaltyPoints(line) {
        return !estMedicament(line) && super.isLineValidForLoyaltyPoints(...arguments);
    },
    _programIsApplicable(program) {
        if (program.program_type === "loyalty" && this.config?.chantrea_pharmacie_id && this.getPartner()?.chantrea_client_pro) {
            return false;
        }
        return super._programIsApplicable(...arguments);
    },
});

patch(PosOrderline.prototype, {
    isDiscountable() {
        // Remises « sur la commande » des programmes : jamais sur un médicament (pos_discount n'est pas installé
        // dans les pharmacies ; les remises de ligne du pavé ne passent pas par ici).
        return !estMedicament(this) && super.isDiscountable(...arguments);
    },
});
