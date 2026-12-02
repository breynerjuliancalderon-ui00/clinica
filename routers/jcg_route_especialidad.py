from fastapi import APIRouter, Depends
from models.jcg_models import JcgEspecialidadCreate, JcgEspecialidadUpdate
from security.jcg_security import jcg_verificar_token
from controllers.jcg_controller_especialidad import (
    jcg_listar_especialidades,
    jcg_buscar_especialidad,
    jcg_crear_especialidad,
    jcg_actualizar_especialidad,
    jcg_eliminar_especialidad
)

jcg_especialidad_router = APIRouter(
    prefix="/jcg/especialidades",
    tags=["Especialidades"],
    dependencies=[Depends(jcg_verificar_token)]
)

@jcg_especialidad_router.get("")
def jcg_get_especialidades():
    return jcg_listar_especialidades()

@jcg_especialidad_router.get("/{id_especialidad}")
def jcg_get_especialidad_by_id(id_especialidad: int):
    return jcg_buscar_especialidad(id_especialidad)

@jcg_especialidad_router.post("")
def jcg_post_especialidad(jcg_especialidad: JcgEspecialidadCreate):
    return jcg_crear_especialidad(jcg_especialidad)

@jcg_especialidad_router.put("/{id_especialidad}")
def jcg_put_especialidad(id_especialidad: int, jcg_especialidad: JcgEspecialidadUpdate):
    return jcg_actualizar_especialidad(id_especialidad, jcg_especialidad)

@jcg_especialidad_router.delete("/{id_especialidad}")
def jcg_delete_especialidad(id_especialidad: int):
    return jcg_eliminar_especialidad(id_especialidad)
