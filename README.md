# ObesiTrack - API de Prédiction de l'Obésité

ObesiTrack est une API FastAPI qui utilise l'apprentissage automatique pour prédire les risques d'obésité basés sur des données de santé personnelles.

## Fonctionnalités

- 🔐 Authentification utilisateur sécurisée
- 📊 Prédiction de l'obésité basée sur des données de santé
- 📈 Tableau de bord administrateur
- 📱 Interface web responsive
- 🐳 Déploiement avec Docker

## Technologies Utilisées

- **Backend**: FastAPI, Python
- **Base de données**: SQLite
- **Machine Learning**: scikit-learn, pandas, numpy
- **Frontend**: HTML, CSS, JavaScript
- **Déploiement**: Docker, Docker Compose

## Installation et Démarrage

### Méthode 1: Script automatique (Recommandé)

```bash
# Windows
DEMARRER.bat

# Ou PowerShell
.\DEMARRER.ps1
```

### Méthode 2: Installation manuelle

1. **Cloner le repository**
```bash
git clone https://github.com/htdeaf/ObesiTrack-API-S-curis-e-de-Pr-diction-de-l-Ob-sit-avec-FastAPI-et-Docker.git
cd ObesiTrack-API-S-curis-e-de-Pr-diction-de-l-Ob-sit-avec-FastAPI-et-Docker
```

2. **Installer les dépendances**
```bash
pip install -r backend/requirements.txt
```

3. **Initialiser la base de données**
```bash
python init_database.py
```

4. **Démarrer le serveur**
```bash
python start_obesitrack.py
```

## Utilisation

1. Accédez à `http://localhost:8000` dans votre navigateur
2. Créez un compte utilisateur
3. Connectez-vous et utilisez l'interface de prédiction
4. Consultez vos prédictions dans l'historique

## API Endpoints

- `POST /api/auth/register` - Inscription utilisateur
- `POST /api/auth/login` - Connexion utilisateur
- `POST /api/predict` - Prédiction d'obésité
- `GET /api/predictions/history` - Historique des prédictions

## Structure du Projet

```
ObesiTrack/
├── backend/
│   ├── app/
│   │   ├── static/          # Fichiers HTML/CSS/JS
│   │   ├── routes/          # Routes API
│   │   ├── ml/              # Modèles ML
│   │   └── ...
│   └── requirements.txt
├── data/                    # Données d'entraînement
├── docker-compose.yml
└── README.md
```

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou soumettre une pull request.

## Licence

Ce projet est sous licence MIT.
