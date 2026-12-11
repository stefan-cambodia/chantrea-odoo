// Tickets abandonnés (lot 25, D123) : un ticket supprimé à la caisse avec des articles, ou avec des lignes déjà
// effacées, n'est pas perdu. Il devient une vente annulée envoyée au serveur par la file de la caisse : tout de suite
// en ligne, au retour du réseau sinon. Produits, quantités, montant, heure et employé (pos_hr) restent sur la vente.
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

const { DateTime } = luxon;

patch(PosStore.prototype, {
    chantreaAbandonAJournaliser(order) {
        if (!this.config.chantrea_pharmacie_id || !order || order.finalized || order.chantrea_abandon) {
            return false;
        }
        const effacees = order.chantrea_lignes_effacees && order.chantrea_lignes_effacees !== "[]";
        return Boolean(order.lines.length || effacees);
    },

    chantreaMarquerAbandon(order) {
        order.chantrea_abandon = true;
        order.chantrea_abandon_le = DateTime.now();
        order.state = "cancel";
        this.addPendingOrder([order.id]);
    },

    /** Suppression à l'écran (bouton de la caisse, liste des tickets) : le ticket quitte l'écran mais reste dans
     *  la file jusqu'à ce que le serveur l'ait reçu. */
    async onDeleteOrder(order) {
        if (!this.chantreaAbandonAJournaliser(order)) {
            return super.onDeleteOrder(...arguments);
        }
        if (!(await this.beforeDeleteOrder(order))) {
            return false;
        }
        for (const line of order.lines) {
            const rendue = line.refunded_orderline_id;
            if (rendue?.order_id) {
                delete rendue.order_id.uiState?.lineToRefund?.[rendue.uuid];
            }
        }
        this.chantreaMarquerAbandon(order);
        order.uiState.displayed = false;
        // Hors ligne, syncAllOrders rend une erreur sans lever : la vente attend dans la file.
        this.syncAllOrders({ orders: [order], force: true }).catch(() => {});
        await this.afterOrderDeletion();
        return true;
    },

    /** Autres suppressions (« Cancel Orders » à la clôture) : le ticket part au serveur avant d'être effacé. */
    async _onBeforeDeleteOrder(order) {
        if (this.chantreaAbandonAJournaliser(order)) {
            this.chantreaMarquerAbandon(order);
            await this.syncAllOrders({ orders: [order], force: true });
        }
        return super._onBeforeDeleteOrder(...arguments);
    },

    shouldCreatePendingOrder(order) {
        return super.shouldCreatePendingOrder(...arguments) || Boolean(order.chantrea_abandon);
    },
});
