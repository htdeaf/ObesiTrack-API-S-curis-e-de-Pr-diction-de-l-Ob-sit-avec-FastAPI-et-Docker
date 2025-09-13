# app/routes/admin_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json

from .. import crud, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users", response_model=List[schemas.User])
def read_users(
    skip: int = 0,
    limit: int = 100,
    current_user: schemas.User = Depends(auth.get_current_admin_user),
    db: Session = Depends(get_db)
):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@router.get("/users/{user_id}", response_model=schemas.User)
def read_user(
    user_id: int,
    current_user: schemas.User = Depends(auth.get_current_admin_user),
    db: Session = Depends(get_db)
):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.put("/users/{user_id}", response_model=schemas.User)
def update_user(
    user_id: int,
    user_update: schemas.UserUpdate,
    current_user: schemas.User = Depends(auth.get_current_admin_user),
    db: Session = Depends(get_db)
):
    hashed_password = None
    if user_update.password:
        hashed_password = auth.get_password_hash(user_update.password)
    db_user = crud.update_user(db, user_id=user_id, user_update=user_update, hashed_password=hashed_password)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    current_user: schemas.User = Depends(auth.get_current_admin_user),
    db: Session = Depends(get_db)
):
    db_user = crud.delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}

@router.get("/predictions", response_model=List[schemas.Prediction])
def read_all_predictions(
    skip: int = 0,
    limit: int = 100,
    current_user: schemas.User = Depends(auth.get_current_admin_user),
    db: Session = Depends(get_db)
):
    predictions = crud.get_all_predictions(db, skip=skip, limit=limit)
    for pred in predictions:
        if isinstance(pred.probabilities, str):
            pred.probabilities = json.loads(pred.probabilities)
    return predictions
