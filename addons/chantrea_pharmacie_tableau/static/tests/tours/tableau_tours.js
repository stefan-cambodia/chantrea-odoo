// Tour de la page du tableau de bord (tests/test_tableau.py, D71).
import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("chantrea_pharmacie_tableau_page", {
    steps: () => [
        {
            content: "chiffre d'affaires du mois (aucune vente)",
            trigger: ".o_chantrea_tuile_ca .o_chantrea_valeur:contains(0.00)",
        },
        {
            content: "graphique dessiné",
            trigger: ".o_chantrea_graphique canvas",
        },
        {
            content: "deux pharmacies : tableau par pharmacie",
            trigger: ".o_chantrea_par_pharmacie tbody tr:nth-child(2)",
        },
        {
            content: "lots périmés en stock signalés",
            trigger: ".o_chantrea_attention .fa-exclamation-circle",
        },
        {
            content: "une seule pharmacie",
            trigger: ".o_chantrea_choix_pharmacie",
            run: "selectByLabel Phnom Penh (test)",
        },
        {
            content: "plus de tableau par pharmacie",
            trigger: ".o_chantrea_tableau:not(:has(.o_chantrea_par_pharmacie))",
        },
        {
            content: "semaine",
            trigger: ".o_chantrea_periode_week",
            run: "click",
        },
        {
            content: "semaine précédente",
            trigger: ".o_chantrea_periode_week.active",
        },
        {
            trigger: ".o_chantrea_avant",
            run: "click",
        },
        {
            content: "semaine dernière",
            trigger: ".o_chantrea_suivant:enabled",
        },
        {
            content: "année en cours",
            trigger: ".o_chantrea_periode_year",
            run: "click",
        },
        {
            trigger: ".o_chantrea_periode_year.active",
        },
        {
            content: "la tuile ouvre l'analyse des ventes",
            trigger: ".o_chantrea_tuile_ca",
            run: "click",
        },
        {
            trigger: ".o_pivot_view",
        },
    ],
});
