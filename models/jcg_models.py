from pydantic import BaseModel
from typing import Optional
from datetime import date, time

# --- MODELOS DE AUTENTICACIÓN ---
class JcgLogin(BaseModel):
    username: str
    password: str

class JcgToken(BaseModel):
    access_token: str
    token_type: str = "bearer"


# --- MODELO DE ESPECIALIDAD ---
class JcgEspecialidadBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    estado: Optional[str] = "ACTIVO"

class JcgEspecialidadCreate(JcgEspecialidadBase):
    pass

class JcgEspecialidadUpdate(JcgEspecialidadBase):
    pass

class JcgEspecialidad(JcgEspecialidadBase):
    id_especialidad: int


# --- MODELO DE MÉDICO ---
class JcgMedicoBase(BaseModel):
    identificacion: str
    nombres: str
    apellidos: str
    telefono: Optional[str] = None
    correo: Optional[str] = None
    id_especialidad: int
    estado: Optional[str] = "ACTIVO"

class JcgMedicoCreate(JcgMedicoBase):
    pass

class JcgMedicoUpdate(JcgMedicoBase):
    pass

class JcgMedico(JcgMedicoBase):
    id_medico: int


# --- MODELO DE PACIENTE ---
class JcgPacienteBase(BaseModel):
    identificacion: str
    nombres: str
    apellidos: str
    fecha_nacimiento: Optional[date] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    direccion: Optional[str] = None
    estado: Optional[str] = "ACTIVO"

class JcgPacienteCreate(JcgPacienteBase):
    pass

class JcgPacienteUpdate(JcgPacienteBase):
    pass

class JcgPaciente(JcgPacienteBase):
    id_paciente: int


# --- MODELO DE CITA ---
class JcgCitaBase(BaseModel):
    id_paciente: int
    id_medico: int
    fecha: date
    hora: time
    motivo: Optional[str] = None
    estado: Optional[str] = "PROGRAMADA"

class JcgCitaCreate(JcgCitaBase):
    pass

class JcgCitaUpdate(JcgCitaBase):
    pass

class JcgCita(JcgCitaBase):
    id_cita: int


# --- MODELO DE CONSULTA ---
class JcgConsultaBase(BaseModel):
    id_cita: int
    fecha: date
    motivo: Optional[str] = None
    diagnostico: Optional[str] = None
    observaciones: Optional[str] = None
    tratamiento: Optional[str] = None

class JcgConsultaCreate(JcgConsultaBase):
    pass

class JcgConsultaUpdate(JcgConsultaBase):
    pass

class JcgConsulta(JcgConsultaBase):
    id_consulta: int
