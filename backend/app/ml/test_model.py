import pandas as pd
import joblib

# Charger le modèle
model = joblib.load("model.pkl")

# Exemple de données (mêmes colonnes que le dataset)
example = pd.DataFrame([{
    "Gender": "Male",
    "Age": 25,
    "Height": 175,
    "Weight": 70,
    "family_history_with_overweight": "Yes",
    "FAVC": "Yes",
    "FCVC": 2,
    "NCP": 2,
    "CAEC": "Sometimes",
    "SMOKE": "No",
    "CH2O": 3,
    "SCC": 2,
    "FAF": 3,
    "TUE": 1,
    "CALC": "No",
    "MTRANS": "Public_Transportation"
}])

# Encodage identique à l'entraînement
yes_no_cols = ['family_history_with_overweight', 'FAVC', 'SMOKE', 'CALC']
for col in yes_no_cols:
    example[col] = example[col].str.strip().str.lower().map({'yes': 1, 'no': 0})

categorical_cols = ['Gender', 'CAEC', 'MTRANS']
for col in categorical_cols:
    example[col] = pd.factorize(example[col])[0]

# Prédiction
prediction = model.predict(example)
proba = model.predict_proba(example)

print("Prédiction :", prediction[0])
print("Probabilités :", proba[0])
