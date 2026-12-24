# API_E_LBJ

API web de la Escuela Primaria Lic. Benito Juarez. La estructura inicial usa
FastAPI y SQLAlchemy para conectarse a PostgreSQL.

## Archivos de conexion

- `app/core/config.py`: carga `DATABASE_URL` desde el entorno o `.env`.
- `app/db/database.py`: crea el motor PostgreSQL y provee una sesion por solicitud.
- `app/queries/health.py`: contiene `SELECT 1`, consulta de prueba sin tablas de negocio.
- `app/routes/health.py`: expone la ruta `GET /api/health/db`.
- `app/routes/auth.py` y `app/queries/auth.py`: exponen `POST /api/auth/login`
  y validan las credenciales contra `public.cuenta_usuario`.
- `app/core/security.py`: calcula el SHA-256 hexadecimal de la contrasena recibida.
- `app/main.py`: crea la aplicacion e incorpora las rutas.
- `.env`: configuracion local; reemplaza los valores de ejemplo por los de tu BD.
- `.env.example`: plantilla para configurar otros entornos. No contiene credenciales reales.

## Ejecucion local

1. Crea y activa un entorno virtual de Python.
2. Instala las dependencias: `pip install -r requirements.txt`.
3. Edita `.env` con la URL entregada por tu proveedor PostgreSQL:
   `postgresql+psycopg://usuario:clave@host:5432/base_de_datos`.
4. Inicia la API: `uvicorn app.main:app --reload`.
5. Comprueba la conexion en `http://127.0.0.1:8000/api/health/db`.
   La documentacion interactiva esta en `http://127.0.0.1:8000/docs`.

La ruta de estado y el inicio de sesion devuelven HTTP 503 si falla la consulta
a PostgreSQL.

## Inicio de sesion

`POST /api/auth/login` recibe `nombre_usuario` y `contrasena`:

```json
{
  "nombre_usuario": "usuario",
  "contrasena": "contrasena"
}
```

La API calcula SHA-256 y consulta la cuenta con ambos valores. Esta ruta es
compatible con hashes SHA-256 hexadecimales ya almacenados. SHA-256 sin salt no
es adecuado para proteger contrasenas; para cuentas nuevas se recomienda
migrar a un algoritmo especifico para contrasenas, como Argon2id, de forma
coordinada con el proceso que crea o actualiza las cuentas.
