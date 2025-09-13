# Guide de résolution des problèmes - ObesiTrack

## 🚨 Problème : Erreur 404 pour les pages HTML

### Symptômes
- `INFO: 127.0.0.1:XXXXX - "GET /history.html HTTP/1.1" 404 Not Found`
- Les pages ne se chargent pas correctement
- Redirections vers des URLs `.html` qui n'existent plus

### ✅ Solution

#### 1. Vider le cache du navigateur
**Chrome/Edge :**
- Appuyez sur `Ctrl + Shift + R` (rechargement forcé)
- Ou `F12` > Onglet "Network" > Cochez "Disable cache"

**Firefox :**
- Appuyez sur `Ctrl + Shift + R`
- Ou `F12` > Onglet "Network" > Paramètres > "Disable cache"

#### 2. Redémarrer le serveur
```bash
# Arrêter le serveur (Ctrl+C)
# Puis redémarrer
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### 3. Tester les routes
```bash
python test_pages.py
```

## 🔧 Problème : Erreur 422 lors de la prédiction

### Symptômes
- `INFO: 127.0.0.1:XXXXX - "POST /predictions/ HTTP/1.1" 422 Unprocessable Content`
- Le formulaire de prédiction ne fonctionne pas

### ✅ Solution

1. **Vérifier que tous les champs sont remplis** - Le formulaire a maintenant une validation côté client
2. **Vérifier les valeurs** :
   - Âge : nombre positif
   - Taille : nombre positif (en cm)
   - Poids : nombre positif (en kg)
   - Tous les champs sont obligatoires

3. **Tester avec des données valides** :
```bash
python test_prediction.py
```

## 🌐 URLs correctes

- Page d'accueil : `http://localhost:8000/`
- Connexion : `http://localhost:8000/login`
- Inscription : `http://localhost:8000/register`
- Prédiction : `http://localhost:8000/prediction`
- Historique : `http://localhost:8000/history`
- Profil : `http://localhost:8000/profile`
- Admin : `http://localhost:8000/admin-dashboard`

## 🚀 Démarrage de l'application

```bash
# Dans le dossier backend/
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Puis ouvrir `http://localhost:8000` dans votre navigateur.

## 📝 Notes importantes

- Toutes les URLs utilisent maintenant les routes FastAPI (sans `.html`)
- Le cache du navigateur peut causer des problèmes - videz-le si nécessaire
- L'application utilise SQLite en mode développement
- Les en-têtes `Cache-Control: no-cache` sont maintenant ajoutés pour éviter les problèmes de cache
