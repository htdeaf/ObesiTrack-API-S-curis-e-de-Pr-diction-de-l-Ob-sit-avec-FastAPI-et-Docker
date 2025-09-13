from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from datetime import timedelta
import json
import sys
import os

# Add the parent directory to the Python path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from app import crud, schemas, auth
from app.database import get_db, engine, Base
from app.config import settings
from app.routes import user_routes, prediction_routes, admin_routes

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION
)

# Configure CORS (dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user_routes.router)
app.include_router(prediction_routes.router)
app.include_router(admin_routes.router)

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Serve HTML pages
@app.get("/", response_class=FileResponse)
async def read_index():
    return FileResponse("app/static/index.html", headers={"Cache-Control": "no-cache"})

@app.get("/login", response_class=FileResponse)
async def read_login():
    return FileResponse("app/static/login.html", headers={"Cache-Control": "no-cache"})

@app.get("/register", response_class=FileResponse)
async def read_register():
    return FileResponse("app/static/register.html", headers={"Cache-Control": "no-cache"})

@app.get("/prediction", response_class=FileResponse)
async def read_prediction():
    return FileResponse("app/static/prediction.html", headers={"Cache-Control": "no-cache"})

@app.get("/history", response_class=FileResponse)
async def read_history():
    return FileResponse("app/static/history.html", headers={"Cache-Control": "no-cache"})

@app.get("/profile", response_class=FileResponse)
async def read_profile():
    return FileResponse("app/static/profile.html", headers={"Cache-Control": "no-cache"})

@app.get("/admin-dashboard", response_class=FileResponse)
async def read_admin_dashboard():
    return FileResponse("app/static/admin-dashboard.html", headers={"Cache-Control": "no-cache"})

# 🔹 Login endpoint (token)
@app.post("/login", response_model=schemas.Token)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# Backward compatibility: some clients may still POST to /token
@app.post("/token", include_in_schema=False)
async def token_compat(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return await login_for_access_token(form_data, db)

@app.get("/metrics")
async def get_model_metrics():
    try:
        with open('app/ml/model_metrics.json', 'r') as f:
            metrics = json.load(f)
        return metrics
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Model metrics not found")

@app.get("/")
async def root():
    return {"message": "Obesity Risk Assessment API", "version": settings.PROJECT_VERSION}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Point d'entrée pour l'exécution directe
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
