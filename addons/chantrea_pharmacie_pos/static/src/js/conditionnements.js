// Vente à la pièce (le stock est tenu au comprimé) ou par conditionnement entier : bouton
// « Box / blister » qui met la ligne sélectionnée à 1 blister, 1 boîte… (D6).
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { posologieDe, phrasePosologie } from "@chantrea_pharmacie_pos/js/regles";
import { valeursPosologie } from "@chantrea_pharmacie_pos/js/posologie";

patch(ControlButtons.prototype, {
    /** Conditionnements du médicament de la ligne sélectionnée : [{nom, unites}]. */
    get chantreaConditionnements() {
        const ligne = this.currentOrder?.getSelectedOrderline();
        const modele = ligne?.product_id?.product_tmpl_id;
        if (!modele?.chantrea_medicament || !modele.uom_ids?.length) {
            return [];
        }
        const base = modele.uom_id?.factor || 1;
        return modele.uom_ids
            .map((uom) => ({ nom: uom.name, unites: Math.round((uom.factor / base) * 1000) / 1000 }))
            .sort((a, b) => a.unites - b.unites);
    },
    async chantreaChoisirConditionnement() {
        const ligne = this.currentOrder?.getSelectedOrderline();
        const unite = ligne?.product_id?.uom_id?.name || _t("Unit");
        const choix = await makeAwaitable(this.dialog, SelectionPopup, {
            title: _t("Sell by"),
            list: [
                { id: 0, label: `1 × ${unite}`, item: 1 },
                ...this.chantreaConditionnements.map((c, index) => ({
                    id: index + 1,
                    label: `${c.nom} (${c.unites} × ${unite})`,
                    item: c.unites,
                })),
            ],
        });
        if (choix && ligne) {
            ligne.setQuantity(choix);
        }
    },

    /** Ligne de médicament qui a des équivalents génériques (D65). */
    get chantreaLigneEquivalents() {
        const ligne = this.currentOrder?.getSelectedOrderline();
        return ligne && this.pos.chantreaEquivalents(ligne.product_id?.product_tmpl_id).length ? ligne : null;
    },
    /** Remplace le médicament de la ligne par un équivalent en stock : quantité, posologie et ordonnance gardées. */
    async chantreaRemplacerParEquivalent() {
        const ligne = this.chantreaLigneEquivalents;
        const order = this.currentOrder;
        if (!ligne) {
            return;
        }
        const choix = await this.pos.chantreaChoisirEquivalent(
            ligne.product_id.product_tmpl_id,
            _t("Equivalents of %s in stock", ligne.product_id.display_name)
        );
        if (!choix) {
            this.pos.notification.add(_t("No equivalent of %s in stock.", ligne.product_id.display_name), { type: "info" });
            return;
        }
        const poso = posologieDe(ligne);
        const nouvelle = await this.pos.addLineToOrder(
            { product_tmpl_id: choix.modele, product_id: choix.produit, qty: ligne.qty },
            order
        );
        if (!nouvelle) {
            return;
        }
        if (phrasePosologie(poso, "en")) {
            nouvelle.update(valeursPosologie(poso));
        }
        if (ligne.chantrea_delivrance_id && !nouvelle.chantrea_delivrance_id) {
            nouvelle.update({ chantrea_delivrance_id: ligne.chantrea_delivrance_id });
        }
        order.chantreaSubstitution = true;
        try {
            order.removeOrderline(ligne);
        } finally {
            order.chantreaSubstitution = false;
        }
    },
});
