"""Consultas pequeñas para comprobar la disponibilidad de PostgreSQL."""

from sqlalchemy import text
from sqlalchemy.orm import Session

HEALTH_CHECK_QUERY = text("SELECT 1")


def check_database_connection(db: Session) -> int:
    """Ejecuta una consulta sin tablas de negocio para validar la conexion."""
    return db.execute(HEALTH_CHECK_QUERY).scalar_one()
