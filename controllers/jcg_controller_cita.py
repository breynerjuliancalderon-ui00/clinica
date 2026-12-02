from database.jcg_database import jcg_get_connection
from fastapi.responses import JSONResponse

def jcg_listar_citas():
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT c.*,
                   p.nombres as paciente_nombres, p.apellidos as paciente_apellidos,
                   m.nombres as medico_nombres, m.apellidos as medico_apellidos
            FROM jcg_citas c
            JOIN jcg_pacientes p ON c.id_paciente = p.id_paciente
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            ORDER BY c.id_cita ASC
            """
        )
        jcg_citas = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_citas
    except Exception as e:
        print("Error al listar citas:", e)
        return []

def jcg_crear_cita(jcg_cita):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            INSERT INTO jcg_citas (id_paciente, id_medico, fecha, hora, motivo, estado)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                jcg_cita.id_paciente,
                jcg_cita.id_medico,
                jcg_cita.fecha,
                jcg_cita.hora,
                jcg_cita.motivo,
                jcg_cita.estado
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Cita creada exitosamente"}, status_code=201)
    except Exception as e:
        print("Error al crear cita:", e)
        return JSONResponse(content={"message": "Error al crear cita"}, status_code=400)

def jcg_actualizar_cita(id_cita, jcg_cita):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            UPDATE jcg_citas
            SET id_paciente = %s, id_medico = %s, fecha = %s, hora = %s, motivo = %s, estado = %s
            WHERE id_cita = %s
            """,
            (
                jcg_cita.id_paciente,
                jcg_cita.id_medico,
                jcg_cita.fecha,
                jcg_cita.hora,
                jcg_cita.motivo,
                jcg_cita.estado,
                id_cita
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Cita actualizada correctamente"}, status_code=200)
    except Exception as e:
        print("Error al actualizar cita:", e)
        return JSONResponse(content={"message": "Error al actualizar cita"}, status_code=400)

def jcg_eliminar_cita(id_cita):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("DELETE FROM jcg_citas WHERE id_cita = %s", (id_cita,))
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Cita eliminada exitosamente"}, status_code=200)
    except Exception as e:
        print("Error al eliminar cita:", e)
        return JSONResponse(content={"message": "Error al eliminar cita"}, status_code=500)

def jcg_buscar_cita(id_cita):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT c.*,
                   p.nombres as paciente_nombres, p.apellidos as paciente_apellidos,
                   m.nombres as medico_nombres, m.apellidos as medico_apellidos
            FROM jcg_citas c
            JOIN jcg_pacientes p ON c.id_paciente = p.id_paciente
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            WHERE c.id_cita = %s
            """,
            (id_cita,)
        )
        jcg_cita = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()
        if jcg_cita:
            return jcg_cita
        else:
            return JSONResponse(content={"message": "Cita no encontrada"}, status_code=404)
    except Exception as e:
        print("Error al buscar cita:", e)
        return JSONResponse(content={"message": "Error al buscar cita"}, status_code=500)
