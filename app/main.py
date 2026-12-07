

import streamlit as st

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
    "Cobalt",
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
    "Riz",
    "Sucre",
    "Café",
    "Cacao",
    "Coton",
    "Huile de palme",
]
elevage_viande = [
    "Bovins de boucherie",
    "Bovins d'engraissement",
    "Porcs charcutiers",
]
autres_ressources = ["Lait", "Bois de charpente", "Crédits carbone"]
monnaies_forex = [
    "Euro / Dollar US",
    "Livre sterling / Dollar US",
    "Indice Dollar US",
    "Dollar US / Dirham marocain",
    "Dollar US / Dirham des Émirats",
    "Dollar US / Peso mexicain",
    "Dollar US / Peso argentin",
    "Dollar US / Peso chilien",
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
router_choice = st.sidebar.radio(
    "Choisir une catégorie :",
    categories
)

