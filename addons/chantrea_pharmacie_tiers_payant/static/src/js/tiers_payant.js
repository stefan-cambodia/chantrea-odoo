// Tiers payant à la caisse (lot 17, D85) : le patient choisi, le moyen « Tiers payant » demande au serveur la part
// de l'organisme (lignes couvertes × taux, plafond de la vente, reste du plafond annuel) et la met en paiement ; le
// patient paie le reste. Plusieurs cartes : la caisse demande laquelle. Hors ligne : le taux et le plafond de la vente
// seulement, la vente est revérifiée par le serveur.
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { ConnectionLostError } from "@web/core/network/rpc";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { partHorsLigne, plafondAnnuelHorsLigne } from "@chantrea_pharmacie_tiers_payant/js/regles_tiers";

// Reste du plafond annuel de chaque carte (lot 37, D157) : chargé avec le patient, rechargé toutes les 5 minutes,
// jamais affiché ; sert seulement hors ligne.
patch(PosStore.prototype, {
    chantreaDemandeInstantane() {
        const demande = super.chantreaDemandeInstantane(...arguments);
        demande.patients = this.models["res.partner"].filter((p) => p.chantrea_adhesions_pos?.length).map((p) => p.id);
        return demande;
    },

    chantreaApresInstantane(instantane) {
        super.chantreaApresInstantane(...arguments);
        if (instantane.chantrea_restes_tiers) {
            this.chantreaRestesTiers = instantane.chantrea_restes_tiers;
        }
    },

    chantreaResteTiers(carte) {
        const restes = this.chantreaRestesTiers;
        return restes && String(carte.id) in restes ? restes[String(carte.id)] : carte.reste;
    },

    /** Parts de l'organisme des ventes payées sur cette carte que le reste ne compte pas encore. */
    chantreaPrisSurCarte(carte) {
        return this.chantreaVentesNonComptees(true)
            .filter((order) => order.chantrea_carte === carte.id)
            .flatMap((order) => order.payment_ids || [])
            .filter((p) => p.payment_method_id?.chantrea_tiers_payant && !p.is_change)
            .reduce((total, p) => total + (p.amount || 0), 0);
    },
});

patch(PaymentScreen.prototype, {
    async addNewPaymentLine(paymentMethod) {
        if (!paymentMethod.chantrea_tiers_payant || !this.pos.chantreaPharmacie) {
            return super.addNewPaymentLine(...arguments);
        }
        const order = this.currentOrder;
        const patient = order.getPartner();
        const alerte = (body) => this.dialog.add(AlertDialog, { title: _t("Third-party payer"), body });
        const cartes = patient?.chantrea_adhesions_pos || [];
        if (!cartes.length) {
            alerte(
                patient
                    ? _t("%s has no valid third-party payer card. Record it on the patient's form.", patient.name)
                    : _t("Choose the patient first: their third-party payer card is on their form.")
            );
            return false;
        }
        if (this.paymentLines.some((l) => l.payment_method_id.chantrea_tiers_payant)) {
            alerte(_t("The third-party part is already in the payments."));
            return false;
        }
        let carte = cartes[0];
        if (cartes.length > 1) {
            carte = await makeAwaitable(this.dialog, SelectionPopup, {
                title: _t("Which card?"),
                list: cartes.map((c) => ({ id: c.id, label: `${c.tiers} – ${c.numero}`, item: c })),
            });
            if (!carte) {
                return false;
            }
        }
        const lignes = order.getOrderlines().map((line) => ({
            product_id: line.product_id.id,
            montant: line.priceIncl,
            ordonnance: line.chantrea_delivrance_id?.type === "ordonnance",
        }));
        let part;
        try {
            part = await this.pos.data.call("chantrea.adhesion", "chantrea_part_tiers", [
                [carte.id],
                lignes,
                this.pos.config.id,
            ]);
        } catch (error) {
            if (!(error instanceof ConnectionLostError)) {
                throw error;
            }
            // Hors ligne : règles de l'organisme chargées avec la caisse, sans le plafond annuel.
            const tiers = this.pos.models["chantrea.tiers.payant"].get(carte.tiers_id);
            part = partHorsLigne(tiers, lignes, (id) => this.pos.models["product.product"].get(id));
            const annuel = plafondAnnuelHorsLigne(
                part.montant,
                this.pos.chantreaResteTiers(carte),
                this.pos.chantreaPrisSurCarte(carte)
            );
            part.montant = annuel.montant;
            part.motifs = [
                annuel.atteint
                    ? _t("Offline: the yearly limit of this card is reached; the server checks it again.")
                    : _t("Offline: the yearly limit is checked when the sale reaches the server."),
            ];
        }
        const montant = order.currency.round(Math.min(part.montant, order.remainingDue));
        if (montant <= 0) {
            alerte(
                [_t("Nothing of this sale is covered by %s.", carte.tiers), ...(part.motifs || [])].join("\n")
            );
            return false;
        }
        if (!(await super.addNewPaymentLine(...arguments))) {
            return false;
        }
        const ligne = this.paymentLines.at(-1);
        ligne.setAmount(montant);
        this.numberBuffer.set(montant.toString());
        order.update({ chantrea_carte: carte.id }); // la carte choisie : le serveur la retrouve et la vérifie
        if (part.motifs?.length) {
            alerte(part.motifs.join("\n"));
        }
        return true;
    },
});
