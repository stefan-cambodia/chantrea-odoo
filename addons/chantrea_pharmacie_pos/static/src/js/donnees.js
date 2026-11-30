// Délivrances (ordonnances, dérogations) créées par la caisse, comme les lignes de commande :
// identifiées par leur uuid, gardées dans le stockage local hors ligne, envoyées avec la commande.
import { DataServiceOptions } from "@point_of_sale/app/models/data_service_options";
import { patch } from "@web/core/utils/patch";

patch(DataServiceOptions.prototype, {
    get databaseTable() {
        return {
            ...super.databaseTable,
            "chantrea.delivrance": {
                key: "uuid",
                condition: (record) => record.order_id?.canBeRemovedFromIndexedDB,
            },
        };
    },
    get cascadeDeleteModels() {
        return [...super.cascadeDeleteModels, "chantrea.delivrance"];
    },
    get dynamicModels() {
        return [...super.dynamicModels, "chantrea.delivrance"];
    },
});
