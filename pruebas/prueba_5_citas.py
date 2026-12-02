import jcg_cliente as c

c.iniciar_servidor()
try:
    c.login()
    c.peticion("CREAR cita (paciente 2 con médico 1)", "POST", "/jcg/citas",
               {"id_paciente": 2, "id_medico": 1, "fecha": "2026-12-10", "hora": "14:30:00",
                "motivo": "Control de presión arterial", "estado": "PROGRAMADA"})
    c.peticion("LISTAR citas", "GET", "/jcg/citas")
    i = c.ultimo_id("/jcg/citas", "id_cita")
    c.peticion("BUSCAR cita por ID", "GET", f"/jcg/citas/{i}")
    c.peticion("ACTUALIZAR cita", "PUT", f"/jcg/citas/{i}",
               {"id_paciente": 2, "id_medico": 1, "fecha": "2026-12-11", "hora": "09:00:00",
                "motivo": "Control de presión arterial (reprogramada)", "estado": "CONFIRMADA"})
    c.peticion("BUSCAR cita actualizada", "GET", f"/jcg/citas/{i}")
    c.peticion("ELIMINAR cita", "DELETE", f"/jcg/citas/{i}")
    c.peticion("BUSCAR cita eliminada (debe dar 404)", "GET", f"/jcg/citas/{i}")
finally:
    c.detener_servidor()
