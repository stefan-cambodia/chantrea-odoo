// Accord d'un manager des pharmacies pour vendre un médicament qui demande un pharmacien quand aucun n'est pointé
// (D104) : motif, manager et son code de validation vérifié par le serveur (jeton lié à la vente) ; hors ligne,
// PIN du manager à la caisse, vente signalée.
import { _t } from "@web/core/l10n/translation";
import { AccordDialog } from "@chantrea_pharmacie_pos/js/accord_dialog";

export class SansPharmacienDialog extends AccordDialog {
    static template = "chantrea_pharmacie_equipes.SansPharmacienDialog";

    get titre() {
        return _t("No pharmacist checked in");
    }

    get objetDuJeton() {
        return [];
    }
}
