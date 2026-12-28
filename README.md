# <div align="center">
  <img src="app/assets/lode_logo2.svg" alt="Logo Lode" width="140">
</div>

# Lode

Lode est une plateforme open data dédiée au suivi des cours et des tendances de matières premières, métaux, produits agricoles, sources d'énergie, monnaies et composants technologiques.

Elle s'adresse aux particuliers, aux entreprises, aux investisseurs et à toute personne souhaitant explorer les évolutions de ressources telles que l'or, l'argent, le pétrole, le cuivre ou le gaz naturel.

## Fonctionnalités

- Visualisation de cours actuels et historiques.
- Sélection des ressources par catégorie.
- Consultation des données en période journalière, hebdomadaire ou mensuelle.
- Affichage des repères de période : minimum, maximum, première valeur, dernière valeur et variation.
- Graphiques interactifs réalisés avec Altair.
- API REST documentée automatiquement par FastAPI.
- Mise à jour quotidienne des données via GitHub Actions.

## Ressources suivies

Lode couvre notamment :

- les métaux précieux : or, argent, platine, palladium ;
- les métaux industriels : cuivre, zinc, aluminium, nickel, lithium, cobalt ;
- l'agriculture : blé, maïs, soja, sucre, café, cacao, coton ;
- l'énergie : pétrole Brent et WTI, gaz naturel, fioul, essence, charbon, uranium ;
- les monnaies et indices liés au dollar ;
- les composants informatiques : processeurs, cartes graphiques, mémoire, semi-conducteurs.

Certaines ressources sont représentées par des ETF ou des actions proches lorsque Twelve Data ne fournit pas directement un instrument correspondant.

## Architecture

Le dépôt est composé de trois éléments :

```text
Projet-Lode/
├── app/                 # Interface utilisateur Streamlit
├── api/                 # API REST FastAPI
├── data_recolt/         # Scripts de collecte Twelve Data
├── data/                # Jeux de données JSON versionnés
└── .github/workflows/   # Mise à jour automatique des données
```

### Collecte des données

Les scripts de `data_recolt/` utilisent l'API Twelve Data. Ils génèrent les fichiers JSON situés dans :

- `data/Prix_commodities/` : données de cours actuelles ;
- `data/Series_temporelles/` : séries historiques aux intervalles `1day`, `1week` et `1month`.

Le workflow GitHub Actions lance cette collecte chaque jour à 02:15 UTC et enregistre les changements dans le dépôt.

### API

L'API FastAPI sert les fichiers JSON et expose principalement les routes suivantes :

| Méthode | Route | Description |
| --- | --- | --- |
| `GET` | `/` | Vérifier que l'API est opérationnelle |
| `GET` | `/prices/{commodity}/type` | Obtenir les données de prix d'une ressource |
| `GET` | `/time_series/{commodity}/type` | Obtenir toutes les séries d'une ressource |
| `GET` | `/time_series/{commodity}/interval?interval=1day` | Obtenir une série pour un intervalle précis |

Exemple :

```bash
curl "http://localhost:8080/time_series/Or/type"
curl "http://localhost:8080/time_series/Or/interval?interval=1month"
curl "http://localhost:8080/prices/Or/type"
```

### Interface

Le tableau de bord Streamlit communique avec l'API. Il présente les données par catégorie, permet de choisir la ressource et la période, puis affiche les indicateurs clés et les graphiques correspondants.

Une instance en ligne est actuellement configurée dans l'application avec l'URL `https://api-lode.onrender.com`.

## Installation locale

### Prérequis

- Python 3.12 recommandé
- Une clé API Twelve Data
- `pip` et un environnement virtuel Python

### 1. Cloner le dépôt

```bash
git clone https://github.com/Ayyoub-ch/Projet-Lode.git
cd Projet-Lode
python -m venv .venv
source .venv/bin/activate
```

Sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Configurer la clé Twelve Data

```bash
cp .env.example .env
```

Puis remplacer la valeur dans `.env` :

```env
TWELVE_DATA_API_KEY=votre_cle_api_ici
```

La clé est uniquement nécessaire pour relancer la collecte des données. Elle n'est pas utilisée par l'interface ni nécessaire pour consulter les fichiers JSON déjà présents.

### 3. Installer les dépendances

Dans trois terminaux, installez les dépendances adaptées à chaque composant :

```bash
python -m pip install -r api/requirements.txt
python -m pip install -r app/requirements.txt
python -m pip install -r data_recolt/requirements.txt
```

## Lancer le projet

### API FastAPI

Depuis la racine du dépôt :

```bash
cd api
python main.py
```

L'API sera accessible sur `http://localhost:8080`.  
La documentation interactive sera disponible sur `http://localhost:8080/docs`.

Autrement, uvicorn peut être lancé directement :

```bash
cd api
uvicorn main:app --reload --port 8080
```

### Interface Streamlit

Dans un deuxième terminal :

```bash
streamlit run app/main.py
```

L'interface sera disponible sur `http://localhost:8501`.

Pour utiliser une API locale au lieu de l'API hébergée, modifier la constante suivante dans `app/main.py` :

```python
API_LODE = "http://localhost:8080"
```

## Mettre à jour les données

Depuis la racine du dépôt :

```bash
python data_recolt/main.py
```

Ce script exécute successivement :

1. `data_recolt/price.py`, pour récupérer les prix courants ;
2. `data_recolt/time_series.py`, pour récupérer les séries temporelles.

Les données sont écrites sous `data/Prix_commodities/` et `data/Series_temporelles/`.

Les requêtes sont espacées pour respecter la limite de l'offre Twelve Data. Une collecte complète peut prendre plusieurs minutes.

## Automatisation GitHub Actions

Le workflow `.github/workflows/update-commodity-data.yml` :

- s'exécute chaque jour à 02:15 UTC ;
- peut être lancé manuellement depuis l'onglet **Actions** ;
- installe les dépendances nécessaires ;
- lance `python data_recolt/main.py` ;
- crée un commit uniquement lorsque les données ont réellement changé.

Il faut ajouter `TWELVE_DATA_API_KEY` dans les secrets du dépôt :

```text
Settings > Secrets and variables > Actions > New repository secret
```

## Structure des données

Les fichiers sont organisés par ressource et, pour les séries temporelles, par intervalle :

```text
data/
├── Prix_commodities/
│   └── Or/
│       └── Or.json
└── Series_temporelles/
    └── Or/
        ├── 1day/
        │   └── Or.json
        ├── 1week/
        │   └── Or.json
        └── 1month/
            └── Or.json
```

## Limites et précautions

- Les données dépendent de Twelve Data et peuvent être retardées selon le plan API utilisé.
- Certains instruments sont des proxys ou des ETF, pas toujours le cours direct de la matière première.
- L'application est un outil de consultation et de visualisation. Elle ne constitue pas un conseil financier.
- Une clé API, même personnelle, ne doit jamais être ajoutée au dépôt ou publiée dans le code.

## Contribution

Les contributions sont les bienvenues :

1. Forker le dépôt.
2. Créer une branche dédiée : `git switch -c feature/ma-fonctionnalite`.
3. Commencer les changements.
4. Ouvrir une Pull Request avec une description claire.
