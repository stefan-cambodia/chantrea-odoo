// Questions au patient avant de vendre un médicament qui dépend de son âge, d'une grossesse ou de
// l'allaitement (lot 34, D151) : seulement ce qui manque à sa fiche. La réponse est enregistrée sur la
// fiche si le patient a donné son consentement, sinon elle ne sert qu'à cette vente.
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";

export class SanteDialog extends Component {
    static template = "chantrea_pharmacie_pos.SanteDialog";
    static components = { Dialog };
    static props = {
        patient: String,
        questions: Array, // « age », « grossesse », « allaitement »
        medicaments: Array, // noms des médicaments concernés
        enregistre: Boolean, // consentement : la réponse va sur la fiche
        aujourdhui: String, // AAAA-MM-JJ
        getPayload: Function,
        close: Function,
    };

    setup() {
        this.state = useState({ naissance: "", enceinte: "", terme: "", allaite: "", erreurs: [] });
    }

    demande(question) {
        return this.props.questions.includes(question);
    }

    confirmer() {
        const erreurs = [];
        const s = this.state;
        if (this.demande("age") && (!s.naissance || s.naissance > this.props.aujourdhui)) {
            erreurs.push(_t("Enter the patient's date of birth."));
        }
        if (this.demande("grossesse") && !s.enceinte) {
            erreurs.push(_t("Is the patient pregnant?"));
        }
        if (this.demande("allaitement") && !s.allaite) {
            erreurs.push(_t("Is the patient breastfeeding?"));
        }
        if (s.enceinte === "oui" && s.terme && s.terme < this.props.aujourdhui) {
            erreurs.push(_t("The expected due date cannot be in the past."));
        }
        this.state.erreurs = erreurs;
        if (erreurs.length) {
            return;
        }
        this.props.getPayload({
            naissance: this.demande("age") ? s.naissance : null,
            enceinte: this.demande("grossesse") ? s.enceinte === "oui" : null,
            terme: s.enceinte === "oui" ? s.terme || null : null,
            allaite: this.demande("allaitement") ? s.allaite === "oui" : null,
        });
        this.props.close();
    }
}
