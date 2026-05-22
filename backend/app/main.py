"""
DevVault API — Code-Snippet & Dokumentations-Manager.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base

# Tabellen automatisch erstellen (für Dev; in Prod Alembic verwenden)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevVault API",
    description="Code-Snippet und Dokumentations-Manager für Entwickler",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "DevVault API", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "ok"}
