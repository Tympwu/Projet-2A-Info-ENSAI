"""meteo-cli : récupère des relevés météo et affiche quelques statistiques (version 2, corrigée)."""

import json
import sys
from urllib.parse import urlencode
from urllib.request import urlopen

from analyse import ecarts_entre_stations, station_la_plus_chaude

URL_API = "https://example.org/api/releves"


def telecharger_releves(ville):
    """Télécharge les relevés d'une ville au format JSON (bibliothèque standard uniquement)."""
    with urlopen(f"{URL_API}?{urlencode({'ville': ville})}", timeout=10) as reponse:
        return json.loads(reponse.read().decode("utf-8"))


def main():
    ville = sys.argv[1] if len(sys.argv) > 1 else "Rennes"
    releves = telecharger_releves(ville)
    print("Station la plus chaude :", station_la_plus_chaude(releves))
    print(json.dumps({str(k): v for k, v in ecarts_entre_stations(releves).items()}, indent=2))


if __name__ == "__main__":
    main()
