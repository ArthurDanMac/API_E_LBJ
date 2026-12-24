"""Funciones de hashing compatibles con el formato de contrasena almacenado."""

import hashlib


def hash_password(password: str) -> str:
    """Calcula el SHA-256 hexadecimal esperado en cuenta_usuario.contrasena_hash."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
