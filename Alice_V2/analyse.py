"""Analyse des relevés météo : comparaison des stations entre elles (version 2, corrigée)."""

from statistics import mean


def moyennes_par_station(releves):
    """Calcule une seule fois la moyenne de chaque station.

    releves[station][jour][heure] = température
    """
    return {station: mean(t for jour in jours for t in jour) for station, jours in releves.items()}


def ecarts_entre_stations(releves):
    """Compare chaque paire de stations à partir des moyennes déjà calculées.

    Deux boucles imbriquées au lieu de quatre : complexité O(n^2).
    """
    moyennes = moyennes_par_station(releves)
    ecarts = {}
    for station_a in moyennes:
        for station_b in moyennes:
            if station_a != station_b:
                ecarts[(station_a, station_b)] = abs(moyennes[station_a] - moyennes[station_b])
    return ecarts


def station_la_plus_chaude(releves):
    """Renvoie la station dont la température moyenne est la plus élevée."""
    moyennes = moyennes_par_station(releves)
    return max(moyennes, key=moyennes.get)
