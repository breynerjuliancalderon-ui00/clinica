from fastapi import APIRouter, Depends
from models.jcg_models import JcgMedicoCreate, JcgMedicoUpdate
from security.jcg_security import jcg_verificar_token
from controllers.jcg_controller_medico import (
    jcg_listar_medicos,
    jcg_buscar_medico,
    jcg_crear_medico,
    jcg_actualizar_medico,
    jcg_eliminar_medico,
    jcg_obtener_citas_medico
)

jcg_medico_router = APIRouter(
    prefix="/jcg/medicos",
    tags=["Médicos"],
    dependencies=[Depends(jcg_verificar_token)]
)

@jcg_medico_router.get("")
def jcg_get_medicos():
    return jcg_listar_medicos()

@jcg_medico_router.get("/{id_medico}")
def jcg_get_medico_by_id(id_medico: int):
    return jcg_buscar_medico(id_medico)

@jcg_medico_router.get("/{id_medico}/citas")
def jcg_get_citas_por_medico(id_medico: int):
    return jcg_obtener_citas_medico(id_medico)

@jcg_medico_router.post("")
def jcg_post_medico(jcg_medico: JcgMedicoCreate):
    return jcg_crear_medico(jcg_medico)

@jcg_medico_router.put("/{id_medico}")
def jcg_put_medico(id_medico: int, jcg_medico: JcgMedicoUpdate):
    return jcg_actualizar_medico(id_medico, jcg_medico)

@jcg_medico_router.delete("/{id_medico}")
def jcg_delete_medico(id_medico: int):
    return jcg_eliminar_medico(id_medico)
