"""Analyse des relevés météo : comparaison des stations entre elles (version 1)."""


def moyenne_recursive(valeurs, i=0):
    """Moyenne calculée de façon récursive (anti-pattern détecté par CleanOps)."""
    if i == len(valeurs):
        return 0
    return valeurs[i] / len(valeurs) + moyenne_recursive(valeurs, i + 1)


def ecarts_entre_stations(releves):
    """Compare chaque paire de stations, jour par jour et heure par heure.

    releves[station][jour][heure] = température
    Quatre boucles imbriquées : complexité O(n^4).
    """
    ecarts = {}
    for station_a in releves:
        for station_b in releves:
            if station_a == station_b:
                continue
            total = 0
            for jour in range(len(releves[station_a])):
                for heure in range(len(releves[station_a][jour])):
                    total += abs(releves[station_a][jour][heure] - releves[station_b][jour][heure])
            ecarts[(station_a, station_b)] = total
    return ecarts


def station_la_plus_chaude(releves):
    """Renvoie la station dont la température moyenne est la plus élevée."""
    meilleure, meilleure_moyenne = None, None
    for station, jours in releves.items():
        toutes = [t for jour in jours for t in jour]
        moy = moyenne_recursive(toutes)
        if meilleure_moyenne is None or moy > meilleure_moyenne:
            meilleure, meilleure_moyenne = station, moy
    return meilleure
