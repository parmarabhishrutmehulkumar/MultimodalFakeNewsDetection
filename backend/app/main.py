from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .routes import news, profile, image, feedback, auth, user
from ..db.database import engine, Base
from ml.news_model.predict import load_artifacts
from ml.profile_model.predict import load_profile_model
import os

# Create DB tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load models at startup
    print("Starting up: Loading ML models...")
    load_artifacts()
    load_profile_model()
    print("Models loaded successfully.")
    yield
    # Clean up at shutdown
    print("Shutting down...")

app = FastAPI(
    title="Misinformation Detection API",
    description="Modular system for News, Profile, and Image verification",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(news.router)
app.include_router(profile.router)
app.include_router(image.router)
app.include_router(feedback.router)

@app.get("/")
async def root():
    return {"message": "Misinformation Detection API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
