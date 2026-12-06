// Caisse des pharmacies : pointage (D103) et pharmacien présent (D104).
import { reactive, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { ask, makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { accordSansPharmacienRequis } from "@chantrea_pharmacie_equipes/js/regles_equipes";
import { SansPharmacienDialog } from "@chantrea_pharmacie_equipes/js/sans_pharmacien_dialog";
import { PointageDialog } from "@chantrea_pharmacie_equipes/js/pointage_dialog";

const INTERVALLE = 5 * 60 * 1000; // liste des présents relue toutes les 5 minutes (D104)

patch(PosStore.prototype, {
    async afterProcessServerData() {
        const resultat = await super.afterProcessServerData(...arguments);
        // Objet réactif : le bouton « No pharmacist » de l'écran de vente suit la liste.
        this.chantreaPresents = reactive({ employes: [], pharmaciens: [], pointables: [], managers: [], lu: false });
        this.chantreaPointageDemande = new Set();
        if (this.config.chantrea_pharmacie_id) {
            await this.chantreaRafraichirPresents();
            setInterval(() => this.chantreaRafraichirPresents(), INTERVALLE);
        }
        return resultat;
    },

    /** Employés pointés dans la pharmacie, d'après le serveur ; hors ligne, la dernière liste reçue reste. */
    async chantreaRafraichirPresents() {
        try {
            const presents = await this.data.call("hr.employee", "chantrea_presents", [this.config.id]);
            Object.assign(this.chantreaPresents, presents, { lu: true });
        } catch {
            // Hors ligne : la dernière liste reçue (au chargement de la caisse) reste valable.
        }
    },

    /** Employés de la caisse (pos_hr) qui travaillent dans la pharmacie (liste du serveur). */
    chantreaEmployesPharmacie() {
        const pointables = this.chantreaPresents.pointables || [];
        const parId = new Map();
        for (const employe of this.models["hr.employee"]?.getAll() || []) {
            if (pointables.includes(employe.id)) {
                parId.set(employe.id, employe); // un employé peut figurer deux fois dans les données chargées
            }
        }
        return [...parId.values()];
    },

    async chantreaOuvrirPointage(employeId) {
        const employes = this.chantreaEmployesPharmacie();
        if (!employes.length) {
            return;
        }
        const resultat = await makeAwaitable(this.dialog, PointageDialog, {
            employes,
            presents: [...this.chantreaPresents.employes],
            employeId,
            pointer: (employe, code, sens) =>
                this.data.call("hr.employee", "chantrea_pointer_caisse", [employe, code, this.config.id, sens]),
        });
        if (resultat) {
            await this.chantreaRafraichirPresents();
            this.notification.add(
                resultat.present
                    ? _t("%s checked in.", resultat.employe.name)
                    : _t("%s checked out.", resultat.employe.name),
                { type: "success" }
            );
        }
        return resultat;
    },

    setCashier(employee) {
        const resultat = super.setCashier(...arguments);
        // Un employé qui se connecte sans être pointé : la caisse propose de pointer (une fois par chargement).
        const presents = this.chantreaPresents;
        if (
            this.config.chantrea_pharmacie_id &&
            presents?.lu &&
            employee?.id &&
            !presents.employes.includes(employee.id) &&
            !this.chantreaPointageDemande.has(employee.id)
        ) {
            this.chantreaPointageDemande.add(employee.id);
            ask(this.dialog, {
                title: _t("Attendance"),
                body: _t("%s is not checked in. Check in now?", employee.name),
            }).then((oui) => oui && this.chantreaOuvrirPointage(employee.id));
        }
        return resultat;
    },

    async chantreaAjouterMedicament(vals, order, opts, configure) {
        const modele = this.chantreaModele(vals);
        const accordDonne = Boolean(order.chantrea_sans_pharmacien_manager);
        if (
            this.config.chantrea_pharmacie_id &&
            accordSansPharmacienRequis(modele, this.chantreaPresents?.pharmaciens, accordDonne)
        ) {
            await this.chantreaRafraichirPresents(); // un pharmacien vient peut-être de pointer
            if (accordSansPharmacienRequis(modele, this.chantreaPresents.pharmaciens, accordDonne)) {
                if (!(await this.chantreaDemanderAccordSansPharmacien(order, modele))) {
                    return;
                }
            }
        }
        return super.chantreaAjouterMedicament(...arguments);
    },

    /** Accord d'un manager pour vendre sans pharmacien pointé (D104) ; faux si la vente du médicament est abandonnée. */
    async chantreaDemanderAccordSansPharmacien(order, modele) {
        // Liste du serveur (dernière reçue) ; l'employé chargé par la caisse, s'il y est, porte aussi son PIN.
        const managers = (this.chantreaPresents.managers || []).map(
            (m) => this.models["hr.employee"]?.get(m.id) || m
        );
        if (!managers.length) {
            this.dialog.add(AlertDialog, {
                title: _t("No pharmacist checked in"),
                body: _t(
                    "%s needs a pharmacist, and no pharmacist of the pharmacy is checked in. A pharmacist must " +
                        "check in (Actions › Attendance, or the attendance kiosk).",
                    modele.display_name
                ),
            });
            return false;
        }
        const accord = await makeAwaitable(this.dialog, SansPharmacienDialog, {
            details: [
                _t("%s needs a pharmacist, and no pharmacist of the pharmacy is checked in.", modele.display_name),
                _t("A pharmacies manager can allow this sale; it will be reported."),
            ],
            uuid: order.uuid,
            objet: "sans_pharmacien",
            plafond: "",
            pharmaciens: managers,
            modeValidation: "en_ligne",
            verifier: (employe, code, uuid) =>
                this.data.call("hr.employee", "chantrea_accord_sans_pharmacien", [employe, code, uuid]),
        });
        if (!accord) {
            return false;
        }
        order.update({
            chantrea_sans_pharmacien_manager: accord.pharmacien.id,
            chantrea_sans_pharmacien_jeton: accord.jeton || false,
            chantrea_sans_pharmacien_motif: accord.motif,
        });
        return true;
    },
});

patch(ControlButtons.prototype, {
    setup() {
        super.setup(...arguments);
        this.chantreaPresents = useState(this.pos.chantreaPresents || { employes: [], pharmaciens: [], lu: false });
    },
    get chantreaEquipesActives() {
        return Boolean(this.pos.config.chantrea_pharmacie_id);
    },
    get chantreaSansPharmacien() {
        return this.chantreaEquipesActives && this.chantreaPresents.lu && !this.chantreaPresents.pharmaciens.length;
    },
    chantreaPointage() {
        this.pos.chantreaOuvrirPointage(this.pos.getCashier?.()?.id);
    },
});
