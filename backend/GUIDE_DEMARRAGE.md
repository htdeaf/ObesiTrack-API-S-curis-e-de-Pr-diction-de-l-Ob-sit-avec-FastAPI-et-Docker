# 🚀 Guide de démarrage - ObesiTrack

## ✅ Votre application est prête !

L'application ObesiTrack est entièrement configurée et fonctionnelle. Voici comment la démarrer :

## 📁 Structure des dossiers

```
ObesiTrack/
└── backend/          ← VOUS DEVEZ ÊTRE ICI
    ├── app/
    │   ├── main.py
    │   └── static/
    ├── run_server.py
    └── test_pages.py
```

## 🚀 Démarrage de l'application

### Option 1 : Commande uvicorn (recommandée)
```bash
# Dans le dossier backend/
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 2 : Script de démarrage
```bash
# Dans le dossier backend/
python run_server.py
```

### Option 3 : Exécution directe
```bash
# Dans le dossier backend/
python app/main.py
```

## 🌐 URLs de l'application

Une fois le serveur démarré, ouvrez votre navigateur sur :

- **🏠 Page d'accueil** : http://localhost:8000/
- **🔐 Connexion** : http://localhost:8000/login
- **📝 Inscription** : http://localhost:8000/register
- **🔮 Prédiction** : http://localhost:8000/prediction
- **📊 Historique** : http://localhost:8000/history
- **👤 Profil** : http://localhost:8000/profile
- **⚙️ Admin** : http://localhost:8000/admin-dashboard

## 🧪 Tests

### Tester que l'application fonctionne
```bash
python test_pages.py
```

### Tester la prédiction
```bash
python test_prediction.py
```

## 🐛 Résolution des problèmes

### Erreur "ModuleNotFoundError: No module named 'app'"
- **Solution** : Assurez-vous d'être dans le dossier `backend/`
- **Vérification** : `pwd` doit afficher `...\ObesiTrack\backend`

### Erreur "Aucune connexion n'a pu être établie"
- **Solution** : Vérifiez que le serveur est démarré
- **Vérification** : Vous devriez voir des logs uvicorn dans le terminal

### Pages qui ne se chargent pas (404)
- **Solution** : Videz le cache de votre navigateur
- **Méthode** : `Ctrl + Shift + R` ou `F12` > Network > Disable cache

## 📋 Fonctionnalités disponibles

✅ **Interface utilisateur moderne** avec Tailwind CSS
✅ **Authentification** (connexion/inscription)
✅ **Prédiction d'obésité** avec IA
✅ **Historique des prédictions**
✅ **Gestion de profil**
✅ **Tableau de bord administrateur**
✅ **Base de données SQLite** (développement)
✅ **API REST** complète

## 🎯 Prochaines étapes

1. **Démarrez le serveur** avec une des commandes ci-dessus
2. **Ouvrez votre navigateur** sur http://localhost:8000/
3. **Créez un compte** via l'inscription
4. **Testez la prédiction** d'obésité
5. **Explorez toutes les fonctionnalités**

## 📞 Support

Si vous rencontrez des problèmes :
1. Vérifiez que vous êtes dans le dossier `backend/`
2. Vérifiez que le serveur est démarré
3. Videz le cache de votre navigateur
4. Consultez le fichier `TROUBLESHOOTING.md`

---

**🎉 Votre application ObesiTrack est prête à être utilisée !**
