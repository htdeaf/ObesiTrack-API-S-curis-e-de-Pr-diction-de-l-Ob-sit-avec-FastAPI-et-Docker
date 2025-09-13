# app/crud.py
from sqlalchemy.orm import Session
import json

from . import models, schemas

# User CRUD
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    db_user = models.User(
        email=user.email,
        hashed_password=hashed_password,
        full_name=user.full_name
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate, hashed_password: str = None):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None

    if user_update.email:
        db_user.email = user_update.email
    if user_update.full_name:
        db_user.full_name = user_update.full_name
    if user_update.password and hashed_password:
        db_user.hashed_password = hashed_password

    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user

# Prediction CRUD
def create_prediction(db: Session, prediction: schemas.PredictionCreate, user_id: int,
                      obesity_class: str, probabilities: dict):
    db_prediction = models.Prediction(
        **prediction.dict(),
        user_id=user_id,
        prediction=obesity_class,
        probabilities=json.dumps(probabilities)
    )
    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    return db_prediction

def get_predictions_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Prediction).filter(
        models.Prediction.user_id == user_id
    ).order_by(models.Prediction.created_at.desc()).offset(skip).limit(limit).all()

def get_all_predictions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Prediction).order_by(models.Prediction.created_at.desc()).offset(skip).limit(limit).all()

def get_prediction(db: Session, prediction_id: int):
    return db.query(models.Prediction).filter(models.Prediction.id == prediction_id).first()
