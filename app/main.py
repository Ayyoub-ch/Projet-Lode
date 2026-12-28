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

API_LODE = "https://api-lode.onrender.com"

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

resources_by_category = {
    "Métaux précieux": metaux_precieux,
    "Métaux industriels & lourds": metaux_industriels,
    "Énergie": energie,
    "Agriculture & softs": agriculture_softs,
    "Élevage & viande": elevage_viande,
    "Autres ressources essentielles": autres_ressources,
    "Monnaies (Forex)": monnaies_forex,
    "Composants informatiques & semi-conducteurs": composants_informatiques,
}
resource_selector_labels = {
    "Métaux précieux": "Choisir un métal précieux :",
    "Métaux industriels & lourds": "Choisir un métal industriel :",
    "Énergie": "Choisir une ressource énergétique :",
    "Agriculture & softs": "Choisir un produit agricole :",
    "Élevage & viande": "Choisir un produit d'élevage :",
    "Autres ressources essentielles": "Choisir une ressource :",
    "Monnaies (Forex)": "Choisir une paire ou un indice :",
    "Composants informatiques & semi-conducteurs": "Choisir un composant :",
}
precious_metal_display_names = {
    "Or": "l’Or",
    "Argent": "l’Argent",
    "Platine": "le Platine",
    "Palladium": "le Palladium",
}

industrial_metal_display_names = {
    "Cuivre": "le Cuivre",
    "Plomb": "le Plomb",
    "Zinc": "le Zinc",
    "Aluminium": "l’Aluminium",
    "Nickel": "le Nickel",
    "Étain": "l’Étain",
    "Minerai de fer": "le Minerai de fer",
    "Lithium": "le Lithium",
    "Cobalt & métaux pour batteries": "le Cobalt et les métaux pour batteries",
}

energy_display_names = {
    "Pétrole Brent": "le Pétrole Brent",
    "Pétrole WTI": "le Pétrole WTI",
    "Gaz naturel": "le Gaz naturel",
    "Fioul domestique": "le Fioul domestique",
    "Essence sans plomb": "l’Essence sans plomb",
    "Charbon": "le Charbon",
    "Uranium": "l’Uranium",
}

agriculture_display_names = {
    "Blé": "le Blé",
    "Maïs": "le Maïs",
    "Soja": "le Soja",
    "Sucre": "le Sucre",
    "Café": "le Café",
    "Cacao": "le Cacao",
    "Coton": "le Coton",
    "Riz & huile de palme": "le Riz et l’huile de palme",
}

elevage_display_names = {
    "Bovins de boucherie": "les Bovins de boucherie",
}

other_resources_display_names = {
    "Lait": "le Lait",
    "Bois de charpente": "le Bois de charpente",
    "Crédits carbone": "les Crédits carbone",
}

forex_display_names = {
    "Euro - Dollar US": "l’Euro face au Dollar US",
    "Livre sterling - Dollar US": "la Livre sterling face au Dollar US",
    "Indice Dollar US": "l’Indice Dollar US",
    "Dollar US - Dirham marocain": "le Dollar US face au dirham marocain",
    "Dollar US - Dirham des Émirats": "le Dollar US face au dirham des Émirats",
    "Dollar US - Peso mexicain": "le Dollar US face au peso mexicain",
    "Dollar US - Peso argentin": "le Dollar US face au peso argentin",
    "Dollar US - Peso chilien": "le Dollar US face au peso chilien",
}

composants_display_names = {
    "Indice global des semi-conducteurs": "l’Indice global des semi-conducteurs",
    "Mémoire RAM & stockage Flash NAND": "la Mémoire RAM et le stockage Flash NAND",
    "Processeurs CPU & GPU (AMD)": "les Processeurs CPU et GPU (AMD)",
    "Processeurs CPU (Intel)": "les Processeurs CPU (Intel)",
    "Cartes graphiques GPU & IA (Nvidia)": "les Cartes graphiques GPU et IA (Nvidia)",
    "Fonderie & fabrication de puces (TSMC)": "la Fonderie et la fabrication de puces (TSMC)",
    "Machines de gravure de puces (ASML)": "les Machines de gravure de puces (ASML)",
}

