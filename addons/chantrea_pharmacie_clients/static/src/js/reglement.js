// Règlement des dettes d'un client pro à la caisse (lot 30, D134 à D137) : le serveur liste ses factures impayées
// (toutes les pharmacies) et ses ventes à crédit pas encore facturées ; le caissier coche ce qui est payé (les plus
// anciennes d'abord, la dernière en partie). Le ticket ne vend rien : un paiement négatif sur le « Customer
// Account » compense l'argent reçu (espèces, KHQR) ; à la clôture, le serveur lettre le crédit sur les factures.
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { Dialog } from "@web/core/dialog/dialog";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import { repartirReglement, erreurReglement } from "@chantrea_pharmacie_clients/js/regles_reglement";

export class ReglementDialog extends Component {
    static template = "chantrea_pharmacie_clients.ReglementDialog";
    static components = { Dialog };
    static props = { client: Object, dettes: Object, getPayload: Function, close: Function };

    setup() {
        // Toutes les dettes cochées d'office (les plus anciennes en tête) : le caissier décoche ce qui n'est pas payé.
        const choisies = Object.fromEntries(this.props.dettes.lignes.map((dette) => [dette.id, true]));
        this.etat = useState({ choisies, montant: this.props.dettes.total.toFixed(2), saisi: false });
    }

    get lignes() {
        return this.props.dettes.lignes;
    }

    get choisies() {
        return this.lignes.filter((dette) => this.etat.choisies[dette.id]);
    }

    get maximum() {
        return Math.round(this.choisies.reduce((total, dette) => total + dette.reste, 0) * 100) / 100;
    }

    get montant() {
        return parseFloat(String(this.etat.montant).replace(",", ".")) || 0;
    }

    get repartition() {
        return Object.fromEntries(repartirReglement(this.choisies, this.montant).map((part) => [part.id, part]));
    }

    get erreur() {
        const erreur = erreurReglement(this.choisies, this.montant);
        return {
            aucune: _t("Tick at least one invoice."),
            montant: _t("Type the amount the customer pays."),
            trop: _t("At most %s for the invoices ticked: no advance payment.", this.format(this.maximum)),
        }[erreur];
    }

    format(montant) {
        return this.env.utils.formatCurrency(montant);
    }

    basculer(dette) {
        this.etat.choisies[dette.id] = !this.etat.choisies[dette.id];
        this.etat.montant = this.maximum.toFixed(2);
    }

    confirmer() {
        if (this.erreur) {
            return;
        }
        const parts = repartirReglement(this.choisies, this.montant);
        this.props.getPayload({
            ids: this.choisies.map((dette) => dette.id),
            montant: this.montant,
            recu: {
                lignes: parts,
                reste_total: Math.round((this.props.dettes.total - this.montant) * 100) / 100,
            },
        });
        this.props.close();
    }
}

/** Le moyen « Customer Account » de la caisse (pas celui du tiers payant, lot 17). */
function moyenCompteClient(pos) {
    return pos.config.payment_method_ids.find(
        (methode) => methode.type === "pay_later" && !methode.chantrea_tiers_payant
    );
}

patch(PosStore.prototype, {
    async chantreaReglerDette() {
        const order = this.getOrder();
        const client = order?.getPartner();
        const alerte = (body) => this.dialog.add(AlertDialog, { title: _t("Settle a debt"), body });
        if (!client?.chantrea_client_pro) {
            return alerte(_t("Choose the professional customer who pays first (Customer button)."));
        }
        if (order.getOrderlines().length || order.payment_ids.length) {
            return alerte(_t("Settle a debt on an empty ticket: open a new ticket first."));
        }
        const methode = moyenCompteClient(this);
        if (!methode) {
            return alerte(_t("This till has no « Customer Account » payment method."));
        }
        let dettes;
        try {
            dettes = await this.data.call("res.partner", "chantrea_dettes_a_regler", [[client.id], this.config.id]);
        } catch (erreur) {
            return alerte(
                erreur.data?.message ||
                    _t("The till is offline: debts are read on the server, settle them once the network is back.")
            );
        }
        if (!dettes.lignes.length) {
            return alerte(_t("%s owes nothing.", client.name));
        }
        const choix = await makeAwaitable(this.dialog, ReglementDialog, { client, dettes });
        if (!choix) {
            return;
        }
        order.update({
            chantrea_reglement: true,
            chantrea_reglement_factures: choix.ids.join(","),
            chantrea_reglement_recu: JSON.stringify(choix.recu),
        });
        order.setToInvoice(false);
        const resultat = order.addPaymentline(methode);
        if (resultat.status) {
            resultat.data.setAmount(-choix.montant);
        }
        await this.pay();
    },

    async addLineToCurrentOrder() {
        if (this.getOrder()?.chantrea_reglement) {
            this.dialog.add(AlertDialog, {
                title: _t("Settle a debt"),
                body: _t("A debt payment sells nothing: finish it, then sell on a new ticket."),
            });
            return;
        }
        return super.addLineToCurrentOrder(...arguments);
    },
});

// Un règlement n'a pas d'article : il passe quand même à l'écran de paiement (le natif exige un article).
patch(PosOrder.prototype, {
    canPay() {
        return super.canPay(...arguments) || Boolean(this.chantrea_reglement);
    },
});

patch(ControlButtons.prototype, {
    get chantreaReglementPossible() {
        return Boolean(this.pos.config.chantrea_pharmacie_id && this.currentOrder?.getPartner()?.chantrea_client_pro);
    },
});

// Le paiement négatif du compte client est ce qui est réglé : ni effacé ni modifié à l'écran de paiement.
function estCompensation(order, ligne) {
    return order?.chantrea_reglement && ligne?.payment_method_id?.type === "pay_later" && !ligne.payment_method_id.chantrea_tiers_payant;
}

patch(PaymentScreen.prototype, {
    deletePaymentLine(uuid) {
        const ligne = this.paymentLines.find((l) => l.uuid === uuid);
        if (estCompensation(this.currentOrder, ligne)) {
            return;
        }
        return super.deletePaymentLine(...arguments);
    },
    updateSelectedPaymentline(amount = false) {
        if (estCompensation(this.currentOrder, this.selectedPaymentLine)) {
            return;
        }
        return super.updateSelectedPaymentline(...arguments);
    },
});

// Odoo coche « facturer » pour un client société, et refuse alors un ticket sans article : un règlement n'est
// jamais facturé (le serveur l'impose aussi).
patch(OrderPaymentValidation.prototype, {
    async isOrderValid() {
        if (this.order.chantrea_reglement) {
            this.order.setToInvoice(false);
        }
        return super.isOrderValid(...arguments);
    },
});

patch(OrderReceipt.prototype, {
    get chantreaReglement() {
        if (!this.order.chantrea_reglement) {
            return null;
        }
        try {
            const recu = JSON.parse(this.order.chantrea_reglement_recu || "null");
            return recu && Array.isArray(recu.lignes) ? recu : null;
        } catch {
            return null;
        }
    },
    chantreaNomDette(ligne) {
        return ligne.id ? ligne.nom : this.chantreaTr("Credit sales not yet invoiced");
    },
});
