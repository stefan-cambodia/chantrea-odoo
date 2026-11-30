/* global Sha1 */
// Fenêtre de délivrance d'un médicament sur ordonnance : ordonnance (ou dérogation motivée),
// validée par le PIN d'un pharmacien. Vérification du PIN sur place (empreinte chargée par
// pos_hr) : fonctionne hors ligne.
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";
import { erreursDelivrance } from "@chantrea_pharmacie_pos/js/regles";

// Textes des erreurs de saisie (codes de regles.js), écrits ici pour les traductions.
const MESSAGES = {
    stupefiant: () => _t("No exception is allowed for a narcotic or psychotropic: a prescription is required."),
    motif: () => _t("Give the reason for the exception."),
    numero: () => _t("Enter the prescription number."),
    prescripteur: () => _t("Enter the prescriber."),
    date: () => _t("Enter the prescription date."),
    patient: () => _t("Enter the patient's name."),
};

// Photo de l'ordonnance réduite avant l'envoi (taille du stockage hors ligne et de la synchronisation).
const PHOTO_COTE_MAX = 1600;

function reduirePhoto(fichier) {
    return new Promise((resolve, reject) => {
        const lecteur = new FileReader();
        lecteur.onerror = reject;
        lecteur.onload = () => {
            const image = new Image();
            image.onerror = reject;
            image.onload = () => {
                const echelle = Math.min(1, PHOTO_COTE_MAX / Math.max(image.width, image.height));
                const toile = document.createElement("canvas");
                toile.width = Math.round(image.width * echelle);
                toile.height = Math.round(image.height * echelle);
                toile.getContext("2d").drawImage(image, 0, 0, toile.width, toile.height);
                resolve(toile.toDataURL("image/jpeg", 0.8).split(",")[1]);
            };
            image.src = lecteur.result;
        };
        lecteur.readAsDataURL(fichier);
    });
}

export class DelivranceDialog extends Component {
    static template = "chantrea_pharmacie_pos.DelivranceDialog";
    static components = { Dialog };
    static props = {
        produit: String,
        delivrance: String, // « ordonnance » ou « stupefiant »
        existantes: Array, // délivrances « ordonnance » déjà saisies sur la commande
        pharmaciens: Array, // employés pharmaciens chargés par la caisse
        pharmacienConnecte: { optional: true }, // employé pharmacien connecté à la caisse, ou null
        facultative: { type: Boolean, optional: true }, // ordonnance facultative : vente possible sans
        getPayload: Function,
        close: Function,
    };

    setup() {
        const connecte = this.props.pharmacienConnecte;
        this.state = useState({
            reprise: this.props.existantes.length ? this.props.existantes[0].uuid : "",
            type: "ordonnance",
            patient_nom: "",
            patient_age: "",
            patient_telephone: "",
            prescripteur_nom: "",
            prescripteur_etablissement: "",
            date_ordonnance: "",
            numero_ordonnance: "",
            motif_derogation: "",
            photo: false,
            photoNom: "",
            pharmacien_id: connecte ? String(connecte.id) : String(this.props.pharmaciens[0]?.id || ""),
            pin: "",
            erreurs: [],
        });
    }

    get titre() {
        return this.props.facultative ? _t("Prescription") : _t("Prescription required");
    }
    get stupefiant() {
        return this.props.delivrance === "stupefiant";
    }
    get sansPin() {
        const connecte = this.props.pharmacienConnecte;
        return Boolean(connecte && String(connecte.id) === this.state.pharmacien_id);
    }
    get pharmacien() {
        return this.props.pharmaciens.find((p) => String(p.id) === this.state.pharmacien_id);
    }

    async choisirPhoto(ev) {
        const fichier = ev.target.files?.[0];
        if (!fichier) {
            return;
        }
        this.state.photo = await reduirePhoto(fichier);
        this.state.photoNom = fichier.name;
    }

    vendreSansOrdonnance() {
        this.props.getPayload({ sansOrdonnance: true });
        this.props.close();
    }

    confirmer() {
        if (this.state.reprise) {
            const existante = this.props.existantes.find((d) => d.uuid === this.state.reprise);
            this.props.getPayload({ existante });
            this.props.close();
            return;
        }
        const erreurs = erreursDelivrance(this.state, this.props.delivrance).map((code) => MESSAGES[code]());
        const pharmacien = this.pharmacien;
        if (!pharmacien) {
            erreurs.push(_t("Choose the pharmacist who approves."));
        } else if (!this.sansPin) {
            if (!pharmacien._pin) {
                erreurs.push(_t("This pharmacist has no PIN: set it on the employee (HR Settings tab)."));
            } else if (Sha1.hash(this.state.pin) !== pharmacien._pin) {
                erreurs.push(_t("Wrong PIN."));
                this.state.pin = "";
            }
        }
        this.state.erreurs = erreurs;
        if (erreurs.length) {
            return;
        }
        const s = this.state;
        this.props.getPayload({
            valeurs: {
                type: s.type,
                patient_nom: s.patient_nom.trim(),
                patient_age: parseInt(s.patient_age, 10) || 0,
                patient_telephone: s.patient_telephone.trim(),
                prescripteur_nom: s.type === "ordonnance" ? s.prescripteur_nom.trim() : "",
                prescripteur_etablissement: s.type === "ordonnance" ? s.prescripteur_etablissement.trim() : "",
                date_ordonnance: s.type === "ordonnance" ? s.date_ordonnance : false,
                numero_ordonnance: s.type === "ordonnance" ? s.numero_ordonnance.trim() : "",
                motif_derogation: s.type === "derogation" ? s.motif_derogation.trim() : "",
                photo: s.photo || false,
            },
            pharmacien,
        });
        this.props.close();
    }
}
