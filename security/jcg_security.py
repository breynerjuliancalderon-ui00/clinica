import os
from datetime import datetime, timedelta
from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

JCG_SECRET_KEY = os.getenv("JCG_SECRET_KEY", "jcg_clave_secreta_super_segura_clinica_3312744")
JCG_ALGORITHM = "HS256"
JCG_ACCESS_TOKEN_EXPIRE_MINUTES = 60

jcg_bearer_scheme = HTTPBearer()

def jcg_crear_token(usuario_data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Genera un token JWT a partir de los datos del usuario.
    """
    if not isinstance(usuario_data, dict):
        usuario_data = dict(usuario_data)
        
    sub_value = usuario_data.get("username") or usuario_data.get("correo") or usuario_data.get("identificacion") or "usuario"
    to_encode = {"sub": str(sub_value)}
    if "rol" in usuario_data:
        to_encode["rol"] = usuario_data["rol"]

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=JCG_ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    jcg_token = jwt.encode(to_encode, JCG_SECRET_KEY, algorithm=JCG_ALGORITHM)
    return jcg_token

def jcg_verificar_token(credentials: HTTPAuthorizationCredentials = Depends(jcg_bearer_scheme)) -> dict:
    """
    Verifica y valida el token JWT de las peticiones privadas.
    """
    jcg_token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token inválido o expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        jcg_payload = jwt.decode(jcg_token, JCG_SECRET_KEY, algorithms=[JCG_ALGORITHM])
        username: str = jcg_payload.get("sub")
        if username is None:
            raise credentials_exception
        return jcg_payload
    except JWTError:
        raise credentials_exception
