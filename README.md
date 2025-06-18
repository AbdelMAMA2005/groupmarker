# Groups Makers - Formation de Groupes Équilibrés

Cette application aide les enseignants à former des groupes de travail ou d'apprentissage équilibrés en utilisant l'analyse de données et le machine learning. L'objectif principal est de garantir que chaque groupe possède une complémentarité entre les étudiants et que tous les groupes ont des chances égales de réussite.

## Problématique

- **Formation aléatoire** : Les groupes formés aléatoirement impactent négativement les performances
- **Sélection biaisée** : Choisir uniquement les meilleurs étudiants crée un déséquilibre et concentre le travail
- **Manque d'équité** : Pas de garantie que tous les groupes aient les mêmes chances de réussite

## Solution

L'application utilise une approche basée sur :
- **Analyse de données** : Collecte les performances des étudiants (Math, Linguistique, Physique, etc.)
- **Machine Learning (K-means)** : Classification et regroupement pour assurer l'équilibre
- **Complémentarité** : Distribution intelligente des compétences entre les groupes

## Fonctionnalités

- Interface utilisateur intuitive avec Flet
- Saisie des informations étudiants (nom, sexe, âge, adresse, temps de trajet, temps d'étude)
- Collecte des performances académiques
- Génération automatique de groupes équilibrés
- Optimisation basée sur l'analyse des données

## Installation

1. Clonez ce repository
2. Créez et activez un environnement virtuel

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Installez les dépendances requises :

```bash
pip install -r requirements.txt
```

## Usage

Lancez l'application avec :

```bash
python main.py
```

L'application s'ouvrira dans votre navigateur web. Entrez les informations des étudiants et leurs performances pour générer des groupes optimisés.

## Dataset

Le projet utilise le dataset "Student Performance" de l'UCI Machine Learning Repository :
https://archive.ics.uci.edu/dataset/320/student+performance

Ce dataset contient :
- Performances académiques des étudiants
- Informations démographiques (sexe, âge, adresse)
- Données de mobilité (temps de trajet, temps d'étude)

## Méthodologie

1. **Collecte de données** : Récupération des informations étudiants et leurs performances
2. **Prétraitement** : Normalisation et préparation des données
3. **Clustering (K-means)** : Formation de groupes équilibrés avec performances similaires
4. **Validation** : Vérification de la complémentarité au sein de chaque groupe

## Résultats Attendus

- Groupes équilibrés et équitables
- Amélioration des performances globales
- Meilleure collaboration entre étudiants
- Égalité des chances pour tous les groupes
