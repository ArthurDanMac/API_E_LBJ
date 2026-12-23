"""Rutas de estado para verificar que la API y PostgreSQL esten disponibles."""

import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.queries.health import check_database_connection

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/health", tags=["estado"])


@router.get("/db")
def database_health(db: Session = Depends(get_db)) -> dict[str, str]:
    """Comprueba la conexion a PostgreSQL y devuelve HTTP 503 si falla."""
    try:
        check_database_connection(db)
    except SQLAlchemyError as exc:
        logger.exception("Fallo la comprobacion de conexion a PostgreSQL")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="No se pudo conectar con la base de datos.",
        ) from exc

    return {"api": "ok", "database": "ok"}
