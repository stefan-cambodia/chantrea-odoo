/**
 * Tableau de bord du gérant (lot 14, D71) : une pharmacie ou toutes, période choisie comparée à date
 * égale (D73), tuiles qui ouvrent les analyses, graphique des 13 derniers mois, points d'attention.
 * Les chiffres et leurs libellés viennent du serveur (chantrea.pharmacie.tableau_de_bord).
 */
import { Component, onWillStart, useEffect, useRef, useState } from "@odoo/owl";
import { formatCurrency } from "@web/core/currency";
import { _t } from "@web/core/l10n/translation";
import { loadBundle } from "@web/core/assets";
import { registry } from "@web/core/registry";
import { user } from "@web/core/user";
import { formatFloat } from "@web/core/utils/numbers";
import { useService } from "@web/core/utils/hooks";
import { evolution, tendance, texteEvolution } from "./calculs";

// Couleurs des pharmacies dans le graphique : contrastées, lisibles en clair comme en sombre.
const COULEURS = ["#0e7c66", "#e58e26", "#3d6cb9", "#b23a48", "#6b8e23", "#7d5ba6", "#2a9bb5", "#8c6d46"];

export class TableauDeBord extends Component {
    static template = "chantrea_pharmacie_tableau.TableauDeBord";
    static props = ["*"];

    setup() {
        this.orm = useService("orm");
        this.actionService = useService("action");
        this.canvas = useRef("graphique");
        this.state = useState({ periode: "month", decalage: 0, pharmacieId: false, donnees: null, erreur: null });
        this.periodes = [
            ["day", _t("Day")],
            ["week", _t("Week")],
            ["month", _t("Month")],
            ["year", _t("Year")],
        ];
        onWillStart(async () => {
            await Promise.all([loadBundle("web.chartjs_lib"), this.charger()]);
        });
        useEffect(
            () => {
                this.dessiner();
                return () => this.graphique?.destroy();
            },
            () => [this.state.donnees, this.canvas.el]
        );
    }

    async charger() {
        try {
            this.state.donnees = await this.orm.call("chantrea.pharmacie", "tableau_de_bord", [], {
                periode: this.state.periode,
                decalage: this.state.decalage,
                pharmacie_id: this.state.pharmacieId,
            });
            this.state.erreur = null;
        } catch (erreur) {
            if (erreur.data?.name !== "odoo.exceptions.AccessError") {
                throw erreur;
            }
            this.state.erreur = erreur.data.message;
        }
    }

    // --- Choix de l'utilisateur -------------------------------------------------
    async choisirPeriode(periode) {
        Object.assign(this.state, { periode, decalage: 0 });
        await this.charger();
    }

    async decaler(pas) {
        this.state.decalage = Math.min(this.state.decalage + pas, 0);
        await this.charger();
    }

    async choisirPharmacie(ev) {
        this.state.pharmacieId = parseInt(ev.target.value) || false;
        await this.charger();
    }

    ouvrir(tuile) {
        if (tuile.action) {
            this.actionService.doAction(tuile.action);
        }
    }

    /** Coche dans le sélecteur de sociétés les branches du tableau, pour que les analyses ouvertes les montrent. */
    afficherToutes() {
        const actives = user.activeCompanies.map((c) => c.id);
        user.activateCompanies([...new Set([...actives, ...this.branchesNonCochees.map((p) => p.company_id)])]);
    }

    // --- Affichage ---------------------------------------------------------------
    get donnees() {
        return this.state.donnees;
    }

    get branchesNonCochees() {
        const actives = new Set(user.activeCompanies.map((c) => c.id));
        const pharmacies = this.donnees.pharmacies.filter(
            (p) => !this.donnees.pharmacie_id || p.id === this.donnees.pharmacie_id
        );
        return pharmacies.filter((p) => !actives.has(p.company_id));
    }

    get comparaisons() {
        const { libelles } = this.donnees;
        const resultat = [];
        if (libelles.precedente) {
            resultat.push({ cle: "precedente", libelle: libelles.precedente });
        }
        resultat.push({ cle: "an_dernier", libelle: libelles.an_dernier });
        return resultat;
    }

    valeur(montant, format) {
        if (format === "monetaire") {
            return formatCurrency(montant || 0, this.donnees.devise_id);
        }
        if (format === "pourcent") {
            return `${formatFloat(montant || 0, { digits: [16, 1] })} %`;
        }
        return formatFloat(montant || 0, { digits: [16, 0] });
    }

    evolutions(tuile) {
        return this.comparaisons.map(({ cle, libelle }) => {
            const evo = evolution(tuile.valeur, tuile[cle], tuile.format);
            return {
                cle,
                libelle,
                texte: texteEvolution(evo, user.lang),
                classe: { bon: "text-success", mauvais: "text-danger", neutre: "text-muted" }[
                    tendance(evo, tuile.sens)
                ],
                reference: tuile[cle] === null ? "" : this.valeur(tuile[cle], tuile.format),
            };
        });
    }

    evolutionLigne(ligne) {
        return texteEvolution(evolution(ligne.ca, ligne.ca_an_dernier, "monetaire"), user.lang);
    }

    dessiner() {
        this.graphique?.destroy();
        if (!this.canvas.el || !this.donnees) {
            return;
        }
        const { series } = this.donnees.graphique;
        this.graphique = new window.Chart(this.canvas.el, {
            type: "bar",
            data: {
                labels: this.donnees.libelles.mois,
                datasets: series.map((serie, index) => ({
                    label: serie.name,
                    data: serie.valeurs,
                    backgroundColor: COULEURS[index % COULEURS.length],
                })),
            },
            options: {
                maintainAspectRatio: false,
                animation: false,
                scales: {
                    x: { stacked: true, grid: { display: false } },
                    y: {
                        stacked: true,
                        ticks: { callback: (v) => formatCurrency(v, this.donnees.devise_id, { humanReadable: true }) },
                    },
                },
                plugins: {
                    legend: { display: series.length > 1, position: "bottom" },
                    tooltip: {
                        callbacks: {
                            label: (contexte) =>
                                `${contexte.dataset.label}: ${formatCurrency(contexte.raw, this.donnees.devise_id)}`,
                        },
                    },
                },
            },
        });
    }
}

registry.category("actions").add("chantrea_pharmacie_tableau.tableau_de_bord", TableauDeBord);
