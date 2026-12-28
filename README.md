# <div align="center">
  <img src="app/assets/lode_logo2.svg" alt="Logo Lode" width="140">
</div>

# Présentation de l'application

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
