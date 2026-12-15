import json
from datetime import date
from pathlib import Path
from typing import Any

# Le chemin est calculé depuis ce fichier, pas depuis le dossier de lancement d'Uvicorn.
COMMODITY_FOLDER = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "Series_temporelles"
)


def get_time_series_by_interval(
    commodity: str,
    interval: str,
) -> list[dict[str, Any]]:
    """Renvoie les séries temporelles pour une ressource donnée dans un intervalle spécifique."""
    commodity_folder = (COMMODITY_FOLDER / commodity / interval).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des ressources.
    try:
        commodity_folder.relative_to(COMMODITY_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Interval introuvable")

    if not commodity_folder.is_dir():
        raise FileNotFoundError("Interval introuvable")

    matching_commodities = []

    # Chaque ressource est stockée dans son propre dossier avec un fichier JSON.
    for commodity_path in sorted(commodity_folder.glob("*/*.json")):
        with commodity_path.open(encoding="utf-8") as file:
            commodity_data = json.load(file)

            matching_commodities.append(commodity_data)

    return matching_commodities



def get_time_series_by_type(
    commodity: str
) -> list[dict[str, Any]]:
    """Renvoie les séries temporelles pour une ressource donnée."""
    commodity_folder = (COMMODITY_FOLDER / commodity).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des ressources.
    try:
        commodity_folder.relative_to(COMMODITY_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Ressource introuvable")

    if not commodity_folder.is_dir():
        raise FileNotFoundError("Ressource introuvable")

    matching_commodities = []

    # Chaque ressource est stockée dans son propre dossier avec un fichier JSON.
    for commodity_path in sorted(commodity_folder.glob("*/*.json")):
        with commodity_path.open(encoding="utf-8") as file:
            commodity_data = json.load(file)

            matching_commodities.append(commodity_data)

    return matching_commodities