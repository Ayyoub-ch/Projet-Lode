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
            # Laisse passer au plus une requête toutes les 8 secondes.
            time.sleep(DELAI_ENTRE_REQUETES)
            response = requests.get(url_api, timeout=600)
            response.raise_for_status()  # Lève une erreur si problème réseau
            
            # Conversion de la réponse en JSON Python
            reponse_json = response.json()
            commodities_data = reponse_json
            print(f" {len(commodities.values())} ressources recuperees depuis l'API pour '{commodity_name}' - '{interval}'")
            
        except requests.exceptions.RequestException as e:
            print(f" Erreur lors de la recuperation des donnees depuis l'API pour '{commodity_name}' - '{interval}': {e}")
            exit(1)  # Quitte le script avec un code d'erreur
            
        # ================================
        # TRAITEMENT DE CHAQUE RESSOURCE
        # ================================
        if isinstance(commodities_data, dict):
            try:
                # Extraction des meta informations de la resssource
                meta = commodities_data.get("meta", {})
                symbol = meta.get("symbol", "Symbole inconnu")
                interval_commodity = meta.get("interval", "Intervalle inconnu")
                currency = meta.get("currency", "Devise inconnue")
                exchange_timezone = meta.get("exchange_timezone", "Fuseau horaire inconnu")
                exchange = meta.get("exchange", "Bourse inconnue")
                mic_code = meta.get("mic_code", "Code MIC inconnu")
                type = meta.get("type", "Type inconnu")
                
                values = commodities_data.get("values", [])
                valeurs = []
                for value in values:
                    datetime = value.get("datetime", "Date et Heure inconnue")
                    open_price = value.get("open", "Prix d'ouverture inconnu")
                    high_price = value.get("high", "Prix le plus haut inconnu")
                    low_price = value.get("low", "Prix le plus bas inconnu")
                    close_price = value.get("close", "Prix de clôture inconnu")
                    volume = value.get("volume", "Volume inconnu")
                
                    valeurs.append({
                        "DATE": datetime,
                        "PRIX OUVERTURE": open_price,
                        "PRIX PLUS HAUT": high_price,
                        "PRIX PLUS BAS": low_price,
                        "PRIX DE CLÔTURE": close_price,
                        "VOLUME": volume
                    })
                # Création du dossier pour la ressource et l'intervalle si nécessaire
                dossier_league = os.path.join(DOSSIER_PRINCIPAL, f"{commodity_name}", f"{interval}")
                os.makedirs(dossier_league, exist_ok=True)
                
                # Chemin complet du fichier JSON pour la ressource
                chemin_fichier_json = os.path.join(dossier_league, f"{commodity_name}.json")
                
                # Metadonnées et informations de la ressource
                metadata = {
                    "DONNEES GENERALES DE LA RESSOURCE": {
                        "SYMBOL": symbol,
                        "INTERVALLE": interval_commodity,
                        "DEVISE": currency,
                        "FUSEAU HORAIRE DE LA BOURSE": exchange_timezone,
                        "BOURSE": exchange,
                        "CODE MIC": mic_code,
                        "TYPE": type
                    },
                    "VALEURS DE LA RESSOURCE": valeurs
                }
                    
                # Sauvegarde des données dans un fichier JSON
                with open(chemin_fichier_json, 'w', encoding='utf-8') as f:
                    json.dump(metadata, f, ensure_ascii=False, indent=4)
                print(f" Fichier cree '{commodity_name}' : '{interval}' sauvegardees dans '{chemin_fichier_json}'")
            
            except Exception as e:
                print(f" Erreur lors du traitement de la ressource '{commodity_name}' - '{interval}': {e}")