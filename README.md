# API_E_LBJ

API web de la Escuela Primaria Lic. Benito Juarez. La estructura inicial usa
FastAPI y SQLAlchemy para conectarse a PostgreSQL.

## Archivos de conexion

- `app/core/config.py`: carga `DATABASE_URL` desde el entorno o `.env`.
- `app/db/database.py`: crea el motor PostgreSQL y provee una sesion por solicitud.
- `app/queries/health.py`: contiene `SELECT 1`, consulta de prueba sin tablas de negocio.
- `app/routes/health.py`: expone la ruta `GET /api/health/db`.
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

La ruta de estado devuelve HTTP 503 si la consulta a PostgreSQL falla. No se
incluyen rutas ni consultas de negocio porque todavia no se ha definido el
esquema de la base de datos.
