# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from .config import settings

# Création du moteur de connexion
engine = create_engine(settings.DATABASE_URL, future=True)

# Création de la session locale
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

# Base pour les modèles ORM
Base = declarative_base()

# Dépendance pour récupérer une session DB (à utiliser dans FastAPI avec Depends)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
