"""Punto de entrada de FastAPI y registro de las rutas."""

from fastapi import FastAPI

from app.routes.auth import router as auth_router
from app.routes.health import router as health_router

app = FastAPI(
    title="API Escuela Primaria Lic. Benito Juarez",
    description="API web conectada a una base de datos PostgreSQL externa.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api")
app.include_router(auth_router, prefix="/api")
