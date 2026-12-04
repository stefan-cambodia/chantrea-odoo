// Posologie structurée (D63) : fenêtre « Posology » sur la ligne sélectionnée, préremplie par la
// posologie habituelle du médicament ; phrases fixes en khmer et en anglais (regles.js).
import { Component, useState } from "@odoo/owl";
import { patch } from "@web/core/utils/patch";
import { Dialog } from "@web/core/dialog/dialog";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { MOMENTS, REPAS, UNITES_PRISE, phrasePosologie, posologieDe } from "@chantrea_pharmacie_pos/js/regles";

/** Champs chantrea_poso_* d'une posologie, pour une ligne de vente. */
export function valeursPosologie(poso) {
    return {
        chantrea_poso_quantite: Number(poso.quantite) || 0,
        chantrea_poso_unite: poso.unite || false,
        chantrea_poso_matin: Boolean(poso.matin),
        chantrea_poso_midi: Boolean(poso.midi),
        chantrea_poso_soir: Boolean(poso.soir),
        chantrea_poso_coucher: Boolean(poso.coucher),
        chantrea_poso_repas: poso.repas || false,
        chantrea_poso_duree: parseInt(poso.duree, 10) || 0,
        chantrea_poso_note: (poso.note || "").trim(),
    };
}

/** Posologie habituelle du médicament recopiée sur une ligne qui n'en a pas encore. */
export function appliquerPosologieHabituelle(ligne) {
    const modele = ligne?.product_id?.product_tmpl_id;
    if (!modele?.chantrea_medicament) {
        return;
    }
    const actuelle = posologieDe(ligne);
    if (phrasePosologie(actuelle, "en")) {
        return;
    }
    const habituelle = posologieDe(modele);
    if (phrasePosologie(habituelle, "en")) {
        ligne.update(valeursPosologie(habituelle));
    }
}

export class PosologieDialog extends Component {
    static template = "chantrea_pharmacie_pos.PosologieDialog";
    static components = { Dialog };
    static props = { produit: String, posologie: Object, getPayload: Function, close: Function };

    setup() {
        this.state = useState({ ...this.props.posologie });
        this.unites = Object.entries(UNITES_PRISE).map(([cle, mots]) => ({ cle, nom: mots.en[0] }));
        this.moments = MOMENTS.map(([cle, mots]) => ({ cle, nom: mots.en }));
        this.repas = Object.entries(REPAS).map(([cle, mots]) => ({ cle, nom: mots.en }));
    }
    get apercuEn() {
        return phrasePosologie({ ...this.state, quantite: Number(this.state.quantite) || 0, duree: parseInt(this.state.duree, 10) || 0 }, "en");
    }
    get apercuKm() {
        return phrasePosologie({ ...this.state, quantite: Number(this.state.quantite) || 0, duree: parseInt(this.state.duree, 10) || 0 }, "km");
    }
    basculer(cle) {
        this.state[cle] = !this.state[cle];
    }
    choisirRepas(cle) {
        this.state.repas = this.state.repas === cle ? "" : cle;
    }
    effacer() {
        Object.assign(this.state, { quantite: 0, unite: "", matin: false, midi: false, soir: false, coucher: false,
                                    repas: "", duree: 0, note: "" });
    }
    confirmer() {
        this.props.getPayload(valeursPosologie(this.state));
        this.props.close();
    }
}

patch(ControlButtons.prototype, {
    get chantreaLignePosologie() {
        const ligne = this.currentOrder?.getSelectedOrderline();
        return ligne?.product_id?.product_tmpl_id?.chantrea_medicament ? ligne : null;
    },
    async chantreaSaisirPosologie() {
        const ligne = this.chantreaLignePosologie;
        if (!ligne) {
            return;
        }
        const valeurs = await makeAwaitable(this.dialog, PosologieDialog, {
            produit: ligne.product_id.display_name,
            posologie: posologieDe(ligne),
        });
        if (valeurs) {
            ligne.update(valeurs);
        }
    },
});

/** Phrases de posologie d'une ligne (écran de vente et ticket). */
export function phrasesLigne(ligne) {
    const poso = posologieDe(ligne);
    return { km: phrasePosologie(poso, "km"), en: phrasePosologie(poso, "en") };
}
