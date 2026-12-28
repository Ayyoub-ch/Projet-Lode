import json
from datetime import date

from fastapi import APIRouter, HTTPException, Response

from services.time_series import get_time_series_by_interval


router = APIRouter(prefix="/time_series", tags=["time_series"])


@router.get("/{commodity}/interval")
def download_time_series_by_interval(
    commodity: str,
    interval: str
    ):
    """Renvoie toutes les séries temporelles pour une ressource donnée en fonction de l'intervalle.
    \nCommodity : Sans Espace + Avec Majuscule pour chaque Mot en Francais
    \nInterval : - Sans Espace + Avec Majuscule pour chaque Mot
    \nInterval : - choix entre : 1day, 1week, 1month
    
    
    """    
    try:
        commodities = get_time_series_by_interval(commodity, interval)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Ressource introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"time_series_{commodity}_{interval}.json"

    return Response(
        content=json.dumps(commodities, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
