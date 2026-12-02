from fastapi import APIRouter, Body, HTTPException, status
from security.jcg_security import jcg_crear_token
from database.jcg_database import jcg_get_connection

jcg_auth_router = APIRouter(
    prefix="/jcg/auth",
    tags=["Autenticación"]
)

@jcg_auth_router.post("/login")
def jcg_login(login: str = Body(), password: str = Body()):
    try:
        jcg_conexion = jcg_get_connection()
        jcg_cursor = jcg_conexion.cursor()
        
        # Se ejecuta la consulta a la base de datos
        jcg_cursor.execute(
            "SELECT id_usuario, username, password, rol FROM jcg_usuarios WHERE username = %s AND password = %s",
            (login, password)
        )
        jcg_usuario = jcg_cursor.fetchone()
        jcg_cursor.close()
        jcg_conexion.close()

        # Si el usuario no existe o la clave está mal, fetchone() devuelve None.
        if jcg_usuario is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales inválidas"
            )

        jcg_token = jcg_crear_token(jcg_usuario)
        
        return {
            "access_token": jcg_token,
            "token_type": "bearer"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error en el login: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
