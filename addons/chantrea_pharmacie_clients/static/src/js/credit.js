// Ventes à crédit au compte client (D67, D68) : réservées aux clients pros autorisés ; au-delà du plafond
// ou avec une facture en retard, accord d'un pharmacien (code vérifié par le serveur, D43).
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import { AccordDialog } from "@chantrea_pharmacie_pos/js/accord_dialog";
import { motifsCredit } from "@chantrea_pharmacie_clients/js/regles_credit";

// Tarif du client pro (D67) : chargé par la caisse, hors des tarifs au choix, appliqué à son choix.
patch(PosOrder.prototype, {
    updatePricelistAndFiscalPosition(newPartner) {
        super.updatePricelistAndFiscalPosition(...arguments);
        const tarif = newPartner?.chantrea_client_pro && newPartner.chantrea_tarif_id;
        if (newPartner?.chantrea_client_pro && tarif?.chantrea_tarif_pro && (!this.config.use_presets || !this.preset_id?.pricelist_id)) {
            this.setPricelist(tarif);
        }
    },
});

patch(OrderPaymentValidation.prototype, {
    async isOrderValid(isForceValidate) {
        const order = this.order;
        const pos = this.pos;
        const credit = order.payment_ids
            .filter((p) => p.payment_method_id?.type === "pay_later" && !p.is_change)
            .reduce((total, p) => total + p.amount, 0);
        if (pos.chantreaPharmacie && credit > 0) {
            const client = order.getPartner();
            if (!client?.chantrea_credit_autorise) {
                pos.dialog.add(AlertDialog, {
                    title: _t("Credit sale"),
                    body: client
                        ? _t("%s is not allowed credit: only professional customers with a credit limit, set by a pharmacies manager.", client.name)
                        : _t("Choose the professional customer who buys on credit."),
                });
                return false;
            }
            // Accord du pharmacien redemandé si le crédit dépasse le montant qu'il a approuvé (audit du lot 16).
            const approuve = parseFloat(order.chantrea_credit_plafond || "-1");
            if (!order.chantrea_credit_employe_id || credit > approuve + 0.005) {
                // Dette à jour si la caisse est en ligne ; sinon celle chargée avec le client.
                let situation = {
                    plafond: client.chantrea_plafond_credit,
                    dette: client.chantrea_dette,
                    retard: client.chantrea_retard_jours,
                };
                try {
                    situation = await pos.data.call("res.partner", "chantrea_situation_credit", [[client.id]]);
                } catch {
                    // hors ligne
                }
                const motifs = motifsCredit({
                    ...situation,
                    credit,
                    retardMax: pos.config.chantrea_credit_retard_max,
                }).map((m) =>
                    m.type === "plafond"
                        ? _t("Credit limit of %(limit)s exceeded: %(owed)s owed plus %(sale)s on this sale.", {
                              limit: pos.env.utils.formatCurrency(m.plafond),
                              owed: pos.env.utils.formatCurrency(m.dette),
                              sale: pos.env.utils.formatCurrency(m.credit),
                          })
                        : _t("Invoice overdue by %s days.", m.retard)
                );
                if (motifs.length) {
                    const contexte = pos.chantreaContexteValidation();
                    if (!contexte.pharmaciens.length) {
                        pos.dialog.add(AlertDialog, { title: _t("Credit sale"), body: motifs.join("\n") });
                        return false;
                    }
                    const plafond = credit.toFixed(2);
                    const accord = await makeAwaitable(pos.dialog, AccordDialog, {
                        ...contexte,
                        details: motifs,
                        uuid: order.uuid,
                        objet: "credit",
                        plafond,
                    });
                    if (!accord) {
                        return false;
                    }
                    order.update({
                        chantrea_credit_employe_id: accord.pharmacien,
                        chantrea_credit_jeton: accord.jeton || false,
                        chantrea_credit_motif: accord.motif,
                        chantrea_credit_plafond: plafond,
                    });
                }
            }
        }
        if (pos.chantreaPharmacie && credit > 0) {
            // Facturation du crédit (D69) : tout de suite, ou regroupée le 1er du mois.
            order.setToInvoice(pos.config.chantrea_credit_facturation === "vente");
        }
        return super.isOrderValid(...arguments);
    },
});
