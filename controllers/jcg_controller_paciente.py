from database.jcg_database import jcg_get_connection
from fastapi.responses import JSONResponse

def jcg_listar_pacientes():
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("SELECT * FROM jcg_pacientes ORDER BY id_paciente ASC")
        jcg_pacientes = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_pacientes
    except Exception as e:
        print("Error al listar pacientes:", e)
        return []

def jcg_crear_paciente(jcg_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            INSERT INTO jcg_pacientes (identificacion, nombres, apellidos, fecha_nacimiento, telefono, correo, direccion, estado)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                jcg_paciente.identificacion,
                jcg_paciente.nombres,
                jcg_paciente.apellidos,
                jcg_paciente.fecha_nacimiento,
                jcg_paciente.telefono,
                jcg_paciente.correo,
                jcg_paciente.direccion,
                jcg_paciente.estado
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Paciente creado exitosamente"}, status_code=201)
    except Exception as e:
        print("Error al crear paciente:", e)
        return JSONResponse(content={"message": "Error al crear paciente"}, status_code=400)

def jcg_actualizar_paciente(id_paciente, jcg_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            UPDATE jcg_pacientes
            SET identificacion = %s, nombres = %s, apellidos = %s, fecha_nacimiento = %s,
                telefono = %s, correo = %s, direccion = %s, estado = %s
            WHERE id_paciente = %s
            """,
            (
                jcg_paciente.identificacion,
                jcg_paciente.nombres,
                jcg_paciente.apellidos,
                jcg_paciente.fecha_nacimiento,
                jcg_paciente.telefono,
                jcg_paciente.correo,
                jcg_paciente.direccion,
                jcg_paciente.estado,
                id_paciente
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Paciente actualizado correctamente"}, status_code=200)
    except Exception as e:
        print("Error al actualizar paciente:", e)
        return JSONResponse(content={"message": "Error al actualizar paciente"}, status_code=400)

def jcg_eliminar_paciente(id_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("DELETE FROM jcg_pacientes WHERE id_paciente = %s", (id_paciente,))
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Paciente eliminado exitosamente"}, status_code=200)
    except Exception as e:
        print("Error al eliminar paciente:", e)
        return JSONResponse(content={"message": "Error al eliminar paciente"}, status_code=500)

def jcg_buscar_paciente(id_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("SELECT * FROM jcg_pacientes WHERE id_paciente = %s", (id_paciente,))
        jcg_paciente = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()
        if jcg_paciente:
            return jcg_paciente
        else:
            return JSONResponse(content={"message": "Paciente no encontrado"}, status_code=404)
    except Exception as e:
        print("Error al buscar paciente:", e)
        return JSONResponse(content={"message": "Error al buscar paciente"}, status_code=500)

def jcg_obtener_citas_paciente(id_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT c.*, m.nombres as medico_nombres, m.apellidos as medico_apellidos, e.nombre as especialidad
            FROM jcg_citas c
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            LEFT JOIN jcg_especialidades e ON m.id_especialidad = e.id_especialidad
            WHERE c.id_paciente = %s
            ORDER BY c.fecha DESC, c.hora DESC
            """,
            (id_paciente,)
        )
        jcg_citas = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_citas
    except Exception as e:
        print("Error al consultar citas del paciente:", e)
        return []

def jcg_obtener_consultas_paciente(id_paciente):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT con.*, c.fecha as fecha_cita, m.nombres as medico_nombres, m.apellidos as medico_apellidos
            FROM jcg_consultas con
            JOIN jcg_citas c ON con.id_cita = c.id_cita
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            WHERE c.id_paciente = %s
            ORDER BY con.fecha DESC
            """,
            (id_paciente,)
        )
        jcg_consultas = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_consultas
    except Exception as e:
        print("Error al consultar el historial de consultas del paciente:", e)
        return []
