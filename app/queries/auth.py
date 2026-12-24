"""Consultas para validar las credenciales de una cuenta."""

from sqlalchemy import text
from sqlalchemy.engine import RowMapping
from sqlalchemy.orm import Session

AUTHENTICATE_USER_QUERY = text(
    """
    SELECT id_cuenta, nombre_usuario
    FROM public.cuenta_usuario
    WHERE nombre_usuario = :nombre_usuario
      AND contrasena_hash = :contrasena_hash
    """
)


def authenticate_user(
    db: Session,
    nombre_usuario: str,
    contrasena_hash: str,
) -> RowMapping | None:
    """Busca una cuenta que coincida con el usuario y el hash de contrasena."""
    return (
        db.execute(
            AUTHENTICATE_USER_QUERY,
            {
                "nombre_usuario": nombre_usuario,
                "contrasena_hash": contrasena_hash,
            },
        )
        .mappings()
        .one_or_none()
    )
