# ================================
# IMPORT DES BIBLIOTHÈQUES
# ================================
import requests    # Pour récupérer les données depuis l'API
import os          # Pour créer des dossiers et gérer les fichiers
import json        # Pour manipuler et sauvegarder les fichiers JSON
import time        # Pour respecter la limite de requêtes de l'API
import sys
from api_config import get_twelve_data_api_key

sys.stdout.reconfigure(encoding="utf-8")

# ================================
# CONFIGURATION DES DOSSIERS
# ================================


# Dossier principal
DOSSIER_PRINCIPAL = "./data/Series_temporelles"

commodities = {
    # --- 1. MÉTAUX PRÉCIEUX ---
    # Or (Gold)
    "Or": {"symbol": "GLD", "country": "United States"},
    # Argent (Silver)
    "Argent": {"symbol": "SLV", "country": "United States"},
    # Platine (Platinum)
    "Platine": {"symbol": "PPLT", "country": "United States"},
    # Palladium
    "Palladium": {"symbol": "PALL", "country": "United States"},

    # --- 2. MÉTAUX INDUSTRIELS & LOURDS ---
    # Cuivre (Copper)
    "Cuivre": {"symbol": "CPER", "country": "United States"},
    # Plomb : PB correspond à une banque; aucun symbole direct Basic confirmé.
    "Plomb": {"symbol": "PB", "country": "United States"},
    # Zinc
    "Zinc": {"symbol": "DBB", "country": "United States"},
    # Aluminium
    "Aluminium": {"symbol": "DBB", "country": "United States"},
    # ETF US de minières de nickel, pas le cours du nickel lui-même.
    "Nickel": {"symbol": "NIKL", "country": "United States"},
    # Étain (Tin)
    "Étain": {"symbol": "XME", "country": "United States"},
    # Minerai de fer (Iron Ore - Proxy Vale)
    "Minerai de fer": {"symbol": "VALE", "country": "United States"},
    # Lithium
    "Lithium": {"symbol": "LIT", "country": "United States"},
    # Cobalt & Métaux pour batteries
    "Cobalt & métaux pour batteries": {"symbol": "BATT", "country": "United States"},

    # --- 3. ÉNERGIE ---
    # Pétrole Brent (Brent Crude)
    "Pétrole Brent": {"symbol": "BNO", "country": "United States"},
    # Pétrole WTI (WTI Crude)
    "Pétrole WTI": {"symbol": "USO", "country": "United States"},
    # Gaz Naturel (Natural Gas)
    "Gaz naturel": {"symbol": "UNG", "country": "United States"},
    #Fioul domestique (Heating Oil)
    "Fioul domestique": {"symbol": "DBO", "country": "United States"},
    # Essence sans plomb (RBOB Gasoline)
    "Essence sans plomb": {"symbol": "UGA", "country": "United States"},
    # Charbon (Coal - Proxy Peabody Energy)
    "Charbon": {"symbol": "BTU", "country": "United States"},
    # Uranium
    "Uranium": {"symbol": "URA", "country": "United States"},

    # --- 4. AGRICULTURE & SOFTS ---
    # Blé (Wheat)
    "Blé": {"symbol": "WEAT", "country": "United States"},
    # Maïs (Corn)
    "Maïs": {"symbol": "CORN", "country": "United States"},
    # Soja (Soybeans)
    "Soja": {"symbol": "SOYB", "country": "United States"},
    # Sucre (Sugar)
    "Sucre": {"symbol": "CANE", "country": "United States"},
    # Café (Coffee)
    "Café": {"symbol": "JVA", "country": "United States"},
    # DBA est un ETF US de contrats agricoles diversifiés, pas le cours isolé du cacao.
    "Cacao": {"symbol": "DBA", "country": "United States"},
    # Coton (Cotton)
    "Coton": {"symbol": "LEVI", "country": "United States"},
    # Riz & Huile de Palme (Panier agricole global)
    "Riz & huile de palme": {"symbol": "DBA", "country": "United States"},

    # --- 5. ÉLEVAGE & VIANDE ---
    "Bovins de boucherie": {"symbol": "CATL", "country": "United States"},

    # --- 6. AUTRES RESSOURCES ESSENTIELLES ---
    # Lait (Milk - Proxy industrie laitière Kraft Heinz)
    "Lait": {"symbol": "KHC", "country": "United States"},
    # Bois de charpente (Lumber)
    "Bois de charpente": {"symbol": "WOOD", "country": "United States"},
    # Crédits Carbone (Carbon Allowances)
    "Crédits carbone": {"symbol": "KRBN", "country": "United States"},

    # --- 7. MONNAIES (FOREX) ---
    # Euro - Dollar US
    "Euro - Dollar US": {"symbol": "EUR/USD", "country": None},
    # Livre Sterling - Dollar US
    "Livre sterling - Dollar US": {"symbol": "GBP/USD", "country": None},
    # Indice Dollar US (Force globale du dollar)
    "Indice Dollar US": {"symbol": "UUP", "country": "United States"},
    # Dollar US - Dirham Marocain
    "Dollar US - Dirham marocain": {"symbol": "USD/MAD", "country": None},
    # Dollar US - Dirham des Émirats (AED)
    "Dollar US - Dirham des Émirats": {"symbol": "USD/AED", "country": None},
    # Dollar US - Peso Mexicain
    "Dollar US - Peso mexicain": {"symbol": "USD/MXN", "country": None},
    # Dollar US - Peso Argentin
    "Dollar US - Peso argentin": {"symbol": "USD/ARS", "country": None},
    # Dollar US - Peso Chilien
    "Dollar US - Peso chilien": {"symbol": "USD/CLP", "country": None},

    # --- 8. COMPOSANTS INFORMATIQUES & SEMI-CONDUCTEURS ---
    # Indice Global Semi-conducteurs
    "Indice global des semi-conducteurs": {"symbol": "SMH", "country": "United States"},
    # Mémoire RAM & Stockage Flash NAND (Micron Technology)
    "Mémoire RAM & stockage Flash NAND": {"symbol": "MU", "country": "United States"},
    # Processeurs CPU & GPU (AMD)
    "Processeurs CPU & GPU (AMD)": {"symbol": "AMD", "country": "United States"},
    # Processeurs CPU (Intel)
    "Processeurs CPU (Intel)": {"symbol": "INTC", "country": "United States"},
    # Cartes Graphiques GPU & IA (Nvidia)
    "Cartes graphiques GPU & IA (Nvidia)": {"symbol": "NVDA", "country": "United States"},
    # Fonderie & Fabrication de puces (TSMC)
    "Fonderie & fabrication de puces (TSMC)": {"symbol": "TSM", "country": "United States"},
    # Machines de gravure de puces (ASML)
    "Machines de gravure de puces (ASML)": {"symbol": "ASML", "country": "United States"},
}

