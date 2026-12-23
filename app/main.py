# Streamlit App

import streamlit as st
import requests
import json
import altair as alt
import pandas as pd
import json
import datetime
import numpy as np
import os
# ========================================
# Configuration
# ========================================

API_LODE = "http://127.0.0.1:8080"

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

# =============
# Métaux précieux
# =============
elif router_choice == "Métaux précieux":
    st.header("Métaux précieux")
    st.markdown("Cette section permet de visualiser les données relatives aux métaux précieux.")
    
    st.selectbox(
        "Choisir un métal précieux :",
        metaux_precieux,
        key="selected_precious_metal",
    )
    noms_affichage = {
    "Or": "l’Or",
    "Argent": "l’Argent",
    "Platine": "le Platine",
    "Palladium": "le Palladium",
}
    
    nom_affiche = noms_affichage[st.session_state.selected_precious_metal]
    st.subheader(f"Données sur {nom_affiche}")
    
    endpoint = f"/time_series/{st.session_state.selected_precious_metal}/type"
    api_data = fetch_data(endpoint)
    
    interval_labels = {
        "1 jour": "1day",
        "1 semaine": "1week",
        "1 mois": "1month",
    }
    selected_interval_label = st.selectbox(
        "Période à afficher :",
        list(interval_labels),
    )

    if isinstance(api_data, list) and api_data:
        selected_interval = interval_labels[selected_interval_label]
        series = next(
            (
                item
                for item in api_data
                if isinstance(item, dict)
                and isinstance(item.get("DONNEES GENERALES DE LA RESSOURCE"), dict)
                and item["DONNEES GENERALES DE LA RESSOURCE"].get("INTERVALLE")
                == selected_interval
            ),
            None,
        )

        if series is None:
            st.warning(f"Aucune donnée disponible pour {nom_affiche} sur la période « {selected_interval_label} ».")
        else:
            metadata = series.get("DONNEES GENERALES DE LA RESSOURCE", {})
            values = series.get("VALEURS DE LA RESSOURCE", [])

            st.subheader("Informations générales sur la ressource")
            with st.container(border=True):
                metadata_columns = st.columns(4)
                metadata_columns[0].metric("Symbole", metadata.get("SYMBOL", "—"))
                metadata_columns[1].metric("Bourse", metadata.get("BOURSE", "—"))
                metadata_columns[2].metric("Devise", metadata.get("DEVISE", "—"))
                metadata_columns[3].metric("Type", metadata.get("TYPE", "—"))
                st.caption(
                    f"Code MIC : {metadata.get('CODE MIC', '—')} · "
                    f"Fuseau horaire : {metadata.get('FUSEAU HORAIRE DE LA BOURSE', '—')}"
                )

            required_columns = {
                "DATE",
                "PRIX OUVERTURE",
                "PRIX PLUS HAUT",
                "PRIX PLUS BAS",
                "PRIX DE CLÔTURE",
                "VOLUME",
                "PRIX ACTUEL",
            }
            chart_data = pd.DataFrame(values)
            if required_columns.issubset(chart_data.columns):
                chart_data["DATE"] = pd.to_datetime(chart_data["DATE"], errors="coerce")
                numeric_columns = sorted(required_columns - {"DATE"})
                for column in numeric_columns:
                    chart_data[column] = pd.to_numeric(
                        chart_data[column],
                        errors="coerce",
                    )
                chart_data = chart_data.dropna(
                    subset=["DATE", *numeric_columns]
                ).sort_values("DATE")

                if chart_data.empty:
                    st.warning(f"Aucune valeur exploitable pour afficher le graphique pour {nom_affiche}.")
                else:
                    currency = metadata.get("DEVISE", "")
                    first_close = chart_data["PRIX DE CLÔTURE"].iloc[0]
                    latest_close = chart_data["PRIX DE CLÔTURE"].iloc[-1]
                    price_change = latest_close - first_close
                    variation = (
                        f"{price_change / first_close:+.2%}"
                        if first_close != 0
                        else "Indisponible"
                    )
                    high_index = chart_data["PRIX PLUS HAUT"].idxmax()
                    low_index = chart_data["PRIX PLUS BAS"].idxmin()

                    st.subheader("Repères sur la période")
                    metric_columns = st.columns(4)
                    with metric_columns[0]:
                        st.metric(
                            f"Dernière clôture ({currency})",
                            f"{latest_close:,.2f}",
                            delta=(
                                f"{price_change:+,.2f} {currency} · {variation}"
                            ),
                        )
                        st.caption(
                            f"Au {chart_data['DATE'].iloc[-1]:%d/%m/%Y}"
                        )
                    with metric_columns[1]:
                        st.metric("Variation", variation)
                        st.caption("Entre le premier et le dernier cours")
                    with metric_columns[2]:
                        st.metric(
                            f"Plus haut ({currency})",
                            f"{chart_data.loc[high_index, 'PRIX PLUS HAUT']:,.2f}",
                        )
                        st.caption(
                            f"Le {chart_data.loc[high_index, 'DATE']:%d/%m/%Y}"
                        )
                    with metric_columns[3]:
                        st.metric(
                            f"Plus bas ({currency})",
                            f"{chart_data.loc[low_index, 'PRIX PLUS BAS']:,.2f}",
                        )
                        st.caption(
                            f"Le {chart_data.loc[low_index, 'DATE']:%d/%m/%Y}"
                        )

                    st.subheader("Cours et volumes")
                    st.caption(
                        f"{len(chart_data)} observations · du "
                        f"{chart_data['DATE'].iloc[0]:%d/%m/%Y} au "
                        f"{chart_data['DATE'].iloc[-1]:%d/%m/%Y}"
                    )

                    price_min = chart_data["PRIX PLUS BAS"].min()
                    price_max = chart_data["PRIX PLUS HAUT"].max()
                    price_padding = (price_max - price_min) * 0.08
                    if price_padding == 0:
                        price_padding = max(abs(price_max) * 0.05, 1)
                    y_domain = [
                        price_min - price_padding,
                        price_max + price_padding,
                    ]
                    x_hidden = alt.X(
                        "DATE:T",
                        title=None,
                        axis=alt.Axis(
                            labels=False,
                            ticks=False,
                            domain=False,
                            grid=False,
                            title=None,
                        ),
                    )
                    x_dates = alt.X(
                        "DATE:T",
                        title="Date",
                        axis=alt.Axis(
                            format="%d/%m/%Y",
                            labelAngle=-35,
                            labelOverlap=True,
                            tickCount=7,
                            grid=False,
                        ),
                    )
                    price_axis = alt.Axis(
                        title=f"Prix ({currency})",
                        format=",.2f",
                        grid=True,
                    )
                    y_close = alt.Y(
                        field="PRIX DE CLÔTURE",
                        type="quantitative",
                        scale=alt.Scale(domain=y_domain, nice=False),
                        axis=price_axis,
                    )
                    tooltip = [
                        alt.Tooltip(
                            "DATE:T",
                            title="Date",
                            format="%d/%m/%Y",
                        ),
                        alt.Tooltip(
                            field="PRIX OUVERTURE",
                            type="quantitative",
                            title="Ouverture",
                            format=",.2f",
                        ),
                        alt.Tooltip(
                            field="PRIX PLUS HAUT",
                            type="quantitative",
                            title="Plus haut",
                            format=",.2f",
                        ),
                        alt.Tooltip(
                            field="PRIX PLUS BAS",
                            type="quantitative",
                            title="Plus bas",
                            format=",.2f",
                        ),
                        alt.Tooltip(
                            field="PRIX DE CLÔTURE",
                            type="quantitative",
                            title="Clôture",
                            format=",.2f",
                        ),
                        alt.Tooltip(
                            field="VOLUME",
                            type="quantitative",
                            title="Volume",
                            format=",.0f",
                        ),
                    ]

                    price_base = alt.Chart(chart_data).encode(
                        x=x_hidden,
                        y=y_close,
                    )
                    price_area = price_base.mark_area(
                        color="#d4af37",
                        opacity=0.13,
                        clip=True,
                    ).encode(y2=alt.datum(y_domain[0]))
                    price_line = price_base.mark_line(
                        color="#e4c75a",
                        interpolate="monotone",
                        strokeWidth=3,
                    ).encode(tooltip=tooltip)
                    daily_range = alt.Chart(chart_data).mark_rule(
                        color="#e4c75a",
                        opacity=0.5,
                        strokeWidth=2,
                    ).encode(
                        x=x_hidden,
                        y=alt.Y(
                            field="PRIX PLUS HAUT",
                            type="quantitative",
                            scale=alt.Scale(domain=y_domain, nice=False),
                            axis=price_axis,
                        ),
                        y2=alt.Y2(field="PRIX PLUS BAS"),
                    )
                    nearest_date = alt.selection_point(
                        nearest=True,
                        on="pointerover",
                        fields=["DATE"],
                        empty=False,
                    )
                    selectors = (
                        alt.Chart(chart_data)
                        .mark_point(opacity=0)
                        .encode(x=x_hidden)
                        .add_params(nearest_date)
                    )
                    cursor_line = (
                        alt.Chart(chart_data)
                        .mark_rule(color="#a1a1aa", strokeDash=[4, 4])
                        .encode(
                            x=x_hidden,
                            opacity=alt.condition(
                                nearest_date,
                                alt.value(0.65),
                                alt.value(0),
                            ),
                        )
                    )
                    price_points = price_base.mark_point(
                        filled=True,
                        fill="#111111",
                        stroke="#e4c75a",
                        strokeWidth=2,
                        size=70,
                    ).encode(
                        opacity=alt.condition(
                            nearest_date,
                            alt.value(1),
                            alt.value(0),
                        ),
                        tooltip=tooltip,
                    )
                    price_chart = alt.layer(
                        price_area,
                        daily_range,
                        price_line,
                        selectors,
                        cursor_line,
                        price_points,
                    ).properties(height=320)

                    volume_chart = (
                        alt.Chart(chart_data)
                        .mark_bar(color="#8c7a45", opacity=0.75)
                        .encode(
                            x=x_dates,
                            y=alt.Y(
                                field="VOLUME",
                                type="quantitative",
                                title="Volume",
                                axis=alt.Axis(format="~s", grid=True),
                            ),
                            tooltip=[
                                alt.Tooltip(
                                    "DATE:T",
                                    title="Date",
                                    format="%d/%m/%Y",
                                ),
                                alt.Tooltip(
                                    field="VOLUME",
                                    type="quantitative",
                                    title="Volume",
                                    format=",.0f",
                                ),
                            ],
                        )
                        .properties(height=105)
                    )
                    chart = (
                        alt.vconcat(price_chart, volume_chart, spacing=4)
                        .resolve_scale(x="shared")
                        .configure(background="transparent")
                        .configure_view(strokeOpacity=0)
                        .configure_axis(
                            labelColor="#a1a1aa",
                            titleColor="#e5e7eb",
                            gridColor="#302b20",
                            domainColor="#5a5139",
                            tickColor="#5a5139",
                        )
                    )
                    st.altair_chart(chart, use_container_width=True)
            else:
                st.warning("Les données de l'or ne contiennent pas les colonnes attendues.")
    else:
        st.warning("Aucune donnée disponible pour l'Or.")
    