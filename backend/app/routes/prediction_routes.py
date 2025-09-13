# app/routes/prediction_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import joblib
import numpy as np
import json
import os
import pandas as pd

from .. import crud, schemas, auth
from ..database import get_db
from ..config import settings

router = APIRouter(prefix="/predictions", tags=["predictions"])

# Load ML pipeline (preprocessing + model) if available
model = None
if os.path.exists(settings.MODEL_PATH):
    try:
        model = joblib.load(settings.MODEL_PATH)
    except Exception as e:
        print(f"Error loading ML pipeline: {e}")
        model = None
else:
    print(f"Model file not found at {settings.MODEL_PATH}; prediction endpoints will be disabled.")

def _build_inference_dataframe(pred: schemas.PredictionCreate) -> pd.DataFrame:
   
    yes_no_map = {"yes": 1, "no": 0}

    data = {
        # Categorical expected as strings
        "Gender": pred.gender,
        # Numeric
        "Age": pred.age,
        "Height": pred.height,
        "Weight": pred.weight,
        # yes/no expected as 1/0 (done outside the saved pipeline during training)
        "family_history_with_overweight": yes_no_map.get(pred.family_history_with_overweight, 0),
        "FAVC": yes_no_map.get(pred.favc, 0),
        # Numeric continues
        "FCVC": pred.fcvc,
        "NCP": pred.ncp,
        # Categorical
        "CAEC": pred.caec,
        # yes/no mapped
        "SMOKE": yes_no_map.get(pred.smoke, 0),
        # Numeric continues
        "CH2O": pred.ch2o,
        # yes/no mapped
        "SCC": yes_no_map.get(pred.scc, 0),
        # Numeric continues
        "FAF": pred.faf,
        "TUE": pred.tue,
        # Categorical
        "CALC": pred.calc,
        # MTRANS was present during training; default to common category
        "MTRANS": "Public_Transportation",
    }

    df = pd.DataFrame([data])
    return df

@router.post("/", response_model=schemas.Prediction)
def create_prediction(
    prediction: schemas.PredictionCreate,
    current_user: schemas.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    if model is None:
        raise HTTPException(status_code=503, detail="ML model not available")
    
    # Debug logging
    print(f"Received prediction data: {prediction.dict()}")

    try:
        X_df = _build_inference_dataframe(prediction)
        # If saved pipeline contains preprocessing, directly call predict/predict_proba
        if hasattr(model, "predict"):
            preds = model.predict(X_df)
            proba = None
            try:
                proba = model.predict_proba(X_df)[0]
            except Exception:
                # some models might not implement predict_proba
                proba = None

            predicted_label = preds[0]
            # If pipeline stored classes_ attribute
            if hasattr(model, "classes_"):
                classes = list(model.classes_)
            else:
                classes = []

            # create probabilities dict
            probabilities = {}
            if proba is not None and classes:
                probabilities = {str(c): float(p) for c, p in zip(classes, proba)}
            elif classes:
                # fallback: uniform zero probabilities
                probabilities = {str(c): 0.0 for c in classes}
            else:
                probabilities = {}

        else:
            raise HTTPException(status_code=500, detail="Loaded ML object is not a valid estimator")

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {e}")

    # Save to DB
    db_prediction = crud.create_prediction(
        db=db,
        prediction=prediction,
        user_id=current_user.id,
        obesity_class=str(predicted_label),
        probabilities=probabilities
    )

    # Convert stored JSON back to dict for response
    if isinstance(db_prediction.probabilities, str):
        db_prediction.probabilities = json.loads(db_prediction.probabilities)

    return db_prediction

@router.get("/my-predictions", response_model=List[schemas.Prediction])
def read_my_predictions(
    skip: int = 0,
    limit: int = 100,
    current_user: schemas.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    predictions = crud.get_predictions_by_user(db=db, user_id=current_user.id, skip=skip, limit=limit)
    for pred in predictions:
        if isinstance(pred.probabilities, str):
            pred.probabilities = json.loads(pred.probabilities)
    return predictions

@router.get("/{prediction_id}", response_model=schemas.Prediction)
def read_prediction(
    prediction_id: int,
    current_user: schemas.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    db_prediction = crud.get_prediction(db, prediction_id=prediction_id)
    if db_prediction is None:
        raise HTTPException(status_code=404, detail="Prediction not found")

    if db_prediction.user_id != current_user.id and current_user.role != schemas.UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not enough permissions")

    if isinstance(db_prediction.probabilities, str):
        db_prediction.probabilities = json.loads(db_prediction.probabilities)

    return db_prediction
