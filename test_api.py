import requests

BASE_URL = "http://localhost:8000"
LOGIN_URL = f"{BASE_URL}/api/token/"
TURNOS_URL = f"{BASE_URL}/api/turnos/"
SERVICIOS_URL = f"{BASE_URL}/api/servicios/"

# Datos de login
login_data = {
    "username": "admin",
    "password": "turno2025"  # reemplaza con tu contraseña real
}

# Login
response = requests.post(LOGIN_URL, data=login_data)
if response.status_code == 200:
    tokens = response.json()
    access_token = tokens['access']
    headers = {"Authorization": f"Bearer {access_token}"}
    print("Login exitoso. Access token obtenido.")
else:
    print("Error en login:", response.json())
    exit()

# Crear múltiples servicios
servicios_ids = []
for i in range(1, 4):  # crea 3 servicios de prueba
    nuevo_servicio = {
        "nombre": f"Servicio de prueba {i}",
        "descripcion": f"Servicio creado automáticamente #{i}"
    }
    resp = requests.post(SERVICIOS_URL, json=nuevo_servicio, headers=headers)
    if resp.status_code == 201:
        servicio_id = resp.json()['id']
        servicios_ids.append(servicio_id)
        print("Servicio creado correctamente:", resp.json())
    else:
        print("Error creando servicio:", resp.json())

# Crear múltiples turnos
for i, servicio_id in enumerate(servicios_ids, start=1):
    nuevo_turno = {
        "servicio_id": servicio_id,
        "usuario": 1,  # id del superusuario
        "estado": "pendiente"
    }
    resp = requests.post(TURNOS_URL, json=nuevo_turno, headers=headers)
    if resp.status_code == 201:
        print("Turno creado correctamente:", resp.json())
    else:
        print("Error creando turno:", resp.json())

# Consultar todos los turnos
turnos_response = requests.get(TURNOS_URL, headers=headers)
if turnos_response.status_code == 200:
    print("Turnos actuales:", turnos_response.json())
else:
    print("Error consultando turnos:", turnos_response.json())
