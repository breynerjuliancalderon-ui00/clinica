import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os

def jcg_inicializar_base_datos():
    host = os.getenv("DB_HOST", "127.0.0.1")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "postgres")
    port = os.getenv("DB_PORT", "5432")

    # 1. Crear la base de datos clinica_salud_integral si no existe
    try:
        conn = psycopg2.connect(host=host, user=user, password=password, dbname="postgres", port=port)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = 'clinica_salud_integral';")
        if not cursor.fetchone():
            cursor.execute("CREATE DATABASE clinica_salud_integral;")
            print("Base de datos 'clinica_salud_integral' creada exitosamente.")
        else:
            print("La base de datos 'clinica_salud_integral' ya existe.")
        cursor.close()
        conn.close()
    except Exception as e:
        print("Error al verificar/crear la base de datos:", e)

    # 2. Ejecutar el script jcg_schema.sql en la base de datos de la clínica
    try:
        conn_app = psycopg2.connect(host=host, user=user, password=password, dbname="clinica_salud_integral", port=port)
        cursor_app = conn_app.cursor()

        sql_path = os.path.join("database", "jcg_schema.sql")
        with open(sql_path, "r", encoding="utf-8") as f:
            sql_script = f.read()

        statements = [s.strip() for s in sql_script.split(";") if s.strip()]
        for stmt in statements:
            cursor_app.execute(stmt)

        conn_app.commit()
        print("Tablas y datos de prueba cargados correctamente en PostgreSQL.")
        cursor_app.close()
        conn_app.close()
    except Exception as e:
        print("Error al cargar las tablas y datos:", e)

if __name__ == "__main__":
    jcg_inicializar_base_datos()
