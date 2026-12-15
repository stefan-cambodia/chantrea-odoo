/* global Sha1 */
// Fenêtre de délivrance d'un médicament sur ordonnance : ordonnance (ou dérogation motivée),
// validée par un pharmacien (D43). En ligne : son code de validation, vérifié par le serveur, qui
// renvoie un jeton signé lié à la délivrance. Hors ligne (ou pharmacien sans code) : son PIN de la
// caisse, vérifié sur place (empreinte chargée par pos_hr) ; la délivrance sera signalée.
import { Component, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { ConnectionLostError } from "@web/core/network/rpc";
import { Dialog } from "@web/core/dialog/dialog";
import { uuidv4 } from "@point_of_sale/utils";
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
        // {uuid: {lignes, motif}} : reprise d'une ordonnance avec nouvel accord (« stupefiant », « seuil ») ou sans
        reprises: { type: Object, optional: true },
        pharmaciens: Array, // employés pharmaciens chargés par la caisse
        pharmacienConnecte: { optional: true }, // employé pharmacien connecté à la caisse, ou null
        facultative: { type: Boolean, optional: true }, // ordonnance facultative : vente possible sans
        modeValidation: { type: String, optional: true }, // en_ligne, toujours, non (réglage, D43)
        verifier: { type: Function, optional: true }, // (employé, code, uuid) → {ok, jeton | erreur}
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
            horsLigne: false,
            verification: false,
            erreurs: [],
        });
        this.uuid = uuidv4();
    }

    get mode() {
        return this.props.modeValidation || "non";
    }
    /** Vrai si le PIN de la caisse est demandé (vérifié sur place) plutôt que le code de validation. */
    get pinCaisse() {
        const pharmacien = this.pharmacien;
        return (
            this.mode === "non" ||
            this.state.horsLigne ||
            (this.mode === "en_ligne" && pharmacien && !pharmacien.chantrea_code_validation_defini)
        );
    }

    /** Motif d'un nouvel accord pour reprendre l'ordonnance choisie (D159), ou null. */
    get accordReprise() {
        return (this.state.reprise && this.props.reprises?.[this.state.reprise]) || null;
    }
    get texteAccordReprise() {
        const reprise = this.accordReprise;
        if (!reprise?.motif) {
            return "";
        }
        return reprise.motif === "stupefiant"
            ? _t("Narcotic or psychotropic on this prescription: the pharmacist approves again.")
            : _t("Already %s medicines on this prescription: the pharmacist approves again.", reprise.lignes);
    }

    get titre() {
        return this.props.facultative ? _t("Prescription") : _t("Prescription required");
    }
    get stupefiant() {
        return this.props.delivrance === "stupefiant";
    }
    get sansPin() {
        const connecte = this.props.pharmacienConnecte;
        return Boolean(this.mode === "non" && connecte && String(connecte.id) === this.state.pharmacien_id);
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

    /** PIN de la caisse, vérifié sur place : {} si bon, {erreur} sinon. */
    verifierPinCaisse(pharmacien) {
        if (!pharmacien._pin) {
            return { erreur: _t("This pharmacist has no PIN: set it on the employee (HR Settings tab).") };
        }
        if (Sha1.hash(this.state.pin) !== pharmacien._pin) {
            this.state.pin = "";
            return { erreur: _t("Wrong PIN.") };
        }
        return {};
    }

    /** Objet du jeton demandé au serveur, et ce qui est approuvé (audit du lot 16) : une délivrance ici. */
    get objetDuJeton() {
        return [];
    }

    /** {jeton} si le serveur a vérifié le code, {} si le PIN de la caisse suffit, {erreur} sinon. */
    async verifierPharmacien(pharmacien) {
        if (this.sansPin) {
            return {};
        }
        if (this.pinCaisse) {
            return this.verifierPinCaisse(pharmacien);
        }
        if (!pharmacien.chantrea_code_validation_defini) {
            return { erreur: _t("This pharmacist has no validation code: set it on the employee form.") };
        }
        this.state.verification = true;
        try {
            const resultat = await this.props.verifier(pharmacien.id, this.state.pin, this.uuid, ...this.objetDuJeton);
            if (resultat.ok) {
                return { jeton: resultat.jeton };
            }
            this.state.pin = "";
            if (resultat.erreur === "bloque") {
                return { erreur: _t("Too many wrong codes: this pharmacist is blocked for 15 minutes.") };
            }
            return { erreur: _t("Wrong validation code.") };
        } catch (error) {
            if (!(error instanceof ConnectionLostError)) {
                throw error;
            }
            this.state.pin = "";
            if (this.mode === "toujours") {
                return { erreur: _t("The server cannot be reached: approvals need the server (setting).") };
            }
            this.state.horsLigne = true;
            return {
                erreur: _t(
                    "Offline: the server cannot check the validation code. Enter the pharmacist's till PIN " +
                        "instead; the dispensing will be flagged for review."
                ),
            };
        } finally {
            this.state.verification = false;
        }
    }

    async confirmer() {
        if (this.state.verification) {
            return;
        }
        if (this.state.reprise) {
            const existante = this.props.existantes.find((d) => d.uuid === this.state.reprise);
            if (!this.accordReprise?.motif) {
                this.props.getPayload({ existante });
                this.props.close();
                return;
            }
            // Nouvel accord (D159) : jeton lié à la nouvelle saisie de cette ordonnance.
            const pharmacien = this.pharmacien;
            const erreurs = [];
            let jeton = false;
            if (!pharmacien) {
                erreurs.push(_t("Choose the pharmacist who approves."));
            } else {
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
            this.props.getPayload({ existante, reprise: { uuid: this.uuid, jeton_validation: jeton }, pharmacien });
            this.props.close();
            return;
        }
        const erreurs = erreursDelivrance(this.state, this.props.delivrance).map((code) => MESSAGES[code]());
        const pharmacien = this.pharmacien;
        let jeton = false;
        if (!pharmacien) {
            erreurs.push(_t("Choose the pharmacist who approves."));
        } else if (!erreurs.length) {
            // Code vérifié seulement quand la saisie est complète (un essai compte au serveur).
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
        const s = this.state;
        this.props.getPayload({
            valeurs: {
                uuid: this.uuid,
                jeton_validation: jeton,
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
