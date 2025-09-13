# Obesity Risk Assessment API

Une API FastAPI pour évaluer le risque d'obésité basée sur des données de style de vie.

## Fonctionnalités

- Authentification JWT sécurisée
- Prédiction du risque d'obésité avec un modèle ML
- Historique des prédictions par utilisateur
- Interface d'administration pour gérer les utilisateurs
- Base de données PostgreSQL pour le stockage
- Déploiement Docker

## Installation et utilisation

### Prérequis

- Python 3.11+
- PostgreSQL
- Docker (optionnel)

### Installation en local

1. Clonez le dépôt
2. Créez un environnement virtuel: `python -m venv venv`
3. Activez l'environnement: `source venv/bin/activate` (Linux/Mac) ou `venv\Scripts\activate` (Windows)
4. Installez les dépendances: `pip install -r requirements.txt`
5. Entraînez le modèle ML: `python app/ml/train.py`
6. Configurez la base de données PostgreSQL et mettez à jour les variables d'environnement
7. Lancez l'application: `uvicorn app.main:app --reload`

### Utilisation avec Docker

1. Clonez le dépôt
2. Construisez l'image: `docker-compose build`
3. Lancez les containers: `docker-compose up`
4. L'API sera disponible sur `http://localhost:8000`

### Variables d'environnement

Créez un fichier `.env` à la racine du projet:


python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload



Accuracy: 0.9504
                     precision    recall  f1-score   support

Insufficient_Weight       1.00      0.94      0.97        54
      Normal_Weight       0.81      0.95      0.87        58
      Normal_Weight       0.81      0.95      0.87        58
     Obesity_Type_I       0.97      0.96      0.96        70
     Obesity_Type_I       0.97      0.96      0.96        70
    Obesity_Type_II       1.00      0.98      0.99        60
   Obesity_Type_III       1.00      0.98      0.99        65
 Overweight_Level_I       0.93      0.86      0.89        58
Overweight_Level_II       0.97      0.97      0.97        58

           accuracy                           0.95       423
          macro avg       0.95      0.95      0.95       423
       weighted avg       0.95      0.95      0.95       423

Model saved to c:\Users\lenovo\Documents\ObesiTrack\backend\app\ml\model.pkl
Metrics saved to c:\Users\lenovo\Documents\ObesiTrack\backend\app\ml\model_metrics.json 
