# 🛍️ Projet ML Retail — Analyse Comportementale Clientèle

Projet de Machine Learning réalisé dans le cadre du module GI2.  
Objectif : analyser le comportement des clients d'un e-commerce de cadeaux pour prédire le churn, segmenter la clientèle et optimiser les stratégies marketing.

---

## 📁 Structure du projet

```
projet_ml_retail/
├── data/
│   ├── raw/                  # Données brutes originales
│   ├── processed/            # Données nettoyées
│   └── train_test/           # Données splittées (train/test)
├── notebooks/
│   └── eda.ipynb             # Exploration et analyse des données
├── src/
│   ├── preprocessing.py      # Nettoyage et préparation des données
│   ├── train_model.py        # Entraînement des modèles
│   ├── predict.py            # Prédictions
│   └── utils.py              # Fonctions utilitaires
├── models/                   # Modèles sauvegardés (.pkl, .joblib)
├── app/                      # Application web Flask
├── reports/                  # Rapports et visualisations
├── requirements.txt          # Dépendances Python
└── README.md                 # Documentation
```

---

## ⚙️ Installation

### 1. Cloner le projet
```bash
git clone https://github.com/INESKETATA/Projet_ml_retail_
cd projet_ml_retail
```

### 2. Créer et activer l'environnement virtuel
```bash
python -m venv venv

# Windows (Git Bash)
source venv/Scripts/activate

# Windows (CMD)
venv\Scripts\activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

---

## 🚀 Guide d'utilisation

### Exploration des données
```bash
jupyter notebook
# Ouvrir notebooks/eda.ipynb
```

### Préparation des données
```bash
python src/preprocessing.py
```

### Entraînement des modèles
```bash
python src/train_model.py
```

### Prédictions
```bash
python src/predict.py
```

### Lancer l'application Flask
```bash
python app/app.py
# Ouvrir http://localhost:5000
```

---

## 📊 Dataset

- **Fichier** : `retail_customers_COMPLETE_CATEGORICAL.csv`
- **Taille** : 4372 clients × 52 features
- **Source** : Données transactionnelles e-commerce de cadeaux

### Problèmes de qualité identifiés
| Problème | Feature | Traitement |
|----------|---------|-----------|
| 1311 valeurs manquantes (30%) | `Age` | Imputation KNN/médiane |
| 79 valeurs manquantes | `AvgDaysBetweenPurchases` | Imputation médiane |
| Valeurs aberrantes (-1, 999) | `SupportTicketsCount` | Remplacement par NaN |
| Valeurs aberrantes (-1, 99) | `SatisfactionScore` | Remplacement par NaN |
| Feature inutile (valeur unique) | `NewsletterSubscribed` | Suppression |
| Format texte inconsistant | `RegistrationDate` | Parsing date |

---

## 🤖 Modèles implémentés

| Type | Objectif | Algorithme |
|------|----------|-----------|
| Clustering | Segmentation clients | KMeans |
| Classification | Prédiction Churn | Random Forest / XGBoost |
| Régression | Prédiction MonetaryTotal | Random Forest Regressor |

---

## 📈 Résultats EDA

- **Churn** : 67% fidèles / 33% partis
- **Valeurs manquantes** : Age (30%), AvgDaysBetweenPurchases (1.8%)
- **Valeurs aberrantes** détectées sur SupportTicketsCount et SatisfactionScore

---

## 👩‍💻 Auteur

Projet réalisé par **INES KETATA**  
Module Machine Learning — GI2  
Année Universitaire : 2025-2026  
Encadrant : Fadoua Drira
