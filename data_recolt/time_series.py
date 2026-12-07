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
DOSSIER_PRINCIPAL = "./data/"

commodities = {
    # --- 1. MÉTAUX PRÉCIEUX ---
    # Or (Gold)
    "Or": "GLD",
    # Argent (Silver)
    "Argent": "SLV",
    # Platine (Platinum)
    "Platine": "PPLT",
    # Palladium
    "Palladium": "PALL",

    # --- 2. MÉTAUX INDUSTRIELS & LOURDS ---
    # Cuivre (Copper)
    "Cuivre": "CPER",
    # Plomb (Lead)
    "Plomb": "PB",
    # Zinc
    "Zinc": "DBB",
    # Aluminium
    "Aluminium": "JJU",
    # Nickel
    "Nickel": "JJN",
    # Étain (Tin)
    "Étain": "JJT",
    # Minerai de fer (Iron Ore - Proxy Vale)
    "Minerai de fer": "VALE",
    # Lithium
    "Lithium": "LIT",
    # Cobalt & Métaux pour batteries
    "Cobalt & métaux pour batteries": "BATT",

    # --- 3. ÉNERGIE ---
    # Pétrole Brent (Brent Crude)
    "Pétrole Brent": "BNO",
    # Pétrole WTI (WTI Crude)
    "Pétrole WTI": "USO",
    # Gaz Naturel (Natural Gas)
    "Gaz naturel": "UNG",
    # Fioul domestique (Heating Oil)
    "Fioul domestique": "UHN",
    # Essence sans plomb (RBOB Gasoline)
    "Essence sans plomb": "UGA",
    # Charbon (Coal - Proxy Peabody Energy)
    "Charbon": "BTU",
    # Uranium
    "Uranium": "URA",

    # --- 4. AGRICULTURE & SOFTS ---
    # Blé (Wheat)
    "Blé": "WEAT",
    # Maïs (Corn)
    "Maïs": "CORN",
    # Soja (Soybeans)
    "Soja": "SOYB",
    # Sucre (Sugar)
    "Sucre": "CANE",
    # Café (Coffee)
    "Café": "JO",
    # Cacao (Cocoa)
    "Cacao": "NIB",
    # Coton (Cotton)
    "Coton": "BAL",
    # Riz & Huile de Palme (Panier agricole global)
    "Riz & huile de palme": "DBA",

    # --- 5. ÉLEVAGE & VIANDE ---
    # Bovins de boucherie, Bovins d'engraissement & Porcs charcutiers (Panier bétail)
    "Bovins de boucherie, bovins d'engraissement & porcs charcutiers": "COW",

    # --- 6. AUTRES RESSOURCES ESSENTIELLES ---
    # Lait (Milk - Proxy industrie laitière Kraft Heinz)
    "Lait": "KHC",
    # Bois de charpente (Lumber)
    "Bois de charpente": "WOOD",
    # Crédits Carbone (Carbon Allowances)
    "Crédits carbone": "KRBN",

    # --- 7. MONNAIES (FOREX) ---
    # Euro / Dollar US
    "Euro / Dollar US": "EUR/USD",
    # Livre Sterling / Dollar US
    "Livre sterling / Dollar US": "GBP/USD",
    # Indice Dollar US (Force globale du dollar)
    "Indice Dollar US": "UUP",
    # Dollar US / Dirham Marocain
    "Dollar US / Dirham marocain": "USD/MAD",
    # Dollar US / Dirham des Émirats (AED)
    "Dollar US / Dirham des Émirats": "USD/AED",
    # Dollar US / Peso Mexicain
    "Dollar US / Peso mexicain": "USD/MXN",
    # Dollar US / Peso Argentin
    "Dollar US / Peso argentin": "USD/ARS",
    # Dollar US / Peso Chilien
    "Dollar US / Peso chilien": "USD/CLP",

    # --- 8. COMPOSANTS INFORMATIQUES & SEMI-CONDUCTEURS ---
    # Indice Global Semi-conducteurs
    "Indice global des semi-conducteurs": "SMH",
    # Mémoire RAM & Stockage Flash NAND (Micron Technology)
    "Mémoire RAM & stockage Flash NAND": "MU",
    # Processeurs CPU & GPU (AMD)
    "Processeurs CPU & GPU (AMD)": "AMD",
    # Processeurs CPU (Intel)
    "Processeurs CPU (Intel)": "INTC",
    # Cartes Graphiques GPU & IA (Nvidia)
    "Cartes graphiques GPU & IA (Nvidia)": "NVDA",
    # Fonderie & Fabrication de puces (TSMC)
    "Fonderie & fabrication de puces (TSMC)": "TSM",
    # Machines de gravure de puces (ASML)
    "Machines de gravure de puces (ASML)": "ASML",
}

intervals = ["1day", "1week", "1month"]
api_key = os.environ["TWELVE_DATA_API_KEY"]
# ================================
# URL DE L'API JSON
# ================================
for commodity in commodities.values():
    for interval in intervals:
        url_api= f"https://api.twelvedata.com/time_series?apikey={api_key}&symbol={commodity}&interval={interval}&country=United States"

    # ================================
    # RÉCUPÉRATION DES DONNÉES
    # ================================
        try:

            response = requests.get(url_api, timeout=600)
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