import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from datetime import datetime
import joblib
import json

# --- Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "..", "..", "data", "ObesityDataSet_raw_and_data_sinthetic.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
METRICS_PATH = os.path.join(BASE_DIR, "model_metrics.json")

# --- Load CSV ---
df = pd.read_csv(CSV_PATH, encoding="utf-8")
df.columns = df.columns.str.strip()

# --- Target & features ---
target = "NObeyesdad"
y = df[target].astype(str)
X = df.drop(columns=[target])

# --- Preprocessing ---
# Binary Yes/No → 1/0
yes_no_cols = ["family_history_with_overweight", "FAVC", "SMOKE", "SCC"]
for col in yes_no_cols:
    X[col] = X[col].astype(str).str.strip().str.lower().map({"yes": 1, "no": 0})

# Numeric
numeric_cols = ["Age", "Height", "Weight", "FCVC", "NCP", "CH2O", "FAF", "TUE"]
for col in numeric_cols:
    X[col] = pd.to_numeric(X[col], errors="coerce").fillna(X[col].mean())

# Categorical
categorical_cols = ["Gender", "CAEC", "MTRANS", "CALC"]
for col in categorical_cols:
    X[col] = X[col].astype(str).fillna("Unknown")

# --- Train/Test Split ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# --- Pipeline ---
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("bin", "passthrough", yes_no_cols),
    ]
)

model = Pipeline(steps=[
    ("preprocess", preprocessor),
    ("clf", RandomForestClassifier(n_estimators=100, random_state=42))
])

# --- Train ---
model.fit(X_train, y_train)

# --- Evaluate ---
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred, output_dict=True)

print(f"Accuracy: {accuracy:.4f}")
print(classification_report(y_test, y_pred))

# --- Save Model ---
joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")

# --- Save Metrics ---
metrics = {
    "model_name": "RandomForestClassifier",
    "training_date": datetime.now().isoformat(),
    "accuracy": round(accuracy, 4),
    "classification_report": report
}

with open(METRICS_PATH, "w") as f:
    json.dump(metrics, f, indent=4)

print(f"Metrics saved to {METRICS_PATH}")
