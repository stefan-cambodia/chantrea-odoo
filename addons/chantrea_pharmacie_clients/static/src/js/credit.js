// Ventes à crédit au compte client (D67, D68) : réservées aux clients pros autorisés ; au-delà du plafond
// ou avec une facture en retard, accord d'un pharmacien (code vérifié par le serveur, D43).
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import { AccordDialog } from "@chantrea_pharmacie_pos/js/accord_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ConnectionLostError } from "@web/core/network/rpc";
import { motifsCreditHorsLigne } from "@chantrea_pharmacie_clients/js/regles_credit";

// Crédit encore disponible des clients pros (lot 37, D158) : chargé avec le client, rechargé toutes les 5 minutes,
// jamais affiché ; sert seulement hors ligne.
patch(PosStore.prototype, {
    chantreaDemandeInstantane() {
        const demande = super.chantreaDemandeInstantane(...arguments);
        const clients = this.models["res.partner"].map((p) => p.chantrea_credit_pos?.client).filter(Boolean);
        demande.clients = [...new Set(clients)];
        return demande;
    },

    chantreaApresInstantane(instantane) {
        super.chantreaApresInstantane(...arguments);
        if (instantane.chantrea_credits) {
            this.chantreaCredits = instantane.chantrea_credits;
        }
    },

    /** Motifs d'accord d'une vente à crédit faite hors ligne. */
    chantreaMotifsCreditHorsLigne(client, credit) {
        const cle = client.chantrea_credit_pos?.client;
        if (!cle) {
            return [{ type: "hors_ligne" }];
        }
        const situation = this.chantreaCredits?.[String(cle)] || client.chantrea_credit_pos;
        const pris = this.chantreaVentesNonComptees(true)
            .filter((order) => order.partner_id?.chantrea_credit_pos?.client === cle)
            .flatMap((order) => order.payment_ids || [])
            .filter((p) => p.payment_method_id?.type === "pay_later" && !p.payment_method_id.chantrea_tiers_payant && !p.is_change)
            .reduce((total, p) => total + (p.amount || 0), 0);
        return motifsCreditHorsLigne(situation, credit, pris);
    },
});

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
            // Le tiers payant (lot 17) est aussi un compte client, mais la créance est sur l'organisme.
            .filter((p) => p.payment_method_id?.type === "pay_later" && !p.payment_method_id.chantrea_tiers_payant && !p.is_change)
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
                // Le serveur dit si le crédit passe ; ses montants ne sont montrés qu'à un pharmacien (R8, audit du
                // lot 16). Hors ligne : crédit disponible gardé caché par la caisse (D158), accord au-delà.
                let situation;
                try {
                    situation = await pos.data.call("res.partner", "chantrea_situation_credit", [[client.id], credit]);
                } catch (error) {
                    // Coupure seulement : une autre erreur du serveur demande l'accord, comme avant.
                    situation = {
                        motifs:
                            error instanceof ConnectionLostError
                                ? pos.chantreaMotifsCreditHorsLigne(client, credit)
                                : [{ type: "hors_ligne" }],
                    };
                }
                const montant = (valeur) => pos.env.utils.formatCurrency(valeur);
                const motifs = situation.motifs.map((m) => {
                    if (m.type === "hors_ligne") {
                        return _t("The till is offline: the customer's debt cannot be checked.");
                    }
                    if (m.type === "retard") {
                        return m.retard !== undefined
                            ? _t("Invoice overdue by %s days.", m.retard)
                            : _t("An invoice of this customer is overdue.");
                    }
                    return m.dette !== undefined
                        ? _t("Credit limit of %(limit)s exceeded: %(owed)s owed plus %(sale)s on this sale.", {
                              limit: montant(m.plafond),
                              owed: montant(m.dette),
                              sale: montant(m.credit),
                          })
                        : _t("This sale goes over the customer's credit limit.");
                });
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
