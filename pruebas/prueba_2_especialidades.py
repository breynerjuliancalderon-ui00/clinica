import jcg_cliente as c

c.iniciar_servidor()
try:
    c.login()
    c.peticion("CREAR especialidad", "POST", "/jcg/especialidades",
               {"nombre": "Neurología JCG", "descripcion": "Sistema nervioso", "estado": "ACTIVO"})
    c.peticion("LISTAR especialidades", "GET", "/jcg/especialidades")
    i = c.ultimo_id("/jcg/especialidades", "id_especialidad")
    c.peticion("BUSCAR especialidad por ID", "GET", f"/jcg/especialidades/{i}")
    c.peticion("ACTUALIZAR especialidad", "PUT", f"/jcg/especialidades/{i}",
               {"nombre": "Neurología Clínica JCG", "descripcion": "Diagnóstico del sistema nervioso", "estado": "ACTIVO"})
    c.peticion("BUSCAR especialidad actualizada", "GET", f"/jcg/especialidades/{i}")
    c.peticion("ELIMINAR especialidad", "DELETE", f"/jcg/especialidades/{i}")
    c.peticion("BUSCAR especialidad eliminada (debe dar 404)", "GET", f"/jcg/especialidades/{i}")
finally:
    c.detener_servidor()
