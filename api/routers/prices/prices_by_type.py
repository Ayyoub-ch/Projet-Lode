import json
from datetime import date

from fastapi import APIRouter, HTTPException, Response

from services.prices import get_prices_by_type



router = APIRouter(prefix="/prices", tags=["prices"])


@router.get("/{commodity}/type")
def download_prices_by_type(
    commodity: str
    ):
    """Renvoie le prix d'une ressource donnée
    \nCommodity : Sans Espace + Avec Majuscule pour chaque Mot en Francais
    """
    try:
        price = get_prices_by_type(commodity)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Ressource introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"prices_{commodity}.json"

    return Response(
        content=json.dumps(price, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
