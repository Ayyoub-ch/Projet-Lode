
# ================================
# IMPORT DES BIBLIOTHÈQUES
# ================================
import requests    # Pour récupérer les données depuis l'API
import os          # Pour créer des dossiers et gérer les fichiers
import json        # Pour manipuler et sauvegarder les fichiers JSON
import time        # Pour respecter la limite de requêtes de l'API
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ================================
# CONFIGURATION DES DOSSIERS
# ================================


# Dossier principal
DOSSIER_PRINCIPAL = "./data/Prix_commodities"

commodities = [
    
]


# ================================
# URL DE L'API JSON
# ================================
api_key = os.environ["TWELVE_DATA_API_KEY"]
for country in countries:
    url_api= f"https://api.twelvedata.com/price?apikey={api_key}&symbol=NVDA&country=United States"

# ================================
# RÉCUPÉRATION DES DONNÉES
# ================================
    try:

        response = requests.get(url_api, headers=headers, timeout=600)
        response.raise_for_status()  # Lève une erreur si problème réseau
        
        # Conversion de la réponse en JSON Python
        reponse_json = response.json()
        teams_data = reponse_json.get("response", [])
        print(f" {len(teams_data)} equipes recuperees depuis l'API")
        
    except requests.exceptions.RequestException as e:
        print(f" Erreur lors de la recuperation des donnees depuis l'API: {e}")
        exit(1)  # Quitte le script avec un code d'erreur
        
    # ================================
    # TRAITEMENT DE CHAQUE EQUIPE
    # ================================ 