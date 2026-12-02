import jcg_cliente as c

c.iniciar_servidor()
try:
    c.login()
    c.peticion("CITAS de un paciente: GET /jcg/pacientes/1/citas", "GET", "/jcg/pacientes/1/citas")
    c.peticion("HISTORIAL de consultas de un paciente: GET /jcg/pacientes/1/consultas", "GET", "/jcg/pacientes/1/consultas")
    c.peticion("CITAS asignadas a un médico: GET /jcg/medicos/1/citas", "GET", "/jcg/medicos/1/citas")
finally:
    c.detener_servidor()
