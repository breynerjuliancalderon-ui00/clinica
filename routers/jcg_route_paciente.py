from fastapi import APIRouter, Depends
from models.jcg_models import JcgPacienteCreate, JcgPacienteUpdate
from security.jcg_security import jcg_verificar_token
from controllers.jcg_controller_paciente import (
    jcg_listar_pacientes,
    jcg_buscar_paciente,
    jcg_crear_paciente,
    jcg_actualizar_paciente,
    jcg_eliminar_paciente,
    jcg_obtener_citas_paciente,
    jcg_obtener_consultas_paciente
)

jcg_paciente_router = APIRouter(
    prefix="/jcg/pacientes",
    tags=["Pacientes"],
    dependencies=[Depends(jcg_verificar_token)]
)

@jcg_paciente_router.get("")
def jcg_get_pacientes():
    return jcg_listar_pacientes()

@jcg_paciente_router.get("/{id_paciente}")
def jcg_get_paciente_by_id(id_paciente: int):
    return jcg_buscar_paciente(id_paciente)

@jcg_paciente_router.get("/{id_paciente}/citas")
def jcg_get_citas_por_paciente(id_paciente: int):
    return jcg_obtener_citas_paciente(id_paciente)

@jcg_paciente_router.get("/{id_paciente}/consultas")
def jcg_get_consultas_por_paciente(id_paciente: int):
    return jcg_obtener_consultas_paciente(id_paciente)

@jcg_paciente_router.post("")
def jcg_post_paciente(jcg_paciente: JcgPacienteCreate):
    return jcg_crear_paciente(jcg_paciente)

@jcg_paciente_router.put("/{id_paciente}")
def jcg_put_paciente(id_paciente: int, jcg_paciente: JcgPacienteUpdate):
    return jcg_actualizar_paciente(id_paciente, jcg_paciente)

@jcg_paciente_router.delete("/{id_paciente}")
def jcg_delete_paciente(id_paciente: int):
    return jcg_eliminar_paciente(id_paciente)
