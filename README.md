# ETL Finance : suivi quotidien d'actions

[![Ouvrir le dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

[![Aperçu du dashboard](dashboard.png)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

# 📈 ETL Finance : suivi automatisé d’actions

> Un pipeline qui collecte les cours d’Apple, Microsoft et NVIDIA, calcule des indicateurs financiers et les affiche dans un tableau de bord.

[![Ouvrir le dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

[![Aperçu du dashboard](dashboard.png)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

## 🎯 Problématique et objectif

Suivre des actions à la main est long et source d’erreurs. Ce projet automatise la collecte, le nettoyage, le calcul et l’affichage des données avec des outils gratuits.

## 🏗️ Architecture

```mermaid
flowchart LR
    A[yfinance] -->|Extraction| B[Python et pandas]
    B -->|Transformation et contrôles| C[(PostgreSQL Neon)]
    C -->|Lecture| D[Streamlit]
    E[GitHub Actions] -.->|planifie| B
```

## ⚙️ Étapes du pipeline

1. **Extraction :** téléchargement de deux ans de cours.
2. **Transformation :** nettoyage, dates simplifiées et calcul des indicateurs.
3. **Validation :** blocage des doublons et des prix nuls ou négatifs.
4. **Chargement :** table vidée puis rechargée dans une seule transaction ; en cas d’erreur, les anciennes données restent.
5. **Visualisation :** choix d’une action et affichage des courbes.

## 📊 Indicateurs

| Indicateur | Signification |
|---|---|
| Rendement journalier | Variation depuis la clôture précédente |
| Moyenne mobile 50 jours | Tendance à moyen terme |
| Moyenne mobile 200 jours | Tendance à long terme |
| Volatilité sur 30 jours | Instabilité du cours, ramenée à l’année |

## 🧰 Outils et choix

| Outil | Pourquoi |
|---|---|
| Google Colab | Tester le code sans installation |
| Python et pandas | Traiter et analyser les données |
| yfinance | Cours gratuits, sans clé d’API |
| PostgreSQL sur Neon | Base en ligne avec une offre gratuite |
| SQLAlchemy et psycopg | Connecter Python à la base |
| GitHub Actions | Automatiser sans serveur à gérer |
| Streamlit | Créer un dashboard web en Python |

## ⏰ Automatisation

Le pipeline s’exécute du lundi au vendredi à 22 h 30 UTC, ou sur demande. L’adresse de la base est conservée dans les secrets GitHub.

## 📁 Fichiers

| Fichier | Rôle |
|---|---|
| `etl.py` | Extraction, transformation, validation, chargement |
| `app.py` | Tableau de bord |
| `requirements.txt` | Bibliothèques Python |
| `.github/workflows/etl.yml` | Planification |

## 🧩 Difficultés résolues

- Workflow non détecté : fichier déplacé dans `.github/workflows`.
- Pilote manquant : ajout de `psycopg[binary]`.

## 🔭 Améliorations prévues

Chargement incrémental, tests automatiques, dbt et suivi d’un portefeuille en euros.

*Projet pédagogique, sans conseil en investissement.*
