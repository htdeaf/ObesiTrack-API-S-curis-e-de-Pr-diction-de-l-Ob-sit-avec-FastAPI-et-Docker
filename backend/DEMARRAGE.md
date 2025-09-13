# 🚀 Guide de démarrage - ObesiTrack

## ⚠️ Problème courant : uvicorn non trouvé

Si vous voyez l'erreur `uvicorn : Le terme «uvicorn» n'est pas reconnu`, voici les solutions :

### Solution 1 : Utiliser Python -m uvicorn
```bash
# Dans le dossier backend/
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Solution 2 : Installer uvicorn globalement
```bash
pip install uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Solution 3 : Utiliser le script de démarrage
```bash
# Dans le dossier backend/
python start_server.py
```

## 📁 Structure des dossiers

Assurez-vous d'être dans le bon répertoire :
```
ObesiTrack/
└── backend/          ← VOUS DEVEZ ÊTRE ICI
    ├── app/
    │   ├── main.py
    │   └── static/
    ├── start_server.py
    └── test_pages.py
```

## 🔧 Commandes de test

### Tester que l'application fonctionne
```bash
python test_pages.py
```

### Tester la prédiction
```bash
python test_prediction.py
```

## 🌐 URLs de l'application

Une fois le serveur démarré, ouvrez votre navigateur sur :
- **Page d'accueil** : http://localhost:8000/
- **Connexion** : http://localhost:8000/login
- **Inscription** : http://localhost:8000/register
- **Prédiction** : http://localhost:8000/prediction
- **Historique** : http://localhost:8000/history
- **Profil** : http://localhost:8000/profile
- **Admin** : http://localhost:8000/admin-dashboard

## 🐛 Résolution des problèmes

### Erreur "ModuleNotFoundError: No module named 'app'"
- Assurez-vous d'être dans le dossier `backend/`
- Vérifiez que le fichier `app/main.py` existe

### Erreur "Aucune connexion n'a pu être établie"
- Vérifiez que le serveur est démarré
- Vérifiez que le port 8000 n'est pas utilisé par un autre programme
- Essayez de redémarrer le serveur

### Pages qui ne se chargent pas (404)
- Videz le cache de votre navigateur (Ctrl+Shift+R)
- Redémarrez le serveur

## 📞 Support

Si vous avez des problèmes, vérifiez :
1. Êtes-vous dans le dossier `backend/` ?
2. Le serveur est-il démarré ?
3. Avez-vous vidé le cache de votre navigateur ?
