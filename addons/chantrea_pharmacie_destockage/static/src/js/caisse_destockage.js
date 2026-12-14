// Déstockage à la caisse (lot 32, D142) : quand la caisse vend un lot en déstockage (lot FEFO posé d'office,
// lot changé, ligne répartie sur les lots suivants, tarif changé), la remise validée par un manager s'applique
// d'office à la ligne, sans code de pharmacien ; une remise en plus suit le plafond et l'accord (D61). Les remises
// en cours sont chargées à l'ouverture (hors ligne comprise) ; le serveur revérifie à la synchronisation.
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import {
    destockageDuLot,
    remiseDestockage,
    remiseLigne,
    remiseSoumiseAccord,
} from "@chantrea_pharmacie_destockage/js/regles_destockage";

const { DateTime } = luxon;

function dateCourte(valeur) {
    if (!valeur) {
        return "";
    }
    const date = typeof valeur === "string" ? DateTime.fromSQL(valeur) : valeur;
    return date?.isValid ? date.toFormat("dd/MM/yyyy") : "";
}

/** Remises de déstockage en cours chargées par la caisse, sous la forme de regles_destockage.js. */
function destockagesCharges(models) {
    return (models["chantrea.destockage"]?.getAll() || []).map((d) => ({
        produitId: d.product_id?.id,
        lot: d.lot_nom,
        prixReduit: d.prix_reduit,
        enregistrement: d,
    }));
}

patch(PosStore.prototype, {
    chantreaAppliquerDestockages(order) {
        for (const line of order?.getOrderlines?.() || []) {
            line.chantreaAppliquerDestockage();
        }
    },

    async addLineToOrder() {
        const line = await super.addLineToOrder(...arguments);
        line?.chantreaAppliquerDestockage?.();
        return line;
    },

    async chantreaRepartirLots(order) {
        const reparties = await super.chantreaRepartirLots(...arguments);
        this.chantreaAppliquerDestockages(order);
        return reparties;
    },
});

patch(PosOrder.prototype, {
    setPricelist() {
        const resultat = super.setPricelist(...arguments);
        if (this.config?.chantrea_pharmacie_id) {
            for (const line of this.getOrderlines()) {
                line.chantreaAppliquerDestockage();
            }
        }
        return resultat;
    },
});

patch(PosOrderline.prototype, {
    /** Remise de déstockage en cours pour le lot de la ligne, ou null. */
    get chantreaDestockage() {
        const lot = this.pack_lot_ids?.[0]?.lot_name;
        if (!this.order_id?.config?.chantrea_pharmacie_id || !(this.qty > 0) || !lot) {
            return null;
        }
        return destockageDuLot(destockagesCharges(this.models), this.product_id?.id, lot)?.enregistrement || null;
    },

    /** Pose (ou retire) la remise de déstockage d'après le lot et le prix actuels de la ligne. */
    chantreaAppliquerDestockage() {
        if (!this.order_id?.config?.chantrea_pharmacie_id || this.order_id.state !== "draft") {
            return;
        }
        const destockage = this.chantreaDestockage;
        const ancienne = this.chantrea_destockage_remise || 0;
        const nouvelle = destockage ? remiseDestockage(this.price_unit, destockage.prix_reduit) : 0;
        if (!ancienne && !nouvelle) {
            return;
        }
        const discount = remiseLigne(this.discount, ancienne, nouvelle);
        const valeurs = {};
        if (discount !== this.discount) {
            valeurs.discount = discount;
        }
        if (nouvelle !== ancienne) {
            valeurs.chantrea_destockage_remise = nouvelle;
        }
        const peremption = nouvelle ? destockage.expiration_date : false;
        if (dateCourte(peremption) !== dateCourte(this.chantrea_destockage_peremption)) {
            valeurs.chantrea_destockage_peremption = peremption || false;
        }
        if (Object.keys(valeurs).length) {
            this.update(valeurs);
        }
    },

    setPackLotLines() {
        const resultat = super.setPackLotLines(...arguments);
        this.chantreaAppliquerDestockage();
        return resultat;
    },

    get chantreaRemiseSoumiseAccord() {
        return remiseSoumiseAccord(this.qty, this.discount, this.chantrea_destockage_remise || 0);
    },

    /** Mention du ticket et de l'écran : « Short expiry −X % » et date de péremption du lot. */
    get chantreaMentionDestockage() {
        if (!(this.chantrea_destockage_remise > 0) || !(this.qty > 0)) {
            return null;
        }
        return {
            remise: Math.round(this.chantrea_destockage_remise),
            peremption: dateCourte(this.chantrea_destockage_peremption),
        };
    },
});

// Avant le contrôle du paiement (accord du pharmacien, D61) : remises de déstockage à jour sur chaque ligne.
patch(OrderPaymentValidation.prototype, {
    async isOrderValid() {
        if (this.pos.chantreaPharmacie) {
            this.pos.chantreaAppliquerDestockages(this.order);
        }
        return super.isOrderValid(...arguments);
    },
});
