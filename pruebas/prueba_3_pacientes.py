import jcg_cliente as c, time

c.iniciar_servidor()
try:
    c.login()
    ident = "11" + str(int(time.time()))[-6:]
    c.peticion("CREAR paciente", "POST", "/jcg/pacientes",
               {"identificacion": ident, "nombres": "Julián", "apellidos": "Calderón", "fecha_nacimiento": "2008-03-14",
                "telefono": "3112223344", "correo": "julian.c@email.com", "direccion": "Pitalito, Huila", "estado": "ACTIVO"})
    c.peticion("LISTAR pacientes", "GET", "/jcg/pacientes")
    i = c.ultimo_id("/jcg/pacientes", "id_paciente")
    c.peticion("BUSCAR paciente por ID", "GET", f"/jcg/pacientes/{i}")
    c.peticion("ACTUALIZAR paciente", "PUT", f"/jcg/pacientes/{i}",
               {"identificacion": ident, "nombres": "Julián", "apellidos": "Calderón Garcés", "fecha_nacimiento": "2008-03-14",
                "telefono": "3119998877", "correo": "julian.cg@email.com", "direccion": "Cra 4 # 7-10, Pitalito", "estado": "ACTIVO"})
    c.peticion("BUSCAR paciente actualizado", "GET", f"/jcg/pacientes/{i}")
    c.peticion("ELIMINAR paciente", "DELETE", f"/jcg/pacientes/{i}")
    c.peticion("BUSCAR paciente eliminado (debe dar 404)", "GET", f"/jcg/pacientes/{i}")
finally:
    c.detener_servidor()
