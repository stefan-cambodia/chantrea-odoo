// Pointage d'arrivée ou de départ à la caisse (D103), avec le code de validation de l'employé vérifié par le serveur.
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";
import { ConnectionLostError } from "@web/core/network/rpc";

export class PointageDialog extends Component {
    static template = "chantrea_pharmacie_equipes.PointageDialog";
    static components = { Dialog };
    static props = {
        employes: Array,
        presents: Array, // identifiants des employés pointés
        employeId: { type: Number, optional: true },
        pointer: Function, // (employe, code, sens) → résultat du serveur
        close: Function,
        getPayload: Function,
    };

    setup() {
        this.state = useState({
            employe_id: String(this.props.employeId || this.props.employes[0]?.id || ""),
            code: "",
            verification: false,
            erreurs: [],
        });
    }

    get employe() {
        return this.props.employes.find((e) => String(e.id) === this.state.employe_id);
    }
    get present() {
        return this.props.presents.includes(this.employe?.id);
    }

    async confirmer() {
        if (this.state.verification || !this.employe) {
            return;
        }
        const sens = this.present ? "depart" : "arrivee";
        this.state.verification = true;
        let resultat;
        try {
            resultat = await this.props.pointer(this.employe.id, this.state.code, sens);
        } catch (error) {
            if (!(error instanceof ConnectionLostError)) {
                throw error;
            }
            this.state.erreurs = [_t("Offline: check in at the attendance kiosk of the pharmacy.")];
            return;
        } finally {
            this.state.verification = false;
            this.state.code = "";
        }
        if (!resultat.ok) {
            const messages = {
                code: _t("Wrong validation code."),
                bloque: _t("Too many wrong codes: this employee is blocked for 15 minutes."),
                sans_code: _t("This employee has no validation code: check in at the attendance kiosk."),
                deja: resultat.present ? _t("Already checked in.") : _t("Already checked out."),
            };
            this.state.erreurs = [messages[resultat.erreur] || resultat.erreur];
            return;
        }
        this.props.getPayload({ employe: this.employe, present: resultat.present });
        this.props.close();
    }
}
