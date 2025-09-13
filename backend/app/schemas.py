# app/schemas.py
from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"

# User schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    password: Optional[str] = None

class User(UserBase):
    id: int
    is_active: bool
    role: UserRole
    created_at: datetime

    model_config = {"from_attributes": True}

# Auth schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Prediction schemas
class PredictionBase(BaseModel):
    age: int
    height: float
    weight: float
    gender: str
    family_history_with_overweight: str
    favc: str
    fcvc: int
    ncp: int
    caec: str
    smoke: str
    ch2o: int
    scc: str
    faf: int
    tue: int
    calc: str

    @field_validator('gender')
    def validate_gender(cls, v):
        if v not in ['Male', 'Female']:
            raise ValueError('Gender must be Male or Female')
        return v

    @field_validator('family_history_with_overweight', 'favc', 'smoke', 'scc')
    def validate_yes_no(cls, v):
        if v not in ['yes', 'no']:
            raise ValueError('Value must be yes or no')
        return v

    @field_validator('fcvc', 'ncp', 'ch2o', 'faf', 'tue')
    def validate_range(cls, v):
        # Accept a reasonable range; change if your dataset has different bounds
        if v is None or v < 0:
            raise ValueError('Value must be positive')
        return v

    @field_validator('caec')
    def validate_caec(cls, v):
        if v not in ['Sometimes', 'Frequently', 'Always', 'no']:
            raise ValueError('CAEC must be Sometimes, Frequently, Always, or no')
        return v

    @field_validator('calc')
    def validate_calc(cls, v):
        if v not in ['Sometimes', 'Frequently', 'Always', 'no']:
            raise ValueError('CALC must be Sometimes, Frequently, Always, or no')
        return v

class PredictionCreate(PredictionBase):
    pass

class Prediction(PredictionBase):
    id: int
    user_id: int
    prediction: str
    probabilities: Dict[str, float]
    created_at: datetime

    model_config = {"from_attributes": True}

# ML Model metrics schema (optional)
class ModelMetrics(BaseModel):
    model_name: str
    training_date: str
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    classes: List[str]

    model_config = {"protected_namespaces": ()}
