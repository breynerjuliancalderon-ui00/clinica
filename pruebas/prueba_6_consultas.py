import jcg_cliente as c

c.iniciar_servidor()
try:
    c.login()
    c.peticion("CREAR cita base para la consulta", "POST", "/jcg/citas",
               {"id_paciente": 2, "id_medico": 2, "fecha": "2026-12-12", "hora": "10:00:00",
                "motivo": "Dolor de garganta", "estado": "ATENDIDA"})
    id_cita = c.ultimo_id("/jcg/citas", "id_cita")
    c.peticion("CREAR consulta", "POST", "/jcg/consultas",
               {"id_cita": id_cita, "fecha": "2026-12-12", "motivo": "Dolor de garganta", "diagnostico": "Faringitis viral",
                "observaciones": "Sin fiebre", "tratamiento": "Reposo e hidratación"})
    c.peticion("LISTAR consultas", "GET", "/jcg/consultas", max_items=2)
    i = c.ultimo_id("/jcg/consultas", "id_consulta")
    c.peticion("BUSCAR consulta por ID", "GET", f"/jcg/consultas/{i}")
    c.peticion("ACTUALIZAR consulta", "PUT", f"/jcg/consultas/{i}",
               {"id_cita": id_cita, "fecha": "2026-12-12", "motivo": "Dolor de garganta", "diagnostico": "Faringitis viral leve",
                "observaciones": "Control en 8 días", "tratamiento": "Reposo, hidratación y acetaminofén"})
    c.peticion("BUSCAR consulta actualizada", "GET", f"/jcg/consultas/{i}")
    c.peticion("ELIMINAR consulta", "DELETE", f"/jcg/consultas/{i}")
    c.peticion("BUSCAR consulta eliminada (debe dar 404)", "GET", f"/jcg/consultas/{i}")
    c.peticion("ELIMINAR cita base", "DELETE", f"/jcg/citas/{id_cita}")
finally:
    c.detener_servidor()
