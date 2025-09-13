# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "Obesity Risk Assessment API")
    PROJECT_VERSION: str = os.getenv("PROJECT_VERSION", "1.0.0")

    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "password")
    POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "db")
    POSTGRES_PORT: str = os.getenv("POSTGRES_PORT", "5432")
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "obesity_db")
    # Use SQLite for development
    DATABASE_URL = f"sqlite:///./backend/obesity.db"

    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-key-here-change-in-production")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

    # ML Model path - expect a single pipeline (preprocessor + model)
    MODEL_PATH: str = os.getenv("MODEL_PATH", "app/ml/model.pkl")

settings = Settings()
