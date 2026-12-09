"""meteo-cli : récupère des relevés météo et affiche quelques statistiques (version 1)."""

import json
import sys

import requests

from analyse import ecarts_entre_stations, station_la_plus_chaude

URL_API = "https://example.org/api/releves"


def telecharger_releves(ville):
    """Télécharge les relevés d'une ville au format JSON."""
    reponse = requests.get(URL_API, params={"ville": ville}, timeout=10)
    reponse.raise_for_status()
    return reponse.json()


def main():
    ville = sys.argv[1] if len(sys.argv) > 1 else "Rennes"
    releves = telecharger_releves(ville)
    print("Station la plus chaude :", station_la_plus_chaude(releves))
    print(json.dumps({str(k): v for k, v in ecarts_entre_stations(releves).items()}, indent=2))


if __name__ == "__main__":
    main()
