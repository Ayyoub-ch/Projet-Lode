# Streamlit App

import streamlit as st
import requests
import json
import pandas as pd
import json
import datetime
import numpy as np
import os
# ========================================
# Configuration
# ========================================

API_LODE = "http://127.0.0.1:8000"

# ========================================
# VERIFICATION DE LA CONNECTION À L'API 
# ========================================
def check_api_connection(api_url):
    try:
        response = requests.get(api_url)
        response.raise_for_status()  # Vérifie si la requête a réussi (code 200)
        return True, response.json()  # Retourne True et les données JSON
    except requests.exceptions.RequestException as e:
        return False, str(e)  # Retourne False et le message d'erreur

# ========================================
# APPEL DE L'API LODE
# ========================================
import traceback

def fetch_data(endpoint, params=None):
    if endpoint is None:
        st.error("Appel avec None détecté ici :")
        st.code("".join(traceback.format_stack()))
        return None

    url = f"{API_LODE.rstrip('/')}/{endpoint.lstrip('/')}"

    try:
        response = requests.get(url, params=params, timeout=30)

        if response.status_code == 404:
            return None  # On renvoie gentiment None, sans rien afficher à l'écran

        response.raise_for_status()  # Vérifie si la requête a réussi (code 200)
        return response.json()  # Retourne les données JSON

    except requests.exceptions.RequestException as e:
        st.error(f"Erreur lors de l'appel à l'API : {e}")
        return None
    
# ========================================
# NETTOYE LES DONNÉES POUR LES COLONNES "EQUIPES", "MEMBRES DE L'EQUIPE" ET "MATCHES"
# ========================================
def extract_name(val):
  # 1. Si la cellule est un dictionnaire (ex: {'ID': 12617, 'NOM': '1.0mb', ...})
  if isinstance(val, dict):
    return val.get("NOM", str(val))

  # 2. Si la cellule est une liste de dictionnaires
  elif isinstance(val, list):
    names = [
        item.get("NOM", str(item)) if isinstance(item, dict) else str(item)
        for item in val
    ]
    return ", ".join(names)

  # 3. Si c'est du texte simple (ex: "Pas d'informations sur l'équipe") ou vide/NaN
  return str(val)

# ========================================
# VARIABLES POUR API LODE
# ========================================

metaux_precieux = ["Or", "Argent", "Platine", "Palladium"]
metaux_industriels = [
    "Cuivre",
    "Plomb",
    "Zinc",
    "Aluminium",
    "Nickel",
    "Étain",
    "Minerai de fer",
    "Lithium",
    "Cobalt & métaux pour batteries",
]
energie = [
    "Pétrole Brent",
    "Pétrole WTI",
    "Gaz naturel",
    "Fioul domestique",
    "Essence sans plomb",
    "Charbon",
    "Uranium",
]
agriculture_softs = [
    "Blé",
    "Maïs",
    "Soja",
    "Sucre",
    "Café",
    "Cacao",
    "Coton",
    "Riz & huile de palme",
]
elevage_viande = [
    "Bovins de boucherie"
]
autres_ressources = ["Lait", "Bois de charpente", "Crédits carbone"]
monnaies_forex = [
    "Euro - Dollar US",
    "Livre sterling - Dollar US",
    "Indice Dollar US",
    "Dollar US - Dirham marocain",
    "Dollar US - Dirham des Émirats",
    "Dollar US - Peso mexicain",
    "Dollar US - Peso argentin",
    "Dollar US - Peso chilien",
]
composants_informatiques = [
    "Indice global des semi-conducteurs",
    "Mémoire RAM & stockage Flash NAND",
    "Processeurs CPU & GPU (AMD)",
    "Processeurs CPU (Intel)",
    "Cartes graphiques GPU & IA (Nvidia)",
    "Fonderie & fabrication de puces (TSMC)",
    "Machines de gravure de puces (ASML)",
]

categories = [
    "Accueil",
    "Métaux précieux",
    "Métaux industriels & lourds",
    "Énergie",
    "Agriculture & softs",
    "Élevage & viande",
    "Autres ressources essentielles",
    "Monnaies (Forex)",
    "Composants informatiques & semi-conducteurs",
]

intervals = ["1 jour", "1 semaine", "1 mois"]

current_dir = os.path.dirname(os.path.abspath(__file__))
logo_path = os.path.join(current_dir, "assets", "lode_logo2.svg")

logo_col, title_col = st.columns([1, 8], vertical_alignment="center")
with logo_col:
    st.image(logo_path, width=72)
with title_col:
    st.title("Lode")
    
    
# ========================================
# Css
# ========================================

css_path = os.path.join(current_dir, "style.css")

# Charge le CSS proprement
with open(css_path, "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
    
# ========================================
# Sidebar - Navigation
# ========================================

st.sidebar.title("Navigation")

# Vérification de la connexion de l'API
is_connected_lode, api_response_lode = check_api_connection(API_LODE)    

if is_connected_lode:
    st.sidebar.success("API Lode Connectée")
else:
    st.sidebar.error(f"Erreur de connexion à l'API Lode : {api_response_lode}")
    
st.sidebar.markdown("---")

router_choice = st.sidebar.radio(
    "Choisir une catégorie :",
    categories
)

# ========================================
# Pages
# ========================================

if router_choice =="Accueil":
    st.header("Bienvenue sur Lode")
    
    st.markdown("""
    Cette interface permet d'intéragir avec les APIs Open Data pour récupérer des données en lien
    avec le Sport. Cette version de l'interface se concentrera sur l'E-Sport
    
    ### Services disponibles
    
    | Service | Description | 
    | ------- | ----------- | 
    | **E-Sport** | Récupère les données de l'E-Sport |
    
    
    ### Statut des APIs 
    """)
    
    if is_connected_lode:
        st.success("L'API Lode est en ligne et opérationnelle.")
        st.json(api_response_lode)
    else:
        st.error("L'API Lode n'est pas accessible. Vérifiez qu'elle est bien lancée sur " + API_LODE)

elif router_choice == "Métaux précieux":
    st.header("Métaux précieux")
    st.markdown("Cette section permet de visualiser les données relatives aux métaux précieux.")
    
    # Sélection du métal précieux
    selected_metal = st.selectbox("Choisir un métal précieux :", metaux_precieux)
    
    # Appel à l'API pour récupérer les données du métal sélectionné
    data = fetch_data(f"metaux_precieux/{selected_metal}")
    