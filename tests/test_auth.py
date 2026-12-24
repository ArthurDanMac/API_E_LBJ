"""Pruebas de la autenticacion sin requerir una base de datos real."""

import hashlib
import unittest

from fastapi import HTTPException

from app.routes.auth import LoginRequest, login


class FakeResult:
    def __init__(self, account: dict[str, int | str] | None) -> None:
        self.account = account

    def mappings(self) -> "FakeResult":
        return self

    def one_or_none(self) -> dict[str, int | str] | None:
        return self.account


class FakeSession:
    def __init__(
        self,
        expected_params: dict[str, str],
        account: dict[str, int | str] | None,
    ) -> None:
        self.expected_params = expected_params
        self.account = account

    def execute(
        self,
        statement: object,
        params: dict[str, str],
    ) -> FakeResult:
        del statement
        if params != self.expected_params:
            return FakeResult(None)
        return FakeResult(self.account)


class LoginTests(unittest.TestCase):
    def test_login_hashes_password_and_returns_account(self) -> None:
        password_hash = hashlib.sha256("secreto".encode("utf-8")).hexdigest()
        db = FakeSession(
            {"nombre_usuario": "ana", "contrasena_hash": password_hash},
            {"id_cuenta": 7, "nombre_usuario": "ana"},
        )

        response = login(LoginRequest(nombre_usuario="ana", contrasena="secreto"), db)

        self.assertEqual(response.id_cuenta, 7)
        self.assertEqual(response.nombre_usuario, "ana")

    def test_login_rejects_invalid_password(self) -> None:
        db = FakeSession(
            {"nombre_usuario": "ana", "contrasena_hash": "hash-guardado"},
            None,
        )

        with self.assertRaises(HTTPException) as error:
            login(LoginRequest(nombre_usuario="ana", contrasena="incorrecta"), db)

        self.assertEqual(error.exception.status_code, 401)


if __name__ == "__main__":
    unittest.main()
