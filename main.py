from fastapi import FastAPI
import uvicorn

from routers.jcg_auth import jcg_auth_router
from routers.jcg_route_paciente import jcg_paciente_router
from routers.jcg_route_medico import jcg_medico_router
from routers.jcg_route_especialidad import jcg_especialidad_router
from routers.jcg_route_cita import jcg_cita_router
from routers.jcg_route_consulta import jcg_consulta_router

app = FastAPI(
    title="API REST Clínica Salud Integral",
    description="API RESTful modular en Python con FastAPI y PostgreSQL (sin ORM), protegida con JWT. Actividad individual Ficha 3312744.",
    version="1.0.0"
)

# Inclusión de Enrutadores Modularizados
app.include_router(jcg_auth_router)
app.include_router(jcg_paciente_router)
app.include_router(jcg_medico_router)
app.include_router(jcg_especialidad_router)
app.include_router(jcg_cita_router)
app.include_router(jcg_consulta_router)

@app.get("/", tags=["Inicio"])
def jcg_root():
    return {
        "mensaje": "Bienvenido a la API REST de la Clínica Salud Integral",
        "ficha": "3312744",
        "documentacion": "/docs",
        "estado": "Servicio Activo"
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
