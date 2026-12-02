from database.jcg_database import jcg_get_connection
from fastapi.responses import JSONResponse

def jcg_listar_consultas():
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT con.*,
                   c.fecha as fecha_cita, c.hora as hora_cita,
                   p.nombres as paciente_nombres, p.apellidos as paciente_apellidos,
                   m.nombres as medico_nombres, m.apellidos as medico_apellidos
            FROM jcg_consultas con
            JOIN jcg_citas c ON con.id_cita = c.id_cita
            JOIN jcg_pacientes p ON c.id_paciente = p.id_paciente
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            ORDER BY con.id_consulta ASC
            """
        )
        jcg_consultas = jcg_cursor.fetchall()
        jcg_cursor.close()
        jcg_conexion.close()
        return jcg_consultas
    except Exception as e:
        print("Error al listar consultas:", e)
        return []

def jcg_crear_consulta(jcg_consulta):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            INSERT INTO jcg_consultas (id_cita, fecha, motivo, diagnostico, observaciones, tratamiento)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                jcg_consulta.id_cita,
                jcg_consulta.fecha,
                jcg_consulta.motivo,
                jcg_consulta.diagnostico,
                jcg_consulta.observaciones,
                jcg_consulta.tratamiento
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Consulta creada exitosamente"}, status_code=201)
    except Exception as e:
        print("Error al crear consulta:", e)
        return JSONResponse(content={"message": "Error al crear consulta"}, status_code=400)

def jcg_actualizar_consulta(id_consulta, jcg_consulta):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            UPDATE jcg_consultas
            SET id_cita = %s, fecha = %s, motivo = %s, diagnostico = %s, observaciones = %s, tratamiento = %s
            WHERE id_consulta = %s
            """,
            (
                jcg_consulta.id_cita,
                jcg_consulta.fecha,
                jcg_consulta.motivo,
                jcg_consulta.diagnostico,
                jcg_consulta.observaciones,
                jcg_consulta.tratamiento,
                id_consulta
            )
        )
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Consulta actualizada correctamente"}, status_code=200)
    except Exception as e:
        print("Error al actualizar consulta:", e)
        return JSONResponse(content={"message": "Error al actualizar consulta"}, status_code=400)

def jcg_eliminar_consulta(id_consulta):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute("DELETE FROM jcg_consultas WHERE id_consulta = %s", (id_consulta,))
        jcg_conexion.commit()
        jcg_cursor.close()
        jcg_conexion.close()
        return JSONResponse(content={"message": "Consulta eliminada exitosamente"}, status_code=200)
    except Exception as e:
        print("Error al eliminar consulta:", e)
        return JSONResponse(content={"message": "Error al eliminar consulta"}, status_code=500)

def jcg_buscar_consulta(id_consulta):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        jcg_cursor.execute(
            """
            SELECT con.*,
                   c.fecha as fecha_cita, c.hora as hora_cita,
                   p.nombres as paciente_nombres, p.apellidos as paciente_apellidos,
                   m.nombres as medico_nombres, m.apellidos as medico_apellidos
            FROM jcg_consultas con
            JOIN jcg_citas c ON con.id_cita = c.id_cita
            JOIN jcg_pacientes p ON c.id_paciente = p.id_paciente
            JOIN jcg_medicos m ON c.id_medico = m.id_medico
            WHERE con.id_consulta = %s
            """,
            (id_consulta,)
        )
        jcg_consulta = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()
        if jcg_consulta:
            return jcg_consulta
        else:
            return JSONResponse(content={"message": "Consulta no encontrada"}, status_code=404)
    except Exception as e:
        print("Error al buscar consulta:", e)
        return JSONResponse(content={"message": "Error al buscar consulta"}, status_code=500)
