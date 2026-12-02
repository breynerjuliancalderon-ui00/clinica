import jcg_cliente as c, time

c.iniciar_servidor()
try:
    c.login()
    ident = "77" + str(int(time.time()))[-6:]
    c.peticion("CREAR médico", "POST", "/jcg/medicos",
               {"identificacion": ident, "nombres": "Laura", "apellidos": "Garcés", "telefono": "3205556677",
                "correo": "laura.garces@clinica.com", "id_especialidad": 5, "estado": "ACTIVO"})
    c.peticion("LISTAR médicos", "GET", "/jcg/medicos")
    i = c.ultimo_id("/jcg/medicos", "id_medico")
    c.peticion("BUSCAR médico por ID", "GET", f"/jcg/medicos/{i}")
    c.peticion("ACTUALIZAR médico", "PUT", f"/jcg/medicos/{i}",
               {"identificacion": ident, "nombres": "Laura", "apellidos": "Garcés Muñoz", "telefono": "3205556677",
                "correo": "laura.gm@clinica.com", "id_especialidad": 1, "estado": "ACTIVO"})
    c.peticion("BUSCAR médico actualizado", "GET", f"/jcg/medicos/{i}")
    c.peticion("ELIMINAR médico", "DELETE", f"/jcg/medicos/{i}")
    c.peticion("BUSCAR médico eliminado (debe dar 404)", "GET", f"/jcg/medicos/{i}")
finally:
    c.detener_servidor()
