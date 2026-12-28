import json
from datetime import date

from fastapi import APIRouter, HTTPException, Response

from services.time_series import get_time_series_by_type


router = APIRouter(prefix="/time_series", tags=["time_series"])


@router.get("/{commodity}/type")
def download_time_series_by_type(
    commodity: str
    ):
    """Renvoie toutes les séries temporelles pour une ressource donnée
    \nCommodity : Sans Espace + Avec Majuscule pour chaque Mot en Francais
    """
    date_now = date.today()

    try:
        commodities = get_time_series_by_type(commodity)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Ressource introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"time_series_{commodity}.json"

    return Response(
        content=json.dumps(commodities, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
