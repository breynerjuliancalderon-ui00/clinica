from database.jcg_database import jcg_get_connection
from fastapi.responses import JSONResponse

def jcg_listar_especialidades():
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("SELECT * FROM jcg_especialidades ORDER BY id_especialidad ASC")
        jcg_especialidades = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_especialidades
    except Exception as e:
        print("Error al listar especialidades:", e)
        return []

def jcg_crear_especialidad(jcg_especialidad):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            INSERT INTO jcg_especialidades (nombre, descripcion, estado)
            VALUES (%s, %s, %s)
            """,
            (jcg_especialidad.nombre, jcg_especialidad.descripcion, jcg_especialidad.estado)
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Especialidad creada exitosamente"}, status_code=201)
    except Exception as e:
        print("Error al crear especialidad:", e)
        return JSONResponse(content={"message": "Error al crear especialidad"}, status_code=400)

def jcg_actualizar_especialidad(id_especialidad, jcg_especialidad):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            UPDATE jcg_especialidades
            SET nombre = %s, descripcion = %s, estado = %s
            WHERE id_especialidad = %s
            """,
            (jcg_especialidad.nombre, jcg_especialidad.descripcion, jcg_especialidad.estado, id_especialidad)
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Especialidad actualizada correctamente"}, status_code=200)
    except Exception as e:
        print("Error al actualizar especialidad:", e)
        return JSONResponse(content={"message": "Error al actualizar especialidad"}, status_code=400)

def jcg_eliminar_especialidad(id_especialidad):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("DELETE FROM jcg_especialidades WHERE id_especialidad = %s", (id_especialidad,))
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Especialidad eliminada exitosamente"}, status_code=200)
    except Exception as e:
        print("Error al eliminar especialidad:", e)
        return JSONResponse(content={"message": "Error al eliminar especialidad"}, status_code=500)

def jcg_buscar_especialidad(id_especialidad):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("SELECT * FROM jcg_especialidades WHERE id_especialidad = %s", (id_especialidad,))
        jcg_especialidad = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()
        if jcg_especialidad:
            return jcg_especialidad
        else:
            return JSONResponse(content={"message": "Especialidad no encontrada"}, status_code=404)
    except Exception as e:
        print("Error al buscar especialidad:", e)
        return JSONResponse(content={"message": "Error al buscar especialidad"}, status_code=500)