display_names_by_category = {
    "Métaux précieux": precious_metal_display_names,
    "Métaux industriels & lourds": industrial_metal_display_names,
    "Énergie": energy_display_names,
    "Agriculture & softs": agriculture_display_names,
    "Élevage & viande": elevage_display_names,
    "Autres ressources essentielles": other_resources_display_names,
    "Monnaies (Forex)": forex_display_names,
    "Composants informatiques & semi-conducteurs": composants_display_names,
}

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
    Cette interface s'adresse aux utilisateurs comme :
    - des particuliers souhaitant vérifier le cours des ressources essentielles
    - des entreprises souhaitant se mettre à jour sur les prix des matières premières, 
    - des investisseurs et traders souhaitant suivre les tendances du marché. 
    
    Elle permet d'accéder à des données fiables et actualisées sur les ressources essentielles, en utilisant l'API Lode pour récupérer les informations nécessaires
    sur le cours des ressources essentielles comme :
    - les produits agricoles
    - les métaux précieux
    - les métaux industriels
    - l'énergie
    - les monnaies
    - les composants informatiques


    ### Statut des APIs 
    """) 
    
    if is_connected_lode:
        st.success("L'API Lode est en ligne et opérationnelle.")
        st.json(api_response_lode)
    else:
        st.error("L'API Lode n'est pas accessible. Vérifiez qu'elle est bien lancée sur " + API_LODE)

# =============
# Données des ressources
# =============
elif router_choice in resources_by_category:
    st.header(router_choice)
    st.markdown("Cette section permet de visualiser les données de la ressource sélectionnée.")

    selected_resource = st.selectbox(
        resource_selector_labels[router_choice],
        resources_by_category[router_choice],
        key=f"selected_resource_{router_choice}",
    )
    display_name = display_names_by_category.get(router_choice, {}).get(
        selected_resource,
        selected_resource,
    )
    st.subheader(f"Données sur {display_name}")

    interval_labels = {
        "1 jour": "1day",
        "1 semaine": "1week",
        "1 mois": "1month",
    }
    selected_interval_label = st.selectbox(
        "Période à afficher :",
        list(interval_labels),
    )

    @st.fragment(run_every="60s")
    def refresh_resource_data(selected_resource, router_choice, selected_interval_label):
        endpoint = f"/time_series/{selected_resource}/type"
        api_data = fetch_data(endpoint)
        st.caption(
            "Dernière vérification de l’API : "
            f"{datetime.datetime.now().astimezone():%d/%m/%Y à %H:%M:%S}"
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
                st.warning(
                    f"Aucune donnée disponible pour {selected_resource} "
                    f"sur la période « {selected_interval_label} »."
                )
            else:
                metadata = series.get("DONNEES GENERALES DE LA RESSOURCE", {})
                values = series.get("VALEURS DE LA RESSOURCE", [])
                currency = metadata.get("DEVISE", "—")
                if currency == "Devise inconnue":
                    currency = metadata.get("SYMBOL", "—")
                is_forex = router_choice == "Monnaies (Forex)"
                current_price_label = "Taux actuel" if is_forex else "Prix actuel"
                last_close_label = "Dernier taux" if is_forex else "Dernière clôture"
                variation_label = "Variation du taux" if is_forex else "Variation"

                st.subheader("Informations générales sur la ressource")
                with st.container(border=True):
                    metadata_columns = st.columns(4)
                    metadata_columns[0].metric("Symbole", metadata.get("SYMBOL", "—"))
                    metadata_columns[1].metric("Bourse", metadata.get("BOURSE", "—"))
                    metadata_columns[2].metric("Devise / paire", currency)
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
                        subset=[
                            "DATE",
                            "PRIX OUVERTURE",
                            "PRIX PLUS HAUT",
                            "PRIX PLUS BAS",
                            "PRIX DE CLÔTURE",
                        ]
                    ).sort_values("DATE")

                    if chart_data.empty:
                        st.warning(
                            f"Aucune valeur exploitable pour afficher le graphique "
                            f"pour {selected_resource}."
                        )
                    else:
                        has_volume = chart_data["VOLUME"].notna().any()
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
                        price_columns = st.columns(2)
                        with price_columns[0]:
                            endpoint2 = (
                                f"/prices/{selected_resource}/type"
                            )
                            api_data2 = fetch_data(endpoint2)
                            current_price = None
                            if (
                                isinstance(api_data2, list)
                                and api_data2
                                and isinstance(api_data2[0], dict)
                            ):
                                price_data = api_data2[0].get(
                                    "DONNEES GENERALES DE LA RESSOURCE",
                                    {},
                                )
                                if isinstance(price_data, dict):
                                    current_price = pd.to_numeric(
                                        price_data.get("PRIX"),
                                        errors="coerce",
                                    )

                            if current_price is not None and pd.notna(current_price):
                                st.metric(
                                    f"{current_price_label} ({currency})",
                                    f"{current_price:,.2f}",
                                    delta=(
                                        f"{current_price - latest_close:+,.2f} {currency} "
                                        "par rapport à la dernière clôture"
                                    ),
                                )
                            else:
                                st.metric(
                                    f"{current_price_label} ({currency})",
                                    "Indisponible",
                                )
                                st.warning(
                                    f"Le prix actuel est indisponible pour {selected_resource}."
                                )

                        with price_columns[1]:
                            st.metric(
                                f"{last_close_label} ({currency})",
                                f"{latest_close:,.2f}",
                            )
                            st.caption(
                                f"Au {chart_data['DATE'].iloc[-1]:%d/%m/%Y}"
                            )

                        metric_columns = st.columns(3)
                        with metric_columns[0]:
                            st.metric(variation_label, variation)
                            st.caption("Entre le premier et le dernier cours")
                        with metric_columns[1]:
                            st.metric(
                                f"Plus haut ({currency})",
                                f"{chart_data.loc[high_index, 'PRIX PLUS HAUT']:,.2f}",
                            )
                            st.caption(
                                f"Le {chart_data.loc[high_index, 'DATE']:%d/%m/%Y}"
                            )
                        with metric_columns[2]:
                            st.metric(
                                f"Plus bas ({currency})",
                                f"{chart_data.loc[low_index, 'PRIX PLUS BAS']:,.2f}",
                            )
                            st.caption(
                                f"Le {chart_data.loc[low_index, 'DATE']:%d/%m/%Y}"
                            )

                        st.subheader(
                            "Cours et volumes" if has_volume else "Évolution du cours"
                        )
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
                        x_price = x_hidden if has_volume else x_dates
                        price_axis = alt.Axis(
                            title=(
                                f"Taux ({currency})"
                                if is_forex
                                else f"Prix ({currency})"
                            ),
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
                        ]
                        if has_volume:
                            tooltip.append(alt.Tooltip(
                                field="VOLUME",
                                type="quantitative",
                                title="Volume",
                                format=",.0f",
                            ))

                        price_base = alt.Chart(chart_data).encode(
                            x=x_price,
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
                            x=x_price,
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
                            .encode(x=x_price)
                            .add_params(nearest_date)
                        )
                        cursor_line = (
                            alt.Chart(chart_data)
                            .mark_rule(color="#a1a1aa", strokeDash=[4, 4])
                            .encode(
                                x=x_price,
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

                        if has_volume:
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
                            chart = alt.vconcat(
                                price_chart,
                                volume_chart,
                                spacing=4,
                            ).resolve_scale(x="shared")
                        else:
                            st.info(
                                "Le volume n'est pas communiqué pour cette ressource ; "
                                "le graphique affiche le cours et les dates."
                            )
                            chart = price_chart

                        chart = (
                            chart.configure(background="transparent")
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
                    st.warning(
                        f"Les données de {selected_resource} ne contiennent pas "
                        "les colonnes attendues."
                    )
        else:
            st.warning(f"Aucune donnée disponible pour {selected_resource}.")
    refresh_resource_data(selected_resource, router_choice, selected_interval_label)
    