// Conseil au comptoir selon le patient (lot 34) : âge, grossesse et allaitement (D151) ; contrôles refaits
// quand le patient est choisi ou changé après les médicaments, et avant le paiement (D149). Les clés des
// contrôles confirmés vont sur les lignes : le serveur refait le contrôle à la synchronisation.
import { _t } from "@web/core/l10n/translation";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { ask, makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { AccordDialog } from "@chantrea_pharmacie_pos/js/accord_dialog";
import { SanteDialog } from "@chantrea_pharmacie_pos/js/sante_dialog";
import {
    ageAu,
    ajouterCles,
    cleInteraction,
    contreIndications,
    contreIndicationsPatient,
    interactionsTrouvees,
    produitsApprouves,
} from "@chantrea_pharmacie_pos/js/regles";

const { DateTime } = luxon;

function modeleDeLigne(line) {
    return line.product_id?.product_tmpl_id;
}

patch(PosStore.prototype, {
    /** Âge, grossesse, allaitement du client de la vente : fiche (avec consentement) puis réponses de la vente. */
    chantreaSante(order) {
        const patient = order.getPartner?.();
        if (!patient) {
            return null;
        }
        const fiche = patient.chantrea_sante_pos || { age: null, enceinte: null, allaite: null };
        const ici = order.chantreaSanteVente?.[patient.id] || {};
        return { ...fiche, ...ici };
    },

    /** Demande au patient ce qui manque pour ces médicaments ; faux si le caissier renonce. */
    async chantreaCompleterSante(order, modeles) {
        const patient = order.getPartner?.();
        if (!patient) {
            return true;
        }
        const sante = this.chantreaSante(order);
        const questions = new Set();
        const concernes = [];
        for (const modele of modeles) {
            const { manque } = contreIndicationsPatient(modele, sante);
            if (manque.length) {
                manque.forEach((q) => questions.add(q));
                concernes.push(modele.display_name);
            }
        }
        if (!questions.size) {
            return true;
        }
        const aujourdhui = DateTime.now().toISODate();
        const reponse = await makeAwaitable(this.dialog, SanteDialog, {
            patient: patient.name || "",
            questions: ["age", "grossesse", "allaitement"].filter((q) => questions.has(q)),
            medicaments: concernes,
            enregistre: Boolean(patient.chantrea_sante_pos),
            aujourdhui,
        });
        if (!reponse) {
            return false;
        }
        const ici = { ...(order.chantreaSanteVente?.[patient.id] || {}) };
        if (reponse.naissance) {
            ici.age = ageAu(reponse.naissance, aujourdhui);
        }
        if (reponse.enceinte !== null) {
            ici.enceinte = reponse.enceinte;
        }
        if (reponse.allaite !== null) {
            ici.allaite = reponse.allaite;
        }
        order.chantreaSanteVente = { ...(order.chantreaSanteVente || {}), [patient.id]: ici };
        // Consentement : la réponse va sur la fiche (seulement ce qui est connu, jamais un « non »).
        if (patient.chantrea_sante_pos) {
            const valeurs = {};
            if (reponse.naissance) {
                valeurs.date_naissance = reponse.naissance;
            }
            if (reponse.enceinte) {
                valeurs.terme = reponse.terme || true;
            }
            if (reponse.allaite) {
                valeurs.allaite = true;
            }
            if (Object.keys(valeurs).length) {
                try {
                    const nouvelles = await this.data.call("res.partner", "chantrea_noter_sante", [patient.id, valeurs]);
                    if (nouvelles) {
                        patient.chantrea_sante_pos = nouvelles;
                    }
                } catch {
                    this.notification.add(
                        _t("The answer could not be saved on the patient's form (offline): it is used for this sale."),
                        { type: "warning" }
                    );
                }
            }
        }
        return true;
    },

    /** Interactions chargées par la caisse (champs recopiés : ceux d'un enregistrement sont des accesseurs). */
    chantreaInteractions() {
        return (this.models["chantrea.interaction"]?.getAll() || []).map((i) => ({
            id: i.id,
            a_dci: i.a_dci,
            a_classe: i.a_classe_id?.id || false,
            b_dci: i.b_dci,
            b_classe: i.b_classe_id?.id || false,
            gravite: i.gravite,
            conseil_en: i.conseil_en,
            conseil_km: i.conseil_km,
        }));
    },

    /**
     * Alertes d'un médicament : [{cle, niveau, texte, modeleId}]. Contre-indications du patient (ou rappel sans
     * patient), interactions avec les médicaments du patient des 30 derniers jours et, à l'ajout, avec la vente.
     */
    chantreaAlertesMedicament(order, modele, avecVente) {
        const alertes = [];
        const patient = order.getPartner?.();
        if (patient) {
            for (const ci of contreIndicationsPatient(modele, this.chantreaSante(order)).alertes) {
                alertes.push({ ...ci, texte: `${modele.display_name}: ${ci.texte}`, modeleId: modele.id });
            }
        } else {
            const ci = contreIndications(modele);
            if (ci.length) {
                alertes.push({ cle: null, texte: `${modele.display_name}: ${ci.join("; ")}`, modeleId: modele.id });
            }
        }
        const interactions = this.chantreaInteractions();
        if (!interactions.length || !modele.chantrea_cles_allergie) {
            return alertes;
        }
        const autres = [];
        if (avecVente) {
            for (const l of order.getOrderlines()) {
                const m = modeleDeLigne(l);
                if (l.qty > 0 && m?.chantrea_medicament && m.id !== modele.id) {
                    autres.push({ nom: l.product_id.display_name, cles: m.chantrea_cles_allergie, source: "vente" });
                }
            }
        }
        for (const recent of patient?.chantrea_medicaments_recents || []) {
            if (recent.id !== modele.id && recent.nom !== modele.display_name) {
                autres.push({ id: recent.id, nom: recent.nom, cles: { dci: recent.dci, classes: recent.classes }, source: "patient" });
            }
        }
        const nouveau = { nom: modele.display_name, cles: modele.chantrea_cles_allergie };
        for (const { interaction, autre } of interactionsTrouvees(nouveau, autres, interactions)) {
            const historique = autre.source === "patient";
            alertes.push({
                cle: historique && autre.id ? cleInteraction(interaction.id, autre.id) : null,
                texte:
                    `${modele.display_name} + ${autre.nom} ${historique ? _t("(patient, last 30 days)") : ""} — ` +
                    interaction.conseil_en +
                    (interaction.conseil_km ? ` / ${interaction.conseil_km}` : ""),
                modeleId: modele.id,
            });
        }
        return alertes;
    },

    /** Une fenêtre pour toutes les alertes ; contre-indiqué au patient : accord d'un pharmacien (D151). */
    async chantreaConfirmerAlertes(order, alertes) {
        if (!alertes.length) {
            return true;
        }
        const confirme = await ask(this.dialog, {
            title: _t("Check before selling"),
            body: alertes.map((a) => a.texte).join("\n"),
            confirmLabel: _t("Checked, sell"),
            cancelLabel: _t("Do not sell"),
        });
        if (!confirme) {
            return false;
        }
        const contreIndiques = alertes.filter((a) => a.niveau === "contre_indique").map((a) => a.modeleId);
        if (!contreIndiques.length) {
            return true;
        }
        const contexte = this.chantreaContexteValidation();
        if (!contexte.pharmaciens.length) {
            this.dialog.add(AlertDialog, {
                title: _t("No pharmacist"),
                body: _t("A pharmacist must approve a medicine contraindicated for this patient, but no pharmacist is set up on this till."),
            });
            return false;
        }
        const plafond = produitsApprouves(order.chantrea_ci_produits, contreIndiques);
        const accord = await makeAwaitable(this.dialog, AccordDialog, {
            ...contexte,
            details: alertes.filter((a) => a.niveau === "contre_indique").map((a) => a.texte),
            uuid: order.uuid,
            objet: "contre_indication",
            plafond,
        });
        if (!accord) {
            return false;
        }
        order.update({
            chantrea_ci_employe_id: accord.pharmacien,
            chantrea_ci_jeton: accord.jeton || false,
            chantrea_ci_motif: accord.motif,
            chantrea_ci_produits: plafond,
        });
        return true;
    },

    /** Contrôles d'un médicament à l'ajout : {textes, cles}, ou null si la vente du médicament est abandonnée. */
    async chantreaControlerMedicament(order, modele) {
        if (!(await this.chantreaCompleterSante(order, [modele]))) {
            return null;
        }
        const alertes = this.chantreaAlertesMedicament(order, modele, true);
        if (!(await this.chantreaConfirmerAlertes(order, alertes))) {
            return null;
        }
        return { textes: alertes.map((a) => a.texte), cles: alertes.map((a) => a.cle).filter(Boolean) };
    },

    /** Patient choisi ou changé après les médicaments, ou paiement : contrôles pas encore confirmés. Faux si
     *  le caissier renonce (le paiement attend : retirer les médicaments ou confirmer). */
    async chantreaControlesPatient(order) {
        if (!order?.getPartner?.()) {
            return true;
        }
        const lignes = order.getOrderlines().filter((l) => l.qty > 0 && modeleDeLigne(l)?.chantrea_medicament);
        if (!lignes.length) {
            return true;
        }
        if (!(await this.chantreaCompleterSante(order, lignes.map(modeleDeLigne)))) {
            return false;
        }
        const aConfirmer = [];
        for (const line of lignes) {
            const deja = new Set((line.chantrea_controles || "").split(",").filter(Boolean));
            const alertes = this.chantreaAlertesMedicament(order, modeleDeLigne(line), false).filter(
                (a) => a.cle && !deja.has(a.cle)
            );
            if (alertes.length) {
                aConfirmer.push({ line, alertes });
            }
        }
        if (!aConfirmer.length) {
            return true;
        }
        if (!(await this.chantreaConfirmerAlertes(order, aConfirmer.flatMap((x) => x.alertes)))) {
            return false;
        }
        for (const { line, alertes } of aConfirmer) {
            line.update({
                chantrea_alertes: [line.chantrea_alertes, ...alertes.map((a) => a.texte)].filter(Boolean).join("\n"),
                chantrea_controles: ajouterCles(line.chantrea_controles, alertes.map((a) => a.cle)),
            });
        }
        return true;
    },

    async selectPartner(currentOrder = this.getOrder()) {
        const avant = currentOrder?.getPartner?.();
        const resultat = await super.selectPartner(...arguments);
        const apres = currentOrder?.getPartner?.();
        if (this.chantreaPharmacie && currentOrder && apres !== avant) {
            // Autre patient : ce qui avait été confirmé pour le précédent ne vaut plus.
            for (const line of currentOrder.getOrderlines()) {
                if (line.chantrea_controles) {
                    line.update({ chantrea_controles: "" });
                }
            }
            if (currentOrder.chantrea_ci_employe_id) {
                currentOrder.update({
                    chantrea_ci_employe_id: false,
                    chantrea_ci_jeton: false,
                    chantrea_ci_motif: false,
                    chantrea_ci_produits: false,
                });
            }
            if (apres) {
                await this.chantreaControlesPatient(currentOrder);
            }
        }
        return resultat;
    },
});
