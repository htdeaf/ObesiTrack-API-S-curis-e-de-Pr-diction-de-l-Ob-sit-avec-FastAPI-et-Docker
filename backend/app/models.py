# app/models.py
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from sqlalchemy import Enum as SQLEnum

from .database import Base

class UserRoleEnum(str, enum.Enum):
    ADMIN = "admin"
    USER = "user"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(SQLEnum(UserRoleEnum), default=UserRoleEnum.USER, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    predictions = relationship("Prediction", back_populates="owner", cascade="all, delete-orphan")

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Input features
    age = Column(Integer, nullable=False)
    height = Column(Float, nullable=False)
    weight = Column(Float, nullable=False)
    gender = Column(String, nullable=False)
    family_history_with_overweight = Column(String, nullable=False)
    favc = Column(String, nullable=False)  # Frequent consumption of high caloric food
    fcvc = Column(Integer, nullable=False)  # Frequency of consumption of vegetables
    ncp = Column(Integer, nullable=False)   # Number of main meals
    caec = Column(String, nullable=False)   # Consumption of food between meals
    smoke = Column(String, nullable=False)
    ch2o = Column(Integer, nullable=False)  # Consumption of water daily
    scc = Column(String, nullable=False)    # Calories consumption monitoring
    faf = Column(Integer, nullable=False)   # Physical activity frequency
    tue = Column(Integer, nullable=False)   # Time using technology devices
    calc = Column(String, nullable=False)   # Consumption of alcohol

    # Prediction results
    prediction = Column(String, nullable=False)
    probabilities = Column(Text, nullable=False)  # JSON string of probabilities

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    owner = relationship("User", back_populates="predictions")
