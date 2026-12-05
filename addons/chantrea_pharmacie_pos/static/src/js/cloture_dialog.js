// Clôture avec un écart de caisse au-delà du seuil (R9, audit du lot 16) : l'employé qui clôture se nomme et tape
// son code de validation, vérifié par le serveur ; il devient le responsable confirmé de l'écart. Le PIN de la
// caisse ne suffit pas (il se partage ou se devine). Sans code, la clôture reste possible : l'écart est signalé
// « non confirmé ».
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";
import { patch } from "@web/core/utils/patch";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { ClosePosPopup } from "@point_of_sale/app/components/popups/closing_popup/closing_popup";

export class ClotureDialog extends Component {
    static template = "chantrea_pharmacie_pos.ClotureDialog";
    static components = { Dialog };
    static props = {
        ecart: String, // écart mis en forme
        employes: Array, // employés de la caisse qui ont un code de validation
        employeConnecte: { optional: true },
        confirmer: Function, // (employé, code) → {ok, erreur}
        getPayload: Function,
        close: Function,
    };

    setup() {
        const connecte = this.props.employes.find((e) => e.id === this.props.employeConnecte?.id);
        this.state = useState({
            employe_id: String((connecte || this.props.employes[0])?.id || ""),
            code: "",
            erreur: "",
            verification: false,
        });
    }

    get titre() {
        return _t("Who closes the till?");
    }

    async confirmer() {
        if (this.state.verification) {
            return;
        }
        const employe = this.props.employes.find((e) => String(e.id) === this.state.employe_id);
        if (!employe || !this.state.code) {
            this.state.erreur = _t("Choose who closes the till and type their validation code.");
            return;
        }
        this.state.verification = true;
        try {
            const resultat = await this.props.confirmer(employe.id, this.state.code);
            if (resultat.ok) {
                this.props.getPayload({ confirme: true });
                this.props.close();
                return;
            }
            this.state.code = "";
            this.state.erreur =
                resultat.erreur === "bloque"
                    ? _t("Too many wrong codes: this employee is blocked for 15 minutes.")
                    : resultat.erreur === "sans_code"
                      ? _t("This employee has no validation code.")
                      : _t("Wrong validation code.");
        } finally {
            this.state.verification = false;
        }
    }

    sansConfirmation() {
        this.props.getPayload({ confirme: false });
        this.props.close();
    }
}

patch(ClosePosPopup.prototype, {
    async closeSession() {
        const ecarts = this.chantreaEcarts;
        const seuil = this.chantreaRiels?.ecart_signale;
        if (this.pos.chantreaPharmacie && ecarts && seuil && Math.abs(ecarts.valeur) > seuil) {
            const employes = this.pos.models["hr.employee"]
                .getAll()
                .filter((e) => e.chantrea_code_validation_defini);
            const reponse = await makeAwaitable(this.dialog, ClotureDialog, {
                ecart: this.env.utils.formatCurrency(ecarts.valeur),
                employes,
                employeConnecte: this.pos.getCashier?.(),
                confirmer: (employe, code) =>
                    this.pos.data.call("pos.session", "chantrea_confirmer_cloture", [[this.pos.session.id], employe, code]),
            });
            if (!reponse) {
                return; // fenêtre fermée : la caisse n'est pas clôturée
            }
        }
        return super.closeSession(...arguments);
    },
});
