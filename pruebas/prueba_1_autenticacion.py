import jcg_cliente as c

c.iniciar_servidor()
try:
    c.peticion("1. Ruta principal de la API", "GET", "/", con_token=False)
    c.peticion("2. Acceso a ruta protegida SIN token", "GET", "/jcg/pacientes", con_token=False)
    c.peticion("3. Login con credenciales incorrectas", "POST", "/jcg/auth/login",
               {"login": "admin", "password": "clave_mala"}, con_token=False)
    c.login()
    c.peticion("5. Acceso a ruta protegida CON token", "GET", "/jcg/pacientes", max_items=2)
    c.TOKEN = "token.invalido.123"
    c.peticion("6. Acceso con token inválido", "GET", "/jcg/pacientes")
finally:
    c.detener_servidor()
