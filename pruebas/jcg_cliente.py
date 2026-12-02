"""Cliente de pruebas para la API REST Clínica Salud Integral (JCG).
Levanta el servidor uvicorn si no está activo, envía peticiones HTTP
reales con urllib y muestra el método, la ruta, el cuerpo enviado,
el código de estado y la respuesta del servidor."""
import json, os, subprocess, sys, time, urllib.request, urllib.error

BASE = "http://127.0.0.1:8000"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_proceso = None
TOKEN = None


def iniciar_servidor():
    global _proceso
    try:
        urllib.request.urlopen(BASE + "/", timeout=1)
        print("Servidor ya activo en", BASE)
        return
    except Exception:
        pass
    _proceso = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
        cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(40):
        try:
            urllib.request.urlopen(BASE + "/", timeout=1)
            print("Servidor uvicorn iniciado en", BASE)
            return
        except Exception:
            time.sleep(0.5)
    print("No se pudo iniciar el servidor")
    sys.exit(1)


def detener_servidor():
    if _proceso:
        _proceso.terminate()
        print("\nServidor detenido.")


def peticion(titulo, metodo, ruta, cuerpo=None, con_token=True, max_items=3):
    print("\n" + "=" * 90)
    print(titulo)
    print("-" * 90)
    print(f"{metodo} {ruta}" + ("   [Authorization: Bearer <token>]" if con_token and TOKEN else "   [sin token]"))
    datos = None
    cabeceras = {"Content-Type": "application/json"}
    if con_token and TOKEN:
        cabeceras["Authorization"] = "Bearer " + TOKEN
    if cuerpo is not None:
        print("Body:", json.dumps(cuerpo, ensure_ascii=False))
        datos = json.dumps(cuerpo).encode("utf-8")
    req = urllib.request.Request(BASE + ruta, data=datos, headers=cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(req) as r:
            codigo, texto = r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        codigo, texto = e.code, e.read().decode("utf-8")
    try:
        resp = json.loads(texto)
    except Exception:
        resp = texto
    print("Status:", codigo)
    mostrar = resp
    if isinstance(resp, list) and len(resp) > max_items:
        mostrar = resp[-max_items:]
        print(f"Respuesta: lista con {len(resp)} registros (se muestran los últimos {max_items})")
    else:
        print("Respuesta:")
    print(json.dumps(mostrar, ensure_ascii=False, indent=2, default=str))
    return codigo, resp


def login():
    global TOKEN
    codigo, resp = peticion("LOGIN - Generar token JWT", "POST", "/jcg/auth/login",
                            {"login": "admin", "password": "admin123"}, con_token=False)
    TOKEN = resp.get("access_token") if isinstance(resp, dict) else None
    return TOKEN


def ultimo_id(ruta, campo):
    req = urllib.request.Request(BASE + ruta, headers={"Authorization": "Bearer " + TOKEN})
    with urllib.request.urlopen(req) as r:
        lista = json.loads(r.read().decode("utf-8"))
    return max(x[campo] for x in lista) if lista else None
