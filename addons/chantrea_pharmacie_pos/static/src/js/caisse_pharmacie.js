// Caisse de pharmacie : visa, lots FEFO et péremption, ordonnances et dérogations validées
// par le PIN d'un pharmacien, contrôle avant paiement. Tout fonctionne hors ligne (lots et
// pharmaciens chargés à l'ouverture), le serveur revérifie à la synchronisation.
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import { ask, makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { DelivranceDialog } from "@chantrea_pharmacie_pos/js/delivrance_dialog";
import { AccordDialog } from "@chantrea_pharmacie_pos/js/accord_dialog";
import { appliquerPosologieHabituelle, phrasesLigne } from "@chantrea_pharmacie_pos/js/posologie";
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import {
    allergiesConcernees,
    besoinAccord,
    accordCouvre,
    accordPourReprise,
    cleOrdonnance,
    deduireVentes,
    plafondAccord,
    ajouterCles,
    controleVisa,
    estPerime,
    exigenceOrdonnance,
    lotsDisponibles,
    repartirSurLots,
} from "@chantrea_pharmacie_pos/js/regles";

const { DateTime } = luxon;

// Instantané du stock (et des montants cachés des autres modules) rechargé tant que la caisse est en ligne (D156).
const INSTANTANE_INTERVALLE = 5 * 60 * 1000;

/** Ce que la caisse demande pour ce médicament (réglages de la société, D33). */
export function exigence(config, modele) {
    return exigenceOrdonnance(
        modele?.chantrea_delivrance,
        config.chantrea_ordonnance_mode,
        config.chantrea_stupefiant_ordonnance
    );
}

/** Allergies du client de la commande concernées par ses médicaments : [{produit, allergies}]. */
export function conflitsAllergies(order) {
    const allergiesPatient = order.getPartner?.()?.chantrea_allergies_pos;
    if (!allergiesPatient) {
        return [];
    }
    return order
        .getOrderlines()
        .filter((line) => line.qty > 0)
        .map((line) => ({
            produit: line.product_id.display_name,
            allergies: allergiesConcernees(line.product_id.product_tmpl_id?.chantrea_cles_allergie, allergiesPatient),
        }))
        .filter((conflit) => conflit.allergies.length);
}

/** Médicaments d'une commande dont l'ordonnance est obligatoire et absente. */
export function lignesSansDelivrance(order) {
    return order
        .getOrderlines()
        .filter(
            (line) =>
                line.qty > 0 &&
                exigence(order.config, line.product_id?.product_tmpl_id) === "obligatoire" &&
                !line.chantrea_delivrance_id
        );
}

patch(PosStore.prototype, {
    get chantreaPharmacie() {
        return Boolean(this.config.chantrea_pharmacie_id);
    },

    /** Quantités de chaque lot déjà prises dans les commandes en cours de la caisse. */
    chantreaLotsUtilises(product) {
        const utilises = {};
        for (const lot of this.models["pos.pack.operation.lot"].getAll()) {
            const ligne = lot.pos_order_line_id;
            if (ligne?.product_id?.id === product.id && ligne.order_id?.state === "draft") {
                utilises[lot.lot_name] = (utilises[lot.lot_name] || 0) + (ligne.qty || 0);
            }
        }
        return utilises;
    },

    async afterProcessServerData() {
        const resultat = await super.afterProcessServerData(...arguments);
        // Ventes reçues par le serveur depuis le dernier instantané : il ne les compte pas encore (D156).
        this.chantreaEnvoyeesDepuisInstantane = new Set();
        if (this.chantreaPharmacie) {
            setInterval(() => this.chantreaRechargerInstantane(), INSTANTANE_INTERVALLE);
        }
        return resultat;
    },

    postSyncAllOrders(orders) {
        const resultat = super.postSyncAllOrders(...arguments);
        for (const order of orders || []) {
            if (order?.uuid && order.finalized) {
                this.chantreaEnvoyeesDepuisInstantane?.add(order.uuid);
            }
        }
        return resultat;
    },

    /** Ce que la caisse demande au serveur toutes les 5 minutes (étendu par les autres modules). */
    chantreaDemandeInstantane() {
        const produits = this.models["product.product"]
            .filter((p) => p.product_tmpl_id?.chantrea_medicament || p.product_tmpl_id?.tracking === "lot")
            .map((p) => p.id);
        const lots = (this.models["stock.lot"]?.getAll() || []).map((lot) => lot.id).filter((id) => typeof id === "number");
        return { produits, lots };
    },

    /** Instantané du serveur, en ligne seulement : stock des lots (ventes des autres caisses, réceptions, transferts,
     *  lots mis de côté, rappels) ; les autres modules y lisent leurs montants. */
    async chantreaRechargerInstantane() {
        if (this.data.network?.offline) {
            return false;
        }
        const avant = new Set(this.chantreaEnvoyeesDepuisInstantane);
        let instantane;
        try {
            instantane = await this.data.call("pos.config", "chantrea_instantane_hors_ligne", [
                [this.config.id],
                this.chantreaDemandeInstantane(),
            ]);
        } catch {
            return false; // coupure : l'instantané précédent reste, diminué des ventes de la caisse
        }
        // Ventes reçues avant la demande : comptées par le serveur. Celles reçues pendant restent déduites
        // (déduites deux fois au pire, jusqu'au rechargement suivant).
        for (const uuid of avant) {
            this.chantreaEnvoyeesDepuisInstantane.delete(uuid);
        }
        if (instantane["stock.lot"]?.length) {
            const donnees = { "stock.lot": instantane["stock.lot"] };
            this.models.connectNewData(donnees);
            this.data.synchronizeServerDataInIndexedDB(donnees);
        }
        this.chantreaApresInstantane(instantane);
        return true;
    },

    /** Crochet des autres modules : montants de l'instantané. */
    chantreaApresInstantane(instantane) {},

    /** Ventes payées de la caisse que le stock lu ne compte pas encore (D156). En ligne : celles que le serveur
     *  n'a pas reçues. Hors ligne : aussi celles reçues depuis l'instantané. Stock sorti à la clôture : toutes
     *  celles de la session. */
    chantreaVentesNonComptees(horsLigne) {
        const aLaCloture = this.session?.update_stock_at_closing;
        const depuis = this.chantreaEnvoyeesDepuisInstantane || new Set();
        return this.models["pos.order"].filter(
            (order) =>
                order.finalized &&
                order.state !== "cancel" &&
                (aLaCloture
                    ? order.session_id?.id === this.session?.id
                    : !order.isSynced || (horsLigne && depuis.has(order.uuid)))
        );
    },

    /** {nom du lot: quantité} des ventes payées pas encore comptées, pour un médicament. */
    chantreaLotsVendus(product, horsLigne) {
        const vendus = {};
        for (const order of this.chantreaVentesNonComptees(horsLigne)) {
            for (const ligne of order.lines || []) {
                if (ligne.product_id?.id !== product.id || !ligne.pack_lot_ids?.length) {
                    continue;
                }
                const part = (ligne.qty || 0) / ligne.pack_lot_ids.length;
                for (const lot of ligne.pack_lot_ids) {
                    vendus[lot.lot_name] = (vendus[lot.lot_name] || 0) + part;
                }
            }
        }
        return vendus;
    },

    /** Lot de l'instantané chargé à l'ouverture (nom, péremption, quantité). */
    chantreaLotConnu(product, nom) {
        return this.models["stock.lot"]?.find((lot) => lot.product_id?.id === product.id && lot.name === nom);
    },

    /** Lots d'un médicament en stock dans la pharmacie. En ligne : stock du serveur ; hors ligne :
     *  instantané rechargé toutes les 5 minutes. Diminué des ventes payées qu'il ne compte pas encore (D156). */
    async chantreaLotsEnStock(product) {
        let lots;
        let horsLigne = false;
        try {
            lots = await this.data.call("pos.order.line", "get_existing_lots", [
                this.company.id,
                this.config.id,
                product.id,
            ]);
        } catch {
            horsLigne = true;
            lots = (this.models["stock.lot"]?.getAll() || [])
                .filter((lot) => lot.product_id?.id === product.id)
                .map((lot) => ({
                    id: lot.id,
                    name: lot.name,
                    expiration_date: lot.expiration_date,
                    product_qty: lot._chantrea_quantite,
                    chantrea_rappele: lot.chantrea_rappele,
                }));
        }
        return deduireVentes(lots, this.chantreaLotsVendus(product, horsLigne));
    },

    /** Lots vendables d'un médicament, le premier à périmer en tête. */
    async chantreaLotsVendables(product) {
        return lotsDisponibles(await this.chantreaLotsEnStock(product), this.chantreaLotsUtilises(product), Date.now());
    },

    /** Fin de lot : chaque ligne dont le lot n'a plus assez de stock est complétée par de nouvelles
     *  lignes sur les lots suivants (FEFO), même prix, remise, posologie et ordonnance.
     *  Renvoie le détail des lignes réparties, pour prévenir le caissier. */
    async chantreaRepartirLots(order) {
        const reparties = [];
        const lignes = order.getOrderlines().filter(
            (line) => line.qty > 0 && line.product_id?.product_tmpl_id?.chantrea_medicament && line.pack_lot_ids.length === 1
        );
        for (const line of lignes) {
            const lotLigne = line.pack_lot_ids[0].lot_name;
            const utilises = this.chantreaLotsUtilises(line.product_id);
            utilises[lotLigne] = (utilises[lotLigne] || 0) - line.qty; // sans cette ligne
            const lots = lotsDisponibles(await this.chantreaLotsEnStock(line.product_id), {}, Date.now()).map(
                (lot) => ({ name: lot.name, disponible: (lot.product_qty || 0) - (utilises[lot.name] || 0) })
            );
            const parts = repartirSurLots(line.qty, lotLigne, lots);
            if (parts.length === 1 && parts[0].lot === lotLigne) {
                continue;
            }
            const [premiere, ...suivantes] = parts;
            line.pack_lot_ids[0].lot_name = premiere.lot;
            line.setQuantity(premiere.quantite, true);
            for (const part of suivantes) {
                const nouvelle = this.data.models["pos.order.line"].create({
                    order_id: order,
                    product_id: line.product_id,
                    qty: part.quantite,
                    price_unit: line.price_unit,
                    price_type: line.price_type,
                    price_extra: line.price_extra,
                    discount: line.discount,
                    tax_ids: line.tax_ids.map((tax) => ["link", tax]),
                    attribute_value_ids: (line.attribute_value_ids || []).map((valeur) => ["link", valeur]),
                    customer_note: line.customer_note,
                    chantrea_delivrance_id: line.chantrea_delivrance_id,
                    pack_lot_ids: [["create", { lot_name: part.lot }]],
                });
                nouvelle.setUnitPrice(line.price_unit);
            }
            reparties.push(
                `${line.product_id.display_name} : ${parts.map((part) => `${part.quantite} × ${part.lot}`).join(", ")}`
            );
        }
        return reparties;
    },

    /** Message d'erreur si ce lot ne peut pas être vendu, sinon null. */
    async chantreaRefusLot(product, nom) {
        const connu = this.chantreaLotConnu(product, nom);
        if (connu?.chantrea_rappele) {
            return _t("Lot %(lot)s of %(product)s is recalled: do not sell it, put the box aside and tell the pharmacist.", {
                lot: nom,
                product: product.display_name,
            });
        }
        if (connu && estPerime(connu.expiration_date, Date.now())) {
            return _t("Lot %(lot)s of %(product)s has expired: it cannot be sold.", {
                lot: nom,
                product: product.display_name,
            });
        }
        if (!connu && !(await this.chantreaLotsVendables(product)).some((lot) => lot.name === nom)) {
            return _t("Lot %(lot)s of %(product)s is not in the stock of this pharmacy.", {
                lot: nom,
                product: product.display_name,
            });
        }
        return null;
    },

    async editLots(product, packLotLinesToEdit) {
        if (!this.chantreaPharmacie || !product.product_tmpl_id?.chantrea_medicament) {
            return super.editLots(...arguments);
        }
        if (!packLotLinesToEdit.length) {
            // Nouvelle ligne : le lot qui périme le premier, sans rien demander (FEFO).
            const lots = await this.chantreaLotsVendables(product);
            if (!lots.length) {
                this.dialog.add(AlertDialog, {
                    title: _t("No lot available"),
                    body: _t("No lot of %s can be sold in this pharmacy (expired and recalled lots are excluded).", product.display_name),
                });
                return null;
            }
            return { newPackLotLines: [{ lot_name: lots[0].name }] };
        }
        // Lot changé à la main : refusé s'il est périmé ou absent du stock.
        const resultat = await super.editLots(...arguments);
        if (!resultat) {
            return resultat;
        }
        const noms = [
            ...Object.values(resultat.modifiedPackLotLines || {}),
            ...(resultat.newPackLotLines || []).map((lot) => lot.lot_name),
        ];
        for (const nom of noms) {
            const refus = await this.chantreaRefusLot(product, nom);
            if (refus) {
                this.dialog.add(AlertDialog, { title: _t("Lot refused"), body: refus });
                return null;
            }
        }
        return resultat;
    },

    // --- Équivalents génériques (D65) : même nom générique, dosage et forme ---------------------
    chantreaEquivalents(modele) {
        const cle = modele?.chantrea_cle_generique;
        if (!cle) {
            return [];
        }
        return this.models["product.template"].filter(
            (autre) => autre.id !== modele.id && autre.chantrea_cle_generique === cle && autre.product_variant_ids?.length
        );
    },

    /** Équivalents avec du stock vendable : [{modele, produit, stock}], le plus de stock d'abord. */
    async chantreaEquivalentsEnStock(modele) {
        const resultats = [];
        for (const equivalent of this.chantreaEquivalents(modele)) {
            const produit = equivalent.product_variant_ids[0];
            const lots = await this.chantreaLotsVendables(produit);
            const stock = lots.reduce((total, lot) => total + (lot.product_qty || 0), 0);
            if (stock > 0) {
                resultats.push({ modele: equivalent, produit, stock });
            }
        }
        return resultats.sort((a, b) => b.stock - a.stock);
    },

    /** Choix d'un équivalent par le pharmacien (rien d'automatique) : {modele, produit} ou null. */
    async chantreaChoisirEquivalent(modele, titre) {
        const equivalents = await this.chantreaEquivalentsEnStock(modele);
        if (!equivalents.length) {
            return null;
        }
        return await makeAwaitable(this.dialog, SelectionPopup, {
            title: titre,
            list: equivalents.map((e, index) => ({
                id: index,
                label: _t("%(product)s — %(price)s — %(stock)s in stock", {
                    product: e.modele.display_name,
                    price: this.env.utils.formatCurrency(e.modele.list_price),
                    stock: e.stock,
                }),
                item: e,
            })),
        });
    },

    /** Contre-indications du médicament et interactions avec la vente et les médicaments récents du
     *  patient (D66, lot 34 : selon le patient, controles_patient.js). Rend {textes, cles}, null si refusé. */
    async chantreaVerifierInteractions(order, modele) {
        return this.chantreaControlerMedicament(order, modele);
    },

    async addLineToOrder(vals, order, opts = {}, configure = true) {
        const modele = this.chantreaModele(vals);
        if (!this.chantreaPharmacie || !modele?.chantrea_medicament) {
            return super.addLineToOrder(...arguments);
        }
        // Un médicament à la fois : celui tapé pendant l'ajout du précédent (lot, question au pharmacien)
        // attend qu'il soit sur le ticket, sinon leur interaction échapperait au contrôle (D66).
        const precedent = this.chantreaFileMedicaments || Promise.resolve();
        let liberer;
        this.chantreaFileMedicaments = new Promise((resolve) => (liberer = resolve));
        try {
            await precedent;
            return await this.chantreaAjouterMedicament(vals, order, opts, configure);
        } finally {
            liberer();
        }
    },

    chantreaModele(vals) {
        return typeof vals.product_tmpl_id === "number"
            ? this.data.models["product.template"].get(vals.product_tmpl_id)
            : vals.product_tmpl_id;
    },

    async chantreaAjouterMedicament(vals, order, opts, configure) {
        const modele = this.chantreaModele(vals);
        if (!modele?.chantrea_medicament) {
            return super.addLineToOrder(vals, order, opts, configure);
        }
        // Plus de lot vendable : les équivalents en stock sont proposés (D65).
        if (opts.code?.type !== "lot" && this.chantreaEquivalents(modele).length) {
            const produit = vals.product_id || modele.product_variant_ids[0];
            if (!(await this.chantreaLotsVendables(produit)).length) {
                const choix = await this.chantreaChoisirEquivalent(
                    modele,
                    _t("%s is out of stock: equivalent medicines in stock", modele.display_name)
                );
                if (choix) {
                    return this.chantreaAjouterMedicament(
                        { ...vals, product_tmpl_id: choix.modele, product_id: choix.produit },
                        order,
                        opts,
                        configure
                    );
                }
            }
        }
        // Visa du Ministère absent ou expiré : avertissement ou refus, selon le réglage.
        const visa = controleVisa(modele.chantrea_etat_visa, this.config.chantrea_controle_visa);
        if (visa === "blocage") {
            this.dialog.add(AlertDialog, {
                title: _t("Sale refused"),
                body: _t("%s has no valid Ministry of Health registration (visa).", modele.display_name),
            });
            return;
        }
        if (visa === "avertissement") {
            const confirme = await ask(this.dialog, {
                title: _t("Ministry registration"),
                body: _t("%s has no valid Ministry of Health registration (visa). Sell it anyway?", modele.display_name),
            });
            if (!confirme) {
                return;
            }
        }
        // Allergie connue du client (fiche patient, lot 4) : le pharmacien décide.
        const patient = order.getPartner?.();
        const allergies = allergiesConcernees(modele.chantrea_cles_allergie, patient?.chantrea_allergies_pos);
        if (allergies.length) {
            const confirme = await ask(this.dialog, {
                title: _t("Allergy"),
                body: _t("%(patient)s is allergic to %(allergies)s. Sell %(product)s anyway?", {
                    patient: patient.name,
                    allergies: allergies.join(", "),
                    product: modele.display_name,
                }),
            });
            if (!confirme) {
                return;
            }
            order.chantreaAllergiesConfirmees = true;
        }
        // Contre-indications et interactions (D66) : le pharmacien vérifie et confirme ; c'est noté sur la ligne.
        const alertes = await this.chantreaVerifierInteractions(order, modele);
        if (alertes === null) {
            return;
        }
        // Lot lu dans un code-barres (GS1) : refusé s'il est périmé ou absent du stock.
        if (opts.code?.type === "lot") {
            const produit = vals.product_id || modele.product_variant_ids[0];
            const refus = await this.chantreaRefusLot(produit, opts.code.code);
            if (refus) {
                this.dialog.add(AlertDialog, { title: _t("Lot refused"), body: refus });
                return;
            }
        }
        const line = await super.addLineToOrder(vals, order, opts, configure);
        if (!line || line.qty < 0) {
            return line;
        }
        // Posologie habituelle du médicament (D63), modifiable par « Posology ».
        appliquerPosologieHabituelle(line);
        if (alertes.textes.length) {
            line.update({
                chantrea_alertes: [line.chantrea_alertes, ...alertes.textes].filter(Boolean).join("\n"),
                chantrea_controles: ajouterCles(line.chantrea_controles, alertes.cles),
            });
        }
        if (modele.chantrea_delivrance === "conseil") {
            this.notification.add(_t("%s: give the pharmacist's advice.", modele.display_name), { type: "info" });
        }
        const demande = exigence(this.config, modele);
        if (demande && !line.chantrea_delivrance_id) {
            if (!(await this.chantreaDemanderDelivrance(order, line, modele, demande))) {
                line.delete();
                return;
            }
        }
        return line;
    },

    /** Ordonnances saisies dans la vente, une par n° / prescripteur / date (D159) : [{principale, lignes,
     *  stupefiant}]. La principale est la saisie qui couvre le plus de médicaments (une reprise sans accord
     *  s'y ajoute) ; « lignes » compte tous les médicaments de l'ordonnance, sans la ligne en cours. */
    chantreaOrdonnancesDeLaVente(order, ligneEnCours) {
        const groupes = new Map();
        const parSaisie = new Map();
        for (const delivrance of order.chantrea_delivrance_ids || []) {
            if (delivrance.type !== "ordonnance") {
                continue;
            }
            const cle = cleOrdonnance(delivrance);
            if (!groupes.has(cle)) {
                groupes.set(cle, { saisies: [], lignes: 0 });
            }
            groupes.get(cle).saisies.push(delivrance);
            parSaisie.set(delivrance.uuid, { lignes: 0, stupefiant: false });
        }
        for (const ligne of order.getOrderlines()) {
            const delivrance = ligne.chantrea_delivrance_id;
            if (ligne === ligneEnCours || !(ligne.qty > 0) || !parSaisie.has(delivrance?.uuid)) {
                continue;
            }
            groupes.get(cleOrdonnance(delivrance)).lignes += 1;
            const saisie = parSaisie.get(delivrance.uuid);
            saisie.lignes += 1;
            saisie.stupefiant ||= ligne.product_id?.product_tmpl_id?.chantrea_delivrance === "stupefiant";
        }
        return [...groupes.values()].map((groupe) => {
            const principale = groupe.saisies.reduce((a, b) =>
                parSaisie.get(b.uuid).lignes > parSaisie.get(a.uuid).lignes ? b : a
            );
            return { principale, lignes: groupe.lignes, stupefiant: parSaisie.get(principale.uuid).stupefiant };
        });
    },

    /** Ordonnance ou dérogation pour une ligne, validée par un pharmacien. Faux si la vente du
     *  médicament est abandonnée ; vrai aussi pour une vente sans ordonnance quand elle est facultative. */
    /** Pharmaciens de la caisse, mode de validation et pharmacien connecté (D43). */
    chantreaContexteValidation() {
        const pharmaciens = this.models["hr.employee"]?.filter((e) => e.chantrea_pharmacien) || [];
        const caissier = this.getCashier?.();
        const modeValidation = this.config.chantrea_validation_serveur || "non";
        const pharmacienConnecte =
            modeValidation === "non" && caissier?.chantrea_pharmacien && !this.config.chantrea_pin_pharmacien_connecte
                ? caissier
                : null;
        return {
            pharmaciens,
            pharmacienConnecte,
            modeValidation,
            verifier: (employe, code, uuid, ...objet) =>
                this.data.call("hr.employee", "chantrea_verifier_code", [employe, code, uuid, ...objet]),
        };
    },

    /** Accord d'un pharmacien pour une remise au-delà du plafond ou un retour (D61). */
    async chantreaDemanderAccord(order, besoin, lignes) {
        const contexte = this.chantreaContexteValidation();
        if (!contexte.pharmaciens.length) {
            this.dialog.add(AlertDialog, {
                title: _t("No pharmacist"),
                body: _t("A pharmacist must approve this discount or refund, but no pharmacist is set up on this till."),
            });
            return false;
        }
        const details = [];
        if (besoin.remises.length) {
            details.push(
                _t("Discount above %(limit)s %%: %(products)s", {
                    limit: this.config.chantrea_remise_max,
                    products: besoin.remises.join(", "),
                })
            );
        }
        if (besoin.retour) {
            details.push(_t("Refund"));
        }
        const plafond = plafondAccord(lignes);
        const accord = await makeAwaitable(this.dialog, AccordDialog, {
            ...contexte,
            details,
            uuid: order.uuid,
            objet: "accord",
            plafond,
        });
        if (!accord) {
            return false;
        }
        order.update({
            chantrea_accord_employe_id: accord.pharmacien,
            chantrea_accord_jeton: accord.jeton || false,
            chantrea_accord_motif: accord.motif,
            chantrea_accord_plafond: plafond,
        });
        return true;
    },

    async chantreaDemanderDelivrance(order, line, modele, demande = "obligatoire") {
        const contexte = this.chantreaContexteValidation();
        if (!contexte.pharmaciens.length) {
            if (demande === "facultative") {
                return true;
            }
            this.dialog.add(AlertDialog, {
                title: _t("No pharmacist"),
                body: _t(
                    "A pharmacist must approve this medicine, but no pharmacist is set up on this till " +
                        "(employees with « Pharmacist » ticked, and « Log in with Employees » enabled)."
                ),
            });
            return false;
        }
        // Ordonnances déjà saisies dans la vente : reprises sans nouvel accord, sauf stupéfiant ou au-delà du
        // seuil (D159).
        const ordonnances = this.chantreaOrdonnancesDeLaVente(order, line);
        const reprises = {};
        for (const ordonnance of ordonnances) {
            reprises[ordonnance.principale.uuid] = {
                lignes: ordonnance.lignes,
                motif: accordPourReprise({
                    stupefiant: modele.chantrea_delivrance === "stupefiant",
                    stupefiantDejaSurOrdonnance: ordonnance.stupefiant,
                    lignesSurOrdonnance: ordonnance.lignes,
                    seuil: this.config.chantrea_ordonnance_reprise_max || 0,
                }),
            };
        }
        const saisie = await makeAwaitable(this.dialog, DelivranceDialog, {
            ...contexte,
            produit: modele.display_name,
            delivrance: modele.chantrea_delivrance,
            existantes: ordonnances.map((ordonnance) => ordonnance.principale),
            reprises,
            facultative: demande === "facultative",
        });
        if (!saisie) {
            return false;
        }
        if (saisie.sansOrdonnance) {
            return true;
        }
        if (saisie.existante && saisie.reprise) {
            // Nouvel accord : même ordonnance, saisie à part avec le pharmacien qui vient de l'approuver.
            const e = saisie.existante;
            const copie = this.models["chantrea.delivrance"].create({
                uuid: saisie.reprise.uuid,
                jeton_validation: saisie.reprise.jeton_validation,
                type: "ordonnance",
                patient_nom: e.patient_nom,
                patient_age: e.patient_age,
                patient_telephone: e.patient_telephone,
                prescripteur_nom: e.prescripteur_nom,
                prescripteur_etablissement: e.prescripteur_etablissement,
                date_ordonnance: e.date_ordonnance,
                numero_ordonnance: e.numero_ordonnance,
                order_id: order,
                employe_validateur_id: saisie.pharmacien,
                date_validation: DateTime.now(),
            });
            line.update({ chantrea_delivrance_id: copie });
            return true;
        }
        if (saisie.existante) {
            line.update({ chantrea_delivrance_id: saisie.existante });
            return true;
        }
        const { valeurs, pharmacien } = saisie;
        const delivrance = this.models["chantrea.delivrance"].create({
            ...valeurs,
            date_ordonnance: valeurs.date_ordonnance ? DateTime.fromISO(valeurs.date_ordonnance) : false,
            order_id: order,
            employe_validateur_id: pharmacien,
            date_validation: DateTime.now(),
        });
        line.update({ chantrea_delivrance_id: delivrance });
        return true;
    },
});

// Code GS1 (DataMatrix) avec date de péremption (AI 17) : médicament périmé refusé au scan.
patch(ProductScreen.prototype, {
    async _barcodeGS1Action(parsed_results) {
        const peremption = parsed_results.find((element) => element.type === "expiration_date");
        if (this.pos.chantreaPharmacie && peremption?.value instanceof Date) {
            const finDuJour = new Date(peremption.value);
            finDuJour.setHours(23, 59, 59, 999);
            if (finDuJour.getTime() < Date.now()) {
                this.sound.play("scan-error");
                this.dialog.add(AlertDialog, {
                    title: _t("Expired medicine"),
                    body: _t("The scanned box expired on %s: it cannot be sold.", peremption.value.toLocaleDateString()),
                });
                return;
            }
        }
        return super._barcodeGS1Action(...arguments);
    },
});

// Paiement : impossible tant qu'un médicament sur ordonnance n'a pas sa délivrance validée.
patch(OrderPaymentValidation.prototype, {
    async isOrderValid(isForceValidate) {
        if (this.pos.chantreaPharmacie) {
            const manquantes = lignesSansDelivrance(this.order);
            if (manquantes.length) {
                this.pos.dialog.add(AlertDialog, {
                    title: _t("Prescription required"),
                    body: _t(
                        "These medicines need a prescription or an exception approved by a pharmacist: %s. " +
                            "Remove them and add them again to enter it.",
                        manquantes.map((line) => line.product_id.display_name).join(", ")
                    ),
                });
                return false;
            }
        }
        // Fin de lot : la quantité est répartie sur les lots suivants (une ligne par lot).
        if (this.pos.chantreaPharmacie) {
            const reparties = await this.pos.chantreaRepartirLots(this.order);
            if (reparties.length) {
                this.pos.notification.add(
                    _t("Not enough left in the lot: split over the next lots (first to expire first). %s", reparties.join("; ")),
                    { type: "warning", sticky: true }
                );
            }
        }
        // Client choisi après les médicaments : allergies rappelées avant le paiement.
        const conflits = this.pos.chantreaPharmacie ? conflitsAllergies(this.order) : [];
        if (conflits.length && !this.order.chantreaAllergiesConfirmees) {
            const confirme = await ask(this.pos.dialog, {
                title: _t("Allergy"),
                body: _t("%(patient)s is allergic to: %(details)s. Validate the sale anyway?", {
                    patient: this.order.getPartner().name,
                    details: conflits.map((c) => `${c.produit} (${c.allergies.join(", ")})`).join("; "),
                }),
            });
            if (!confirme) {
                return false;
            }
            this.order.chantreaAllergiesConfirmees = true;
        }
        // Patient choisi après les médicaments ou par une commande à distance : âge, grossesse, allaitement et
        // interactions avec ses médicaments récents, confirmés avant le paiement (lot 34, D149, D151).
        if (this.pos.chantreaPharmacie && !(await this.pos.chantreaControlesPatient(this.order))) {
            return false;
        }
        // Remise au-delà du plafond ou retour : accord d'un pharmacien (D61), redemandé si la vente va au-delà
        // de ce qu'il a approuvé (remise plus forte, retour plus gros).
        if (this.pos.chantreaPharmacie) {
            const lignes = this.order.getOrderlines().map((line) => ({
                qty: line.qty,
                discount: line.chantreaRemiseSoumiseAccord,
                price_unit: line.price_unit,
                nom: line.product_id.display_name,
            }));
            const besoin = besoinAccord(lignes, this.pos.config.chantrea_remise_max, this.pos.config.chantrea_retour_accord);
            const couvert =
                this.order.chantrea_accord_employe_id && accordCouvre(this.order.chantrea_accord_plafond, lignes);
            if (besoin.requis && !couvert && !(await this.pos.chantreaDemanderAccord(this.order, besoin, lignes))) {
                return false;
            }
        }
        return super.isOrderValid(...arguments);
    },
});

// Lignes effacées avant le paiement (D61) : journalisées avec la vente (produit, quantité, prix,
// heure, employé), envoyées au serveur avec elle.
patch(PosOrder.prototype, {
    removeOrderline(line) {
        // Quantité souvent déjà ramenée à 0 au pavé (⌫ ⌫) : la ligne est journalisée quand même ; pas
        // un remplacement par un équivalent (D65).
        if (this.config?.chantrea_pharmacie_id && this.state === "draft" && line?.product_id && !this.chantreaSubstitution) {
            let journal = [];
            try {
                journal = JSON.parse(this.chantrea_lignes_effacees || "[]");
            } catch {
                journal = [];
            }
            journal.push({
                produit: line.product_id.display_name,
                qte: line.qty || 0,
                prix: line.price_unit,
                heure: new Date().toISOString(),
                employe: this.employee_id?.name || this.user_id?.name || "",
            });
            this.chantrea_lignes_effacees = JSON.stringify(journal);
        }
        return super.removeOrderline(...arguments);
    },
});

patch(PosOrderline.prototype, {
    /** Part de la remise donnée à la caisse, soumise au plafond et à l'accord d'un pharmacien (D61) ;
     *  prolongé par le déstockage (lot 32), dont la remise est validée par un manager. */
    get chantreaRemiseSoumiseAccord() {
        return this.discount;
    },

    /** Posologie de la ligne en khmer et en anglais (D63), pour l'écran de vente et le ticket. */
    get chantreaPhrasesPosologie() {
        return this.product_id?.product_tmpl_id?.chantrea_medicament ? phrasesLigne(this) : null;
    },
});
