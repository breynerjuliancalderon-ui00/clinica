from fastapi import APIRouter, Depends
from models.jcg_models import JcgCitaCreate, JcgCitaUpdate
from security.jcg_security import jcg_verificar_token
from controllers.jcg_controller_cita import (
    jcg_listar_citas,
    jcg_buscar_cita,
    jcg_crear_cita,
    jcg_actualizar_cita,
    jcg_eliminar_cita
)

jcg_cita_router = APIRouter(
    prefix="/jcg/citas",
    tags=["Citas"],
    dependencies=[Depends(jcg_verificar_token)]
)

@jcg_cita_router.get("")
def jcg_get_citas():
    return jcg_listar_citas()

@jcg_cita_router.get("/{id_cita}")
def jcg_get_cita_by_id(id_cita: int):
    return jcg_buscar_cita(id_cita)

@jcg_cita_router.post("")
def jcg_post_cita(jcg_cita: JcgCitaCreate):
    return jcg_crear_cita(jcg_cita)

@jcg_cita_router.put("/{id_cita}")
def jcg_put_cita(id_cita: int, jcg_cita: JcgCitaUpdate):
    return jcg_actualizar_cita(id_cita, jcg_cita)

@jcg_cita_router.delete("/{id_cita}")
def jcg_delete_cita(id_cita: int):
    return jcg_eliminar_cita(id_cita)
