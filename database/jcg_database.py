import psycopg2
import psycopg2.extras
import os
from fastapi import HTTPException, status

def jcg_get_connection():
    """
    Establece y retorna la conexión a la base de datos PostgreSQL
    utilizando psycopg2 con cursor dict para mapear resultados como diccionarios.
    """
    try:
        jcg_conexion = psycopg2.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "postgres"),
            dbname=os.getenv("DB_NAME", "clinica_salud_integral"),
            port=os.getenv("DB_PORT", "5432"),
            cursor_factory=psycopg2.extras.RealDictCursor
        )
        return jcg_conexion
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Error de conexión a la base de datos PostgreSQL: {str(exc)}"
        )
