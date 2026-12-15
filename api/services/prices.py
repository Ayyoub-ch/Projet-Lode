import json
from datetime import date
from pathlib import Path
from typing import Any

# Le chemin est calculé depuis ce fichier, pas depuis le dossier de lancement d'Uvicorn.
COMMODITY_PRICES_FOLDER = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "Prix_commodities"
)

def get_prices_by_type(
    commodity: str
) -> list[dict[str, Any]]:
    """Renvoie les prix des ressources."""
    commodity_folder = (COMMODITY_PRICES_FOLDER / commodity).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des matchs.
    try:
        commodity_folder.relative_to(COMMODITY_PRICES_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Jeu introuvable")

    if not commodity_folder.is_dir():
        raise FileNotFoundError("Jeu introuvable")

    matching_commodities = []

    for commodity_path in sorted(commodity_folder.glob("/*.json")):
        with commodity_path.open(encoding="utf-8") as file:
            commodity_data = json.load(file)

            matching_commodities.append(commodity_data)

    return matching_commodities
