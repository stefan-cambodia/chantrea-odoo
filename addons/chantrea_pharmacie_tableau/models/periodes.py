"""Périodes du tableau de bord et comparaison à date égale (D73). Calcul pur, sans base de données."""
from datetime import date, timedelta

from dateutil.relativedelta import relativedelta

PERIODES = ("day", "week", "month", "year")
UN_JOUR = timedelta(days=1)


def bornes(periode, decalage, aujourd_hui):
    """Période choisie (``decalage`` = 0 pour celle d'aujourd'hui, -1 pour la précédente…) et ses deux
    comparaisons, en dates locales, fin exclue : ``{"courante": (debut, fin), "precedente": (debut, fin)
    ou None, "an_dernier": (debut, fin), "en_cours": bool}``.

    La période en cours s'arrête à la fin d'aujourd'hui ; ses comparaisons gardent la même durée écoulée
    (du 1ᵉʳ au 4 décembre contre du 1ᵉʳ au 4 novembre). Jour et semaine se comparent 7 jours et
    52 semaines plus tôt (même jour de la semaine) ; l'année n'a qu'une comparaison, l'an dernier."""
    if periode not in PERIODES:
        raise ValueError(f"Période inconnue : {periode}")
    decalage = min(int(decalage), 0)
    demain = aujourd_hui + UN_JOUR
    if periode == "day":
        debut = aujourd_hui + timedelta(days=decalage)
        fin = debut + UN_JOUR
        return {"courante": (debut, fin), "precedente": (debut - timedelta(days=7), fin - timedelta(days=7)),
                "an_dernier": (debut - timedelta(weeks=52), fin - timedelta(weeks=52)), "en_cours": decalage == 0}
    if periode == "week":
        debut = aujourd_hui - timedelta(days=aujourd_hui.weekday()) + timedelta(weeks=decalage)
        fin = min(debut + timedelta(weeks=1), demain)
        duree = fin - debut
        precedente = debut - timedelta(weeks=1)
        an_dernier = debut - timedelta(weeks=52)
        return {"courante": (debut, fin), "precedente": (precedente, precedente + duree),
                "an_dernier": (an_dernier, an_dernier + duree), "en_cours": fin == demain}
    if periode == "month":
        debut = aujourd_hui.replace(day=1) + relativedelta(months=decalage)
        fin = min(debut + relativedelta(months=1), demain)
        duree = fin - debut

        def meme_duree(depart):
            return depart, min(depart + duree, depart + relativedelta(months=1))

        return {"courante": (debut, fin), "precedente": meme_duree(debut - relativedelta(months=1)),
                "an_dernier": meme_duree(debut - relativedelta(years=1)), "en_cours": fin == demain}
    debut = date(aujourd_hui.year + decalage, 1, 1)
    fin = min(debut + relativedelta(years=1), demain)
    return {"courante": (debut, fin), "precedente": None,
            "an_dernier": (debut - relativedelta(years=1), fin - relativedelta(years=1)), "en_cours": fin == demain}


def mois_du_graphique(fin, nombre=13):
    """Premiers jours des ``nombre`` mois qui finissent avec celui de la veille de ``fin`` (fin exclue)."""
    dernier = (fin - UN_JOUR).replace(day=1)
    return [dernier - relativedelta(months=ecart) for ecart in range(nombre - 1, -1, -1)]
