// Étiquettes de délivrance (D64) : une par médicament, après le ticket. Deux modes par caisse :
// imprimante de tickets (une impression, donc une coupe, par étiquette) ou imprimante d'étiquettes
// du poste (impression du navigateur au format de l'étiquette, en mm).
import { Component } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { renderToElement } from "@web/core/utils/render";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ReceiptScreen } from "@point_of_sale/app/screens/receipt_screen/receipt_screen";
import { etiquettesDeLignes, posologieDe } from "@chantrea_pharmacie_pos/js/regles";

const { DateTime } = luxon;

export class EtiquetteDelivrance extends Component {
    static template = "chantrea_pharmacie_pos.EtiquetteDelivrance";
    static props = { etiquette: Object };
}

function dateCourte(valeur) {
    if (!valeur) {
        return "";
    }
    const date = typeof valeur === "string" ? DateTime.fromSQL(valeur, { zone: "utc" }) : valeur;
    return date?.isValid ? date.toFormat("dd/MM/yyyy") : "";
}

/** Impression par le navigateur, au format de l'étiquette (une page par étiquette). */
function imprimerParNavigateur(etiquettes, largeur, hauteur) {
    const cadre = document.createElement("iframe");
    cadre.style.cssText = "position: fixed; width: 0; height: 0; border: 0; right: 0; bottom: 0;";
    document.body.appendChild(cadre);
    const doc = cadre.contentDocument;
    const styles = [...document.querySelectorAll("link[rel=stylesheet], style")].map((n) => n.outerHTML).join("");
    const pages = etiquettes
        .map((e) => renderToElement("chantrea_pharmacie_pos.EtiquetteContenu", { e }).outerHTML)
        .join("");
    doc.open();
    doc.write(`<!doctype html><html><head><meta charset="utf-8">${styles}<style>
        @page { size: ${largeur}mm ${hauteur}mm; margin: 0; }
        body { margin: 0; background: #fff; }
        .chantrea-etiquette { width: ${largeur}mm; height: ${hauteur}mm; page-break-after: always; overflow: hidden; }
    </style></head><body>${pages}</body></html>`);
    doc.close();
    setTimeout(() => {
        cadre.contentWindow.focus();
        cadre.contentWindow.print();
        setTimeout(() => cadre.remove(), 1000);
    }, 300);
    return true;
}

patch(PosStore.prototype, {
    /** Étiquettes des médicaments de la vente (données, voir regles.js). */
    chantreaEtiquettes(order) {
        const lignes = order.getOrderlines().filter((line) => line.product_id?.product_tmpl_id?.chantrea_medicament);
        const delivrance = lignes.find((line) => line.chantrea_delivrance_id)?.chantrea_delivrance_id;
        return etiquettesDeLignes(
            lignes.map((line) => {
                const modele = line.product_id.product_tmpl_id;
                const lot = line.pack_lot_ids?.[0]?.lot_name || "";
                return {
                    produit: line.product_id.display_name,
                    dci: modele.chantrea_dci || "",
                    dosage: modele.chantrea_dosage || "",
                    quantite: line.qty,
                    lot,
                    peremption: lot ? dateCourte(this.chantreaLotConnu?.(line.product_id, lot)?.expiration_date) : "",
                    poso: posologieDe(line),
                };
            }),
            {
                pharmacieEn: this.config.chantrea_pharmacie_nom || this.company.name,
                pharmacieKm: this.config.chantrea_pharmacie_nom_km || "",
                patient: order.getPartner()?.name || delivrance?.patient_nom || "",
                pharmacien: delivrance?.employe_validateur_id?.name || "",
                date: DateTime.now().toFormat("dd/MM/yyyy"),
            }
        );
    },

    async chantreaImprimerEtiquettes(order) {
        const mode = this.config.chantrea_etiquettes;
        const etiquettes = this.chantreaPharmacie && mode && mode !== "aucune" ? this.chantreaEtiquettes(order) : [];
        if (!etiquettes.length) {
            return false;
        }
        if (mode === "etiquette") {
            return imprimerParNavigateur(
                etiquettes,
                this.config.chantrea_etiquette_largeur || 70,
                this.config.chantrea_etiquette_hauteur || 40
            );
        }
        for (const etiquette of etiquettes) {
            await this.printer.print(EtiquetteDelivrance, { etiquette }, { ...this.printOptions, webPrintFallback: true });
        }
        return true;
    },

    async printReceipt({ basic = false, order = this.getOrder(), printBillActionTriggered = false } = {}) {
        const resultat = await super.printReceipt(...arguments);
        if (resultat && !basic && !printBillActionTriggered) {
            try {
                await this.chantreaImprimerEtiquettes(order);
            } catch (erreur) {
                this.notification.add(_t("The dispensing labels could not be printed: %s", erreur.message || erreur), {
                    type: "warning",
                });
            }
        }
        return resultat;
    },
});

patch(ReceiptScreen.prototype, {
    get chantreaAvecEtiquettes() {
        return this.pos.chantreaPharmacie && this.pos.config.chantrea_etiquettes !== "aucune"
            && this.pos.chantreaEtiquettes(this.currentOrder).length > 0;
    },
    async chantreaImprimerEtiquettes() {
        return this.pos.chantreaImprimerEtiquettes(this.currentOrder);
    },
});
