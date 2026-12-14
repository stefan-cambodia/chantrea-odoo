// Commandes à distance à la caisse (lot 19, D97 à D100) : liste des commandes de la pharmacie, préparation
// dans un ticket (tous les contrôles du comptoir), « Prête » qui enregistre la préparation au serveur et vide
// le ticket, remise qui recharge la préparation et reprend le paiement KHQR déjà vérifié.
import { Component, onWillStart, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { Dialog } from "@web/core/dialog/dialog";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { ask } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { posologieDe } from "@chantrea_pharmacie_pos/js/regles";
import { valeursPosologie } from "@chantrea_pharmacie_pos/js/posologie";
import { refusDistance } from "@chantrea_pharmacie_distance/js/regles_distance";

const MODELE = "chantrea.commande.distance";
const INTERVALLE = 60000;

export class CommandesDistanceDialog extends Component {
    static template = "chantrea_pharmacie_distance.CommandesDistanceDialog";
    static components = { Dialog };
    static props = { close: Function };

    setup() {
        this.pos = usePos();
        this.etat = useState({ commandes: [], chargement: true, ouverte: null });
        onWillStart(() => this.charger());
    }

    async charger() {
        this.etat.chargement = true;
        try {
            this.etat.commandes = await this.pos.data.call(MODELE, "chantrea_caisse_liste", [this.pos.config.id]);
        } finally {
            this.etat.chargement = false;
        }
    }

    basculer(commande) {
        this.etat.ouverte = this.etat.ouverte === commande.id ? null : commande.id;
    }

    format(montant) {
        return this.env.utils.formatCurrency(montant);
    }

    /** Action proposée selon l'état et le paiement (D100). */
    actions(commande) {
        const actions = [];
        if (["nouvelle", "preparation"].includes(commande.state) || (commande.state === "prete" && !commande.paye)) {
            actions.push({ cle: "preparer", libelle: commande.state === "prete" ? _t("Prepare again") : _t("Prepare") });
        }
        if (commande.state === "prete" && (commande.mode === "retrait" || commande.paye)) {
            actions.push({
                cle: "remettre",
                libelle: commande.mode === "retrait" ? _t("Hand over") : _t("Hand over to the driver"),
            });
        }
        if (commande.state === "prete" && commande.mode !== "retrait" && !commande.paye) {
            actions.push({ cle: "en_route", libelle: _t("Out for delivery") });
        }
        if (commande.state === "en_route" && !commande.paye) {
            actions.push({ cle: "remettre", libelle: _t("Cash in (driver back)") });
        }
        if (commande.state === "en_route" && commande.paye) {
            actions.push({ cle: "livree", libelle: _t("Delivered") });
        }
        return actions;
    }

    async agir(commande, cle) {
        try {
            if (cle === "preparer") {
                const donnees = await this.pos.data.call(MODELE, "chantrea_caisse_preparer", [[commande.id]]);
                this.props.close();
                await this.pos.chantreaOuvrirPreparation(donnees);
            } else if (cle === "remettre") {
                this.props.close();
                await this.pos.chantreaOuvrirRemise(commande);
            } else if (cle === "en_route") {
                await this.pos.data.call(MODELE, "chantrea_caisse_en_route", [[commande.id]]);
                await this.charger();
            } else if (cle === "livree") {
                await this.pos.data.call(MODELE, "chantrea_caisse_livree", [[commande.id]]);
                await this.charger();
            }
        } catch (erreur) {
            this.pos.dialog.add(AlertDialog, {
                title: commande.name,
                body: erreur.data?.message || String(erreur),
            });
        }
        this.pos.chantreaDistanceCompter();
    }
}

patch(PosStore.prototype, {
    async afterProcessServerData() {
        const resultat = await super.afterProcessServerData(...arguments);
        this.chantreaDistance = { nouvelles: 0 };
        if (this.config.chantrea_pharmacie_id) {
            this.chantreaDistanceCompter();
            setInterval(() => this.chantreaDistanceCompter(), INTERVALLE);
        }
        return resultat;
    },

    async chantreaDistanceCompter() {
        try {
            this.chantreaDistance.nouvelles = await this.data.call(MODELE, "chantrea_caisse_compte", [this.config.id]);
        } catch {
            // Hors ligne : le compteur garde sa dernière valeur.
        }
    },

    async chantreaNouveauTicket(commande) {
        const order = this.addNewOrder();
        const [patient] = await this.data.read("res.partner", [commande.partner_id]);
        if (patient) {
            order.setPartner(patient);
        }
        order.chantrea_commande_distance = commande.id;
        order.chantreaDistance = commande;
        return order;
    },

    /** Ticket de préparation : le pharmacien ajoute les médicaments avec les contrôles habituels. */
    async chantreaOuvrirPreparation(commande) {
        await this.chantreaNouveauTicket(commande);
        this.dialog.add(AlertDialog, {
            title: _t("Prepare %s", commande.name),
            body: [
                commande.patient + (commande.telephone ? ` — ${commande.telephone}` : ""),
                commande.mode_libelle + (commande.zone ? ` (${commande.zone})` : ""),
                commande.demande || _t("No text: see the photos."),
                commande.pieces.length ? _t("%s photo(s) or document(s): see the order.", commande.pieces.length) : "",
                _t("Add the medicines, then press « Order ready »."),
            ]
                .filter(Boolean)
                .join("\n"),
        });
    },

    /** « Prête » : la préparation part au serveur (prix, lots, posologie, alertes) et le ticket est vidé. */
    async chantreaCommandePrete(order) {
        const lignes = order.getOrderlines().map((ligne) => ({
            product_id: ligne.product_id.id,
            qty: ligne.qty,
            price_unit: ligne.price_unit,
            discount: ligne.discount || 0,
            lot: ligne.pack_lot_ids?.[0]?.lot_name || "",
            alertes: ligne.chantrea_alertes || "",
            posologie: valeursPosologie(posologieDe(ligne)),
        }));
        const commande = await this.data.call(MODELE, "chantrea_caisse_prete", [
            [order.chantrea_commande_distance],
            lignes,
            this.config.id,
        ]);
        this.removeOrder(order);
        this.addNewOrder();
        this.notification.add(
            commande.khqr_md5
                ? _t("%(name)s is ready: %(amount)s and the KHQR code are sent to the patient.", {
                      name: commande.name,
                      amount: this.env.utils.formatCurrency(commande.montant),
                  })
                : _t("%(name)s is ready: %(amount)s to pay at handover.", {
                      name: commande.name,
                      amount: this.env.utils.formatCurrency(commande.montant),
                  }),
            { type: "success" }
        );
        this.chantreaDistanceCompter();
    },

    /** Remise : la préparation revient en ticket (lots revérifiés), frais de livraison, paiement KHQR repris. */
    async chantreaOuvrirRemise(commande) {
        const order = await this.chantreaNouveauTicket(commande);
        const absents = [];
        for (const ligne of commande.lignes) {
            let produit = this.models["product.product"].get(ligne.product_id);
            if (!produit) {
                [produit] = await this.data.read("product.product", [ligne.product_id]);
            }
            if (!produit) {
                absents.push(String(ligne.product_id));
                continue;
            }
            const vals = {
                product_tmpl_id: produit.product_tmpl_id,
                product_id: produit,
                qty: ligne.qty,
                price_unit: ligne.price_unit,
            };
            const options = ligne.lot ? { code: { type: "lot", code: ligne.lot }, merge: false } : { merge: false };
            const nouvelle = await this.addLineToOrder(vals, order, options, false);
            if (!nouvelle) {
                absents.push(produit.display_name);
                continue;
            }
            if (ligne.discount) {
                nouvelle.setDiscount(ligne.discount);
            }
            // Posologie seulement : jamais un prix ni un autre champ de la ligne (audit du lot 20, D6).
            const posologie = Object.fromEntries(
                Object.entries(ligne.posologie || {}).filter(([cle]) => cle.startsWith("chantrea_poso_"))
            );
            if (Object.keys(posologie).length) {
                nouvelle.update(posologie);
            }
            if (ligne.alertes && !nouvelle.chantrea_alertes) {
                nouvelle.update({ chantrea_alertes: ligne.alertes });
            }
        }
        const frais = this.config.chantrea_frais_livraison_id;
        if (commande.mode !== "retrait" && commande.frais > 0 && frais) {
            await this.addLineToOrder(
                { product_tmpl_id: frais.product_tmpl_id, product_id: frais, qty: 1, price_unit: commande.frais },
                order,
                { merge: false },
                false
            );
        }
        if (absents.length) {
            this.dialog.add(AlertDialog, {
                title: _t("Not added"),
                body: _t("These lines could not be added (lot sold or expired since the preparation?): %s", absents.join(", ")),
            });
        }
        if (commande.paye) {
            const methode = this.models["pos.payment.method"].get(commande.khqr_methode_id);
            if (!methode) {
                this.dialog.add(AlertDialog, {
                    title: commande.name,
                    body: _t("The KHQR payment method of this order is not on this till: add the payment by hand."),
                });
                return;
            }
            const resultat = order.addPaymentline(methode);
            if (resultat.status) {
                const paiement = resultat.data;
                paiement.setAmount(Math.min(commande.khqr_montant, order.totalDue));
                paiement.chantrea_khqr_md5 = commande.khqr_md5;
                paiement.handlePaymentResponse(true);
            }
            await this.pay();
        }
    },
});

patch(ControlButtons.prototype, {
    setup() {
        super.setup(...arguments);
        this.chantreaDistance = useState(this.pos.chantreaDistance || { nouvelles: 0 });
    },
    get chantreaDistanceActive() {
        return Boolean(this.pos.config.chantrea_pharmacie_id);
    },
    get chantreaPreparationEnCours() {
        const order = this.currentOrder;
        return Boolean(order?.chantrea_commande_distance && order.chantreaDistance?.state === "preparation");
    },
    chantreaOuvrirCommandes() {
        this.dialog.add(CommandesDistanceDialog, {});
    },
    async chantreaCommandePrete() {
        const order = this.currentOrder;
        if (!order.getOrderlines().length) {
            this.dialog.add(AlertDialog, { title: _t("Order ready"), body: _t("The ticket is empty.") });
            return;
        }
        const confirme = await ask(this.dialog, {
            title: _t("Order ready"),
            body: _t("Save the preparation of %s and send the amount to the patient?", order.chantreaDistance.name),
        });
        if (!confirme) {
            return;
        }
        try {
            await this.pos.chantreaCommandePrete(order);
        } catch (erreur) {
            this.dialog.add(AlertDialog, {
                title: order.chantreaDistance.name,
                body: erreur.data?.message || String(erreur),
            });
        }
    },
});

// Règle des ordonnances à distance (D98) au moment d'ajouter un médicament à une préparation.
patch(PosStore.prototype, {
    async chantreaAjouterMedicament(vals, order, opts, configure) {
        const commande = order?.chantreaDistance;
        const modele = this.chantreaModele(vals);
        if (commande?.state === "preparation" && order.chantrea_commande_distance && modele?.chantrea_medicament) {
            const refus = refusDistance(
                modele.chantrea_delivrance,
                this.config.chantrea_distance_regle,
                commande.ordonnance_verifiee
            );
            if (refus === "aucune" || refus === "stupefiant") {
                this.dialog.add(AlertDialog, {
                    title: _t("Remote order"),
                    body:
                        refus === "aucune"
                            ? _t("%s needs a prescription: not sold remotely.", modele.display_name)
                            : _t("%s is a narcotic: never sold remotely, the patient must come in person.", modele.display_name),
                });
                return;
            }
            if (refus === "photo") {
                this.notification.add(
                    _t("%s needs a prescription: a pharmacist must check the prescription photo before « Order ready ».", modele.display_name),
                    { type: "warning" }
                );
            }
        }
        return super.chantreaAjouterMedicament(...arguments);
    },
});

// Lots mis de côté pour une commande prête (lot 34, D150) : le serveur les déduit du stock de la caisse ; le ticket
// de cette commande (remise, nouvelle préparation) retrouve les siens.
patch(PosStore.prototype, {
    async chantreaLotsEnStock(product) {
        const lots = await super.chantreaLotsEnStock(...arguments);
        const commande = this.getOrder()?.chantreaDistance;
        if (!commande || !["prete", "en_route"].includes(commande.state)) {
            return lots;
        }
        const resultat = lots.map((lot) => ({ ...lot }));
        for (const ligne of commande.lignes || []) {
            if (ligne.product_id !== product.id || !ligne.lot) {
                continue;
            }
            const lot = resultat.find((l) => l.name === ligne.lot);
            if (lot) {
                lot.product_qty = (lot.product_qty || 0) + ligne.qty;
                continue;
            }
            const connu = this.chantreaLotConnu(product, ligne.lot);
            resultat.push({
                id: connu?.id,
                name: ligne.lot,
                expiration_date: connu?.expiration_date || false,
                product_qty: ligne.qty,
                chantrea_rappele: connu?.chantrea_rappele || false,
            });
        }
        return resultat;
    },
});
