// Accord d'un pharmacien pour une remise au-delà du plafond ou un retour (D61) : motif, pharmacien et
// son code de validation (vérifié par le serveur, jeton lié à la vente) ou, hors ligne, son PIN de la
// caisse. Même vérification que la fenêtre de délivrance (D43), dont elle hérite.
import { useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { DelivranceDialog } from "@chantrea_pharmacie_pos/js/delivrance_dialog";

export class AccordDialog extends DelivranceDialog {
    static template = "chantrea_pharmacie_pos.AccordDialog";
    static props = {
        details: Array, // ce qui demande l'accord (remises, retour), en phrases
        uuid: String, // vente : le jeton du serveur lui est lié
        objet: String, // « accord » (remise, retour) ou « credit » : portée du jeton
        plafond: String, // ce qui est approuvé, signé par le jeton (le serveur vérifie que la vente n'en sort pas)
        pharmaciens: Array,
        pharmacienConnecte: { optional: true },
        modeValidation: { type: String, optional: true },
        verifier: { type: Function, optional: true },
        getPayload: Function,
        close: Function,
    };

    setup() {
        const connecte = this.props.pharmacienConnecte;
        this.state = useState({
            motif: "",
            pharmacien_id: connecte ? String(connecte.id) : String(this.props.pharmaciens[0]?.id || ""),
            pin: "",
            horsLigne: false,
            verification: false,
            erreurs: [],
        });
        this.uuid = this.props.uuid;
    }

    get objetDuJeton() {
        return [this.props.objet, this.props.plafond];
    }

    get titre() {
        return _t("Pharmacist's approval");
    }

    async confirmer() {
        if (this.state.verification) {
            return;
        }
        const erreurs = [];
        const motif = this.state.motif.trim();
        if (!motif) {
            erreurs.push(_t("Give the reason."));
        }
        const pharmacien = this.pharmacien;
        let jeton = false;
        if (!pharmacien) {
            erreurs.push(_t("Choose the pharmacist who approves."));
        } else if (!erreurs.length) {
            const verification = await this.verifierPharmacien(pharmacien);
            if (verification.erreur) {
                erreurs.push(verification.erreur);
            }
            jeton = verification.jeton || false;
        }
        this.state.erreurs = erreurs;
        if (erreurs.length) {
            return;
        }
        this.props.getPayload({ pharmacien, jeton, motif });
        this.props.close();
    }
}
