from fastapi import APIRouter, Depends
from models.jcg_models import JcgConsultaCreate, JcgConsultaUpdate
from security.jcg_security import jcg_verificar_token
from controllers.jcg_controller_consulta import (
    jcg_listar_consultas,
    jcg_buscar_consulta,
    jcg_crear_consulta,
    jcg_actualizar_consulta,
    jcg_eliminar_consulta
)

jcg_consulta_router = APIRouter(
    prefix="/jcg/consultas",
    tags=["Consultas"],
    dependencies=[Depends(jcg_verificar_token)]
)

@jcg_consulta_router.get("")
def jcg_get_consultas():
    return jcg_listar_consultas()

@jcg_consulta_router.get("/{id_consulta}")
def jcg_get_consulta_by_id(id_consulta: int):
    return jcg_buscar_consulta(id_consulta)

@jcg_consulta_router.post("")
def jcg_post_consulta(jcg_consulta: JcgConsultaCreate):
    return jcg_crear_consulta(jcg_consulta)

@jcg_consulta_router.put("/{id_consulta}")
def jcg_put_consulta(id_consulta: int, jcg_consulta: JcgConsultaUpdate):
    return jcg_actualizar_consulta(id_consulta, jcg_consulta)

@jcg_consulta_router.delete("/{id_consulta}")
def jcg_delete_consulta(id_consulta: int):
    return jcg_eliminar_consulta(id_consulta)
