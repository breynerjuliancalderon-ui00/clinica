# API REST Clínica Salud Integral (clinica_jcg)

API REST en Python con FastAPI y PostgreSQL (psycopg2, sin ORM), protegida con JWT.
Actividad individual SENA – Análisis y Desarrollo de Software, ficha 3312744.
Autor: Breyner Julián Calderón Garcés.

## Estructura
- `database/` conexión (`jcg_database.py`) y script SQL (`jcg_schema.sql`)
- `models/` modelos Pydantic
- `controllers/` lógica CRUD con SQL parametrizado
- `routers/` endpoints (`/jcg/auth`, `/jcg/especialidades`, `/jcg/medicos`, `/jcg/pacientes`, `/jcg/citas`, `/jcg/consultas`)
- `security/` creación y verificación de tokens JWT
- `pruebas/` cliente y scripts de prueba de la API

## Ejecución
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python setup_db.py
python main.py
```
Documentación interactiva: http://127.0.0.1:8000/docs  
Usuario de prueba: `admin` / `admin123`
