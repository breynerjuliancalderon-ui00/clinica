from database.jcg_database import jcg_get_connection
from fastapi.responses import JSONResponse

def jcg_listar_medicos():
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT m.*, e.nombre as nombre_especialidad
            FROM jcg_medicos m
            LEFT JOIN jcg_especialidades e ON m.id_especialidad = e.id_especialidad
            ORDER BY m.id_medico ASC
            """
        )
        jcg_medicos = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_medicos
    except Exception as e:
        print("Error al listar médicos:", e)
        return []

def jcg_crear_medico(jcg_medico):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            INSERT INTO jcg_medicos (identificacion, nombres, apellidos, telefono, correo, id_especialidad, estado)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                jcg_medico.identificacion,
                jcg_medico.nombres,
                jcg_medico.apellidos,
                jcg_medico.telefono,
                jcg_medico.correo,
                jcg_medico.id_especialidad,
                jcg_medico.estado
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Médico creado exitosamente"}, status_code=201)
    except Exception as e:
        print("Error al crear médico:", e)
        return JSONResponse(content={"message": "Error al crear médico"}, status_code=400)

def jcg_actualizar_medico(id_medico, jcg_medico):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            UPDATE jcg_medicos
            SET identificacion = %s, nombres = %s, apellidos = %s, telefono = %s, correo = %s, id_especialidad = %s, estado = %s
            WHERE id_medico = %s
            """,
            (
                jcg_medico.identificacion,
                jcg_medico.nombres,
                jcg_medico.apellidos,
                jcg_medico.telefono,
                jcg_medico.correo,
                jcg_medico.id_especialidad,
                jcg_medico.estado,
                id_medico
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Médico actualizado correctamente"}, status_code=200)
    except Exception as e:
        print("Error al actualizar médico:", e)
        return JSONResponse(content={"message": "Error al actualizar médico"}, status_code=400)

def jcg_eliminar_medico(id_medico):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("DELETE FROM jcg_medicos WHERE id_medico = %s", (id_medico,))
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Médico eliminado exitosamente"}, status_code=200)
    except Exception as e:
        print("Error al eliminar médico:", e)
        return JSONResponse(content={"message": "Error al eliminar médico"}, status_code=500)

def jcg_buscar_medico(id_medico):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT m.*, e.nombre as nombre_especialidad
            FROM jcg_medicos m
            LEFT JOIN jcg_especialidades e ON m.id_especialidad = e.id_especialidad
            WHERE m.id_medico = %s
            """,
            (id_medico,)
        )
        jcg_medico = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()
        if jcg_medico:
            return jcg_medico
        else:
            return JSONResponse(content={"message": "Médico no encontrado"}, status_code=404)
    except Exception as e:
        print("Error al buscar médico:", e)
        return JSONResponse(content={"message": "Error al buscar médico"}, status_code=500)

def jcg_obtener_citas_medico(id_medico):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT c.*, p.nombres as paciente_nombres, p.apellidos as paciente_apellidos
            FROM jcg_citas c
            JOIN jcg_pacientes p ON c.id_paciente = p.id_paciente
            WHERE c.id_medico = %s
            ORDER BY c.fecha DESC, c.hora DESC
            """,
            (id_medico,)
        )
        jcg_citas = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_citas
    except Exception as e:
        print("Error al consultar citas del médico:", e)
        return []