intervals = ["1day", "1week", "1month"]
DELAI_ENTRE_REQUETES = 8  # L'offre Basic est limitée à 8 crédits par minute.
api_key = get_twelve_data_api_key()
# ================================
# URL DE L'API JSON
# ================================
for commodity_name, commodity_info in commodities.items():
    commodity_code = commodity_info["symbol"]
    country = commodity_info["country"]
    exchange = commodity_info.get("exchange")
    for interval in intervals:
        url_api= f"https://api.twelvedata.com/time_series?apikey={api_key}&symbol={commodity_code}&interval={interval}"
        if exchange:
            url_api += f"&exchange={exchange}"
        elif country:
            url_api += f"&country={country}"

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
            if not isinstance(reponse_json, dict) or reponse_json.get("status") != "ok":
                message = reponse_json.get("message", "réponse Twelve Data invalide") if isinstance(reponse_json, dict) else "réponse JSON invalide"
                print(f" Erreur API pour '{commodity_name}' - '{interval}': {message}")
                continue
            if not isinstance(reponse_json.get("values"), list) or not reponse_json["values"]:
                print(f" Aucune donnée reçue pour '{commodity_name}' - '{interval}'; aucun fichier créé.")
                continue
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
                nom_ressource_fichier = commodity_name.replace("/", "-")
                dossier_league = os.path.join(DOSSIER_PRINCIPAL, nom_ressource_fichier, interval)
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