"""Ruta para iniciar sesion con una cuenta de usuario."""

import logging

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.db.database import get_db
from app.queries.auth import authenticate_user

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["autenticacion"])


class LoginRequest(BaseModel):
    """Credenciales recibidas para iniciar sesion."""

    nombre_usuario: str = Field(min_length=1, max_length=80)
    contrasena: str = Field(min_length=1)


class LoginResponse(BaseModel):
    """Identidad de la cuenta autenticada."""

    id_cuenta: int
    nombre_usuario: str


@router.post("/login", response_model=LoginResponse)
def login(
    credentials: LoginRequest,
    db: Session = Depends(get_db),
) -> LoginResponse:
    """Valida las credenciales y devuelve la identidad de la cuenta."""
    try:
        account = authenticate_user(
            db,
            credentials.nombre_usuario,
            hash_password(credentials.contrasena),
        )
    except SQLAlchemyError as exc:
        logger.exception("Fallo la consulta de autenticacion")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="No se pudo validar la cuenta en la base de datos.",
        ) from exc

    if account is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nombre de usuario o contrasena incorrectos.",
        )

    return LoginResponse(
        id_cuenta=account["id_cuenta"],
        nombre_usuario=account["nombre_usuario"],
    )
