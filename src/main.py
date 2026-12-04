import os, json, hashlib
from time import sleep
from datetime import date


#region Variables
# --------- Constantes ---------
ARCHIVO_USUARIO = "usuarios.json"
ARCHIVO_ALUMNO = "alumnos.json"
PESO_CALIFICACION = 0.30
PESO_EXAMEN = 0.50
PESO_TRABAJOS = 0.20
CALIFICACION_MINIMA = 0
CALIFICACION_MAXIMA = 10
CALIFICACION_APROVATORIA = 7

# --------- Grupos ---------
GRUPOS = {"A", "B", "C", "D", "E", "F", "G"}

# --------- Lista global de alumnos ---------
# Lista global: aquí viven TODOS los alumnos mientras el programa corre.
# Puede crecer indefinidamente.
alumnos = []

#endregion

#region Definicion_Pantallas
def llamar_pantallas(_llamar:str):
    match _llamar:
        case "logon":
            print(" +====================== Logon =======================+")
            print("||  1.- Registrarse                                   ||")
            print("||  2.- Iniciar sesión                                ||")
            print("||  3.- Salir                                         ||")
            print(" +====================================================+")

        case "principal":
            print("+================ MENU PRINCIPAL ===================+")
            print("||                                                 ||")
            print("|| 1.- Registrar Alumno                            ||")
            print("|| 2.- Consultar Alumno                            ||")
            print("|| 3.- Consultar Reportes de Evaluación            ||")
            print("|| 0.- Salir                                       ||")
            print("||                                                 ||")
            print("+===================================================+")

        case "carrera":
            print(" +===================== Carreras =====================+")
            print("|| 1.- Sistemas Computacionales                       ||")
            print("|| 2.- Ingeniería Industrial                          ||")
            print("|| 3.- Ingeniería en Agronegocios                     ||")
            print("|| 4.- Ingeniería en Seguridad Informática y Redes    ||")
            print("|| 5.- Ingeniería de software                         ||")
            print("|| 6.- Ingeniería Civil                               ||")
            print("|| 7.- Ingeniería Ambiental                           ||")
            print(" +====================================================+")

        case "turno":
            print(" +====================== Turnos =======================+")
            print("||  1.- Matutino                                      ||")
            print("||  2.- Vespertino                                    ||")
            print(" +====================================================+")

        case "registarAlumno":
            print(" +================ Registrar Alumno ==================+")
            print("||  0.- Salir                                         ||")
            print("||  1.- Ingresar Nombre                               ||")
            print("||  2.- Ingresar Carrera                              ||")
            print("||  3.- Ingresar Turno                                ||")
            print("||  4.- Asignar Grupo                                 ||")
            print("||  5.- Guardar y Regresar                            ||")
            print(" +====================================================+")

        case "consultarAlumno":
            print(" +=========================== Consultar Alumnos ============================+")
            print("||  Valores de:                   Niveles de calificacion:                 ||")
            print("||  Examen:", PESO_EXAMEN,"% Trabajos:", PESO_TRABAJOS,"% Minima: ", CALIFICACION_MINIMA," Maxima:", CALIFICACION_MAXIMA,"Aprovatorio: ", CALIFICACION_APROVATORIA,"  ||")
            print("||  Para salir presione 0 o 1 para modificar                               ||")
            print(" +==========================================================================+")

        case "reportesEvaluacion":
            print(" +=============== Reportes de Evaluación ==============+")
            print("||  1.- Asignar/Modificar Calificación                ||")
            print("||  0.- Salir                                         ||")
            print(" +=====================================================+")

        case _:
            return "Llama el menu carrera, turno, registrarAlum y otras"
#endregion

#region Funciones
# --------- Limpiar terminal ---------
def limpiarTerm():
    sleep(1)
    if os.name == "nt":  # Windows
        os.system("cls")
    else:  # UNIX
        os.system("clear")

# --------- Crear y cargar el archivo_USUARIO Usuarios ---------
def cargar_usuarios():
    if not os.path.exists(ARCHIVO_USUARIO):
        return {}
    with open(ARCHIVO_USUARIO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_usuarios(usuarios):
    with open(ARCHIVO_USUARIO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

# --------- Hashear Contrasenia ---------
def hash_contrasenia(_password:str) -> str:
    return hashlib.sha256(_password.encode("utf-8")).hexdigest()

# --------- Validar Usuario ---------
def validar_usuario(_usr:str) -> bool:
    if not (5 <= len(_usr) <= 14):
        print("El usuario debe de tener de 5 a 14 caracteres")
        return False

    if not _usr.isdigit():
        print("El nombre de usuario debe contener solo números.")
        return False

    return True

# --------- Validar Usuario y contrasenia ---------
def validar_usuarioContrasenia(_usr:str, _psswd:str) -> bool:
    # verificar que:
    #   no sea nulo
    #   contrasenia no menor o mayor de 8 a 14 caracteres
    #   usuario no menor o mayor de 5 a 14 caracteres
    #   la contrasenia son caracteres y numeros
    #   El usuario solo puede ser numero
    # falta comparar una contrasenia real
    #
    if not _usr or not _psswd:
        print("El usuario y la contraseña no pueden estar vacíos.")
        return False

    if not validar_usuario(_usr):
        return False

    if not (8 <= len(_psswd) <= 14):
        print("La contraseña debe tener entre 8 y 14 caracteres.")
        return False

    if not ( any(c.isalpha() for c in _psswd)
        and any(c.isdigit() for c in _psswd) ):
        print("La contraseña debe contener al menos una letra y un número.")
        return False

    return True

# --------- Registrar Usuario ---------
def registrar():

    # agregar un validar contrasenia
    # para ver si esta correcta con la que se agrega

    usuarios = cargar_usuarios()
    while True:
        usuario = input("Ingrese nuevo usuario: ").strip()

        if not usuario:
            print("El usuario no puesde estar vacío.")
            continue
        if usuario in usuarios:
            print("El usuario ya existe.")
            continue
        if not validar_usuario(usuario):
            continue

        password = input("Ingrese contraseña: ")

        if not validar_usuarioContrasenia(usuario, password):
            print("Vuelva a intentar\n")
            continue

        usuarios[usuario] = hash_contrasenia(password)
        guardar_usuarios(usuarios)
        print("Usuario registrado correctamente.")

        print("Registrar otro usuario? ('S' para registar otro, o enter/cualquier letra para salir). ")
        opt = input(": ")
        opt = opt.upper()

        if opt != 'S':
            break

# --------- Iniciar sesion ---------
def logon():
    usuarios = cargar_usuarios()
    usuario = input("Usuario (ingresa de 5 a 14 caracteres): ").strip()
    password = input("Contraseña (ingresa de 8 a 14 caracteres): ")

    if usuario in usuarios and usuarios[usuario] == hash_contrasenia(password):
        print("Inicio de sesión exitoso.")
        return True
    else:
        print("Usuario o contraseña incorrectos.")
        return False

#endregion

#region Funciones_Alumnos
# --------- Crear y cargar el archivo Alumnos ---------
def cargar_alumnos():
    global alumnos
    if not os.path.exists(ARCHIVO_ALUMNO):
        alumnos = []
    else:
        with open(ARCHIVO_ALUMNO, "r", encoding="utf-8") as f:
            alumnos = json.load(f)
    return alumnos

def guardar_alumnos():
    with open(ARCHIVO_ALUMNO, "w", encoding="utf-8") as f:
        json.dump(alumnos, f, ensure_ascii=False, indent=4)

# ---------- Utilidades ----------
def _siguiente_id():
    if not alumnos:
        return "0001"
    mayor = max(int(a["_Id"]) for a in alumnos)
    return str(mayor + 1).zfill(4)

def _entero(_valor, _campo):
    try:
        return int(_valor)
    except (ValueError, TypeError):
        raise ValueError(f"El campo '{_campo}' debe ser un número entero")

def _decimal(_valor, _campo):
    try:
        return float(_valor)
    except (ValueError, TypeError):
        raise ValueError(f"El campo '{_campo}' debe ser un número")

# ---------- Alta al alumno ----------
def agregar_alumno(_nombre:str, _carrera:int, _anioIngreso, _matricula:str, _turno:int, _grupo:str, _grado=1, _esActivo=True):
    _anioIngreso = _entero(_anioIngreso, "anioIngreso")
    _matricula   = str(_entero(_matricula, "matricula"))   # numérica, pero string en JSON

    if any(a["matricula"] == _matricula for a in alumnos):
        raise ValueError(f"Ya existe un alumno con matrícula {_matricula}")

    alumno = {
        "_Id": _siguiente_id(),
        "nombre": _nombre,
        "carrera": _carrera,
        "anioIngreso": _anioIngreso,
        "matricula": _matricula,
        "calificaciones": {
            "parcial_1": None,
            "parcial_2": None,
            "parcial_3": None
        },
        "promedio": None,
        "turno": _turno,
        "grupo": _grupo,
        "grado": _grado,
        "esActivo": _esActivo
    }
    alumnos.append(alumno)
    guardar_alumnos()
    return alumno

# ---------- Calculos ----------
def calcular_parcial(_asistencia: float, _examen: float, _trabajos: float):
    # Aplica los porcentajes y redondea a 2 decimales
    resultado = (_asistencia * PESO_CALIFICACION) + (_examen * PESO_EXAMEN) + (_trabajos * PESO_TRABAJOS)
    return round(resultado, 2)

# ---------- Paso 2: calificaciones + promedio ----------
def set_calificaciones(_matricula, _cal1, _cal2, _cal3):
    alumno = buscar_por_matricula(_matricula)
    if alumno is None:
        raise ValueError(f"No existe alumno con matrícula {_matricula}")

    _cal1 = _decimal(_cal1, "parcial_1")
    _cal2 = _decimal(_cal2, "parcial_2")
    _cal3 = _decimal(_cal3, "parcial_3")

    alumno["calificaciones"] = {
        "parcial_1": _cal1,
        "parcial_2": _cal2,
        "parcial_3": _cal3
    }
    alumno["promedio"] = round((_cal1 + _cal2 + _cal3) / 3, 2)
    guardar_alumnos()
    return alumno

# ---------- Búsquedas ----------
def buscar_por_matricula(_matricula):
    _matricula = str(_matricula)
    for a in alumnos:
        if a["matricula"] == _matricula:
            return a
    return None

def buscar_por_nombre(_nombre):
    consulta = " ".join(str(_nombre).split()).lower()
    if not consulta:
        return None
    for a in alumnos:
        if consulta in " ".join(a["nombre"].split()).lower():
            return a
    return None

# ---------- Validar Nombre de alumno ----------
def validar_nombre(_nombre:str):
    if not _nombre or _nombre.strip() == "":
        print("El nombre no puede estar vacío.")
        return None

    if not (15 <= len(_nombre) <= 50):
        print("El nombre del alumno no cumplen con la longitud permitida")
        return None

    for letra in _nombre:
        if not (letra.isalpha() or letra.isspace()):
            print("El nombre contiene números o caracteres especiales.")
            return None

    return " ".join(palabra.capitalize() for palabra in _nombre.split())

# ---------- Matricula ----------
def generar_matricula(_carrera:int, _id_estudiante:int)-> str:
    #   26      04          1154
    #   Anio    carrera     id Estudiante

    fecha = date.today().year
    anio = fecha % 100

    genMatri = f"{anio:02d}{_carrera:02d}{_id_estudiante:04d}"

    return genMatri

# --------- Pedir nombre alumno ---------
def pedir_nombre():
    while True:
        nombreOk = validar_nombre(input("Ingrese el nombre del alumno: ").strip())
        if nombreOk:
            return nombreOk
        print("Vuelva a intentar\n")

# --------- Pedir carrera ---------
def pedir_carrera():
    while True:
        llamar_pantallas("carrera")
        try:
            carrera = int(input("Seleccione una carrera: "))
        except ValueError:
            carrera = 0
        if 1 <= carrera <= 7:
            return carrera
        print("La opcion de carrera no es valida")

# --------- Pedir turno ---------
def pedir_turno():
    while True:
        llamar_pantallas("turno")
        try:
            turno = int(input("Seleccione un turno: "))
        except ValueError:
            turno = 0
        if 1 <= turno <= 2:
            return turno
        print("La opcion de turno no es valida")

# --------- Pedir grupo ---------
def pedir_grupo():
    while True:
        grupo = input("Asignar un grupo: (A, B, C, D, E, F, G ) ").strip().upper()

        if not grupo.isalnum():
            print("El grupo debe ser alfanumérico")
            continue

        if len(grupo) > 4:
            print("El grupo sobrepasa de 4 caracteres")
            continue

        if len(grupo) != 4 or not grupo[0].isalpha() or not grupo[1:].isdigit():
            print("El grupo debe de tener 4 caracteres en esta forma 'A301'.")
            continue

        if grupo[0] not in GRUPOS:
            print("El grupo debe iniciar con una letra de A a G")
            continue

        return grupo

# --------- Calificaciones (HU4 - HU6) ---------
def pedir_calificacion(_campo):
    """Captura una calificacion decimal de 0 a 10 (HU4 CA2 - CA3).
    Texto -> 'Error, favor de ingresar un valor numérico'.
    Fuera de rango -> 'Calificación fuera del rango permitido'.
    No avanza hasta que el valor sea valido."""
    while True:
        texto = input(f"{_campo} (0 a 10): ").strip()
        try:
            valor = _decimal(texto, _campo)
        except ValueError:
            print("Error, favor de ingresar un valor numérico")
            continue
        if valor < CALIFICACION_MINIMA or valor > CALIFICACION_MAXIMA:
            print("Calificación fuera del rango permitido")
            continue
        return valor

def pedir_parcial(_num):
    """Captura asistencia, examen y trabajos de un parcial (HU4 CA1)
    y devuelve la calificacion del parcial (HU5: 0.30 / 0.50 / 0.20, round 2)."""
    print(f"--- Parcial {_num} ---")
    asistencia = pedir_calificacion("Asistencia")
    examen     = pedir_calificacion("Examen")
    trabajos   = pedir_calificacion("Trabajos")
    return calcular_parcial(asistencia, examen, trabajos)

def pedir_parcial_a_cambiar():
    """Menu para elegir que parcial modificar sin tocar los demas.
    Regresa 1, 2, 3 o 0 (cancelar)."""
    while True:
        opcion = input("Que parcial deseas cambiar? (1, 2, 3 / 0 cancelar): ").strip()
        if opcion == "0":
            return 0
        if opcion in ("1", "2", "3"):
            return int(opcion)
        print("Opcion no valida")

def calcular_estado(_promedio):
    """HU6 CA2: APROBADO si el promedio es >= a la calificacion aprovatoria,
    si no REPROBADO. Sin promedio -> 'Sin calificaciones'."""
    if _promedio is None:
        return "Sin calificaciones"
    if _promedio >= CALIFICACION_APROVATORIA:
        return "APROBADO"
    return "REPROBADO"

# --------- Registrar Alumno ---------
def registrarAlumno():
    cargar_alumnos()

    nombre = ""
    carrera = 0
    turno = 0
    grupo = ""

    while True:
        llamar_pantallas("registarAlumno")

        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Intenta de nuevo, debes de ingresar un número.")
            limpiarTerm()
            continue

        match opcion:
            case 1:
                nombre = pedir_nombre()
                print(f"Nombre registrado: {nombre}")

            case 2:
                carrera = pedir_carrera()

            case 3:
                turno = pedir_turno()

            case 4:
                grupo = pedir_grupo()
                print(f"Grupo asignado: {grupo}")

            case 5:
                faltan = []
                if not nombre:
                    faltan.append("nombre")
                if not carrera:
                    faltan.append("carrera")
                if not turno:
                    faltan.append("turno")
                if not grupo:
                    faltan.append("grupo")

                if faltan:
                    print("Llenar todos los campos")
                    print(f"Faltan: {', '.join(faltan)}")

                    if not nombre:
                        nombre = pedir_nombre()
                    if not carrera:
                        carrera = pedir_carrera()
                    if not turno:
                        turno = pedir_turno()
                    if not grupo:
                        grupo = pedir_grupo()

                idAlumno = int(_siguiente_id())
                matricula = generar_matricula(carrera, idAlumno)
                try:
                    agregar_alumno(nombre, carrera, date.today().year, matricula, turno, grupo, 1, True)
                except ValueError as e:
                    print(e)
                else:
                    print(f"Matricula generada: {matricula}")
                    print("Registro exitoso")
                    return

            case 0:
                print("Registro cancelado.")
                return

            case _:
                print("Opcion no valida")

        limpiarTerm()

# --------- Consultar Alumno ---------
def consultarAlumnos():
    cargar_alumnos()

    llamar_pantallas("consultarAlumno")
    dato = input("Matrícula o nombre del alumno: ").strip()

    if dato == "0":
        return 0

    if dato == "1":
        return consultarReportes()

    alumno = buscar_por_matricula(dato)
    if alumno is None:
        alumno = buscar_por_nombre(dato)

    if alumno is None:
        print("No se encontró el alumno")
        return 0

    print("================= Datos del alumno =================")
    print(f"Matricula : {alumno['matricula']}")
    print(f"Nombre    : {alumno['nombre']}")
    print(f"Carrera   : {alumno['carrera']}")
    print(f"Anio      : {alumno['anioIngreso']}")
    print(f"Turno     : {alumno['turno']}")
    print(f"Grupo     : {alumno['grupo']}")
    print(f"Grado     : {alumno['grado']}")
    print(f"Parcial 1 : {alumno['calificaciones']['parcial_1']}")
    print(f"Parcial 2 : {alumno['calificaciones']['parcial_2']}")
    print(f"Parcial 3 : {alumno['calificaciones']['parcial_3']}")
    print(f"Promedio  : {alumno['promedio']}")
    print(f"Estado    : {calcular_estado(alumno['promedio'])}")
    print(f"Es activo : {alumno['esActivo']}")
    print(f"Id        : {alumno['_Id']}")
    input("Presione ENTER para continuar...")
    return 0

# --------- Consultar Reportes de Evaluacion ---------
def consultarReportes():
    cargar_alumnos()

    llamar_pantallas("reportesEvaluacion")
    dato = input("Matrícula o nombre del alumno: ").strip()

    if dato == "0":
        return 0

    alumno = buscar_por_matricula(dato)
    if alumno is None:
        alumno = buscar_por_nombre(dato)

    if alumno is None:
        print("No se encontró el alumno")
        return 0

    while True:
        cal = alumno["calificaciones"]
        parcial1 = cal["parcial_1"]
        parcial2 = cal["parcial_2"]
        parcial3 = cal["parcial_3"]
        promedio = alumno["promedio"]

        print("================= Calificaciones ==================")
        print(f"Alumno   : {alumno['nombre']}")
        print(f"Matricula: {alumno['matricula']}")
        print(f"Parcial 1: {parcial1}")
        print(f"Parcial 2: {parcial2}")
        print(f"Parcial 3: {parcial3}")
        print(f"Promedio : {promedio}")
        print(f"Estado   : {calcular_estado(promedio)}")
        llamar_pantallas("reportesEvaluacion")

        opcion = input("Seleccione una opcion: ").strip()

        match opcion:
            case "1":
                if parcial1 is None and parcial2 is None and parcial3 is None:
                    nuevo1 = pedir_parcial(1)
                    nuevo2 = pedir_parcial(2)
                    nuevo3 = pedir_parcial(3)
                    set_calificaciones(alumno["matricula"], nuevo1, nuevo2, nuevo3)
                else:
                    cual = pedir_parcial_a_cambiar()
                    if cual == 0:
                        continue
                    nuevo = pedir_parcial(cual)
                    if cual == 1:
                        set_calificaciones(alumno["matricula"], nuevo, parcial2, parcial3)
                    elif cual == 2:
                        set_calificaciones(alumno["matricula"], parcial1, nuevo, parcial3)
                    else:
                        set_calificaciones(alumno["matricula"], parcial1, parcial2, nuevo)
                print("Calificación guardada")
                alumno = buscar_por_matricula(alumno["matricula"])

            case "0":
                return 0

            case _:
                print("Opcion no valida")

        limpiarTerm()

# --------- Principal ---------
def menuInicio():
    limpiarTerm()
    respuesta = 0
    while True:
        llamar_pantallas("principal")

        try:
            respuesta = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Intenta de nuevo, debes de ingresar un número.")
            limpiarTerm()
            continue

        match respuesta:
            case 1:
                print("Registrar Alumno")
                limpiarTerm()
                registrarAlumno()
            case 2:
                print("Consultar Alumno")
                limpiarTerm()
                consultarAlumnos()
            case 3:
                print("Consultar Reportes de Evaluación")
                limpiarTerm()
                consultarReportes()

            case 0:
                print("Salir")
                limpiarTerm()
                print("Saliendo del programa...")
                break
            case _:
                print("Opcion no valida")

        if respuesta != 0:
            sleep(1)
            limpiarTerm()

#endregion

def main():
    intentos = 3
    while intentos > 0:
        limpiarTerm()
        llamar_pantallas("logon")

        opt = input("Opcion (solo numeros): ").strip()

        if opt == "1":
            registrar()
        elif opt == "2":
            if logon():
                menuInicio()
                break
            else:
                limpiarTerm()
                intentos -= 1
        elif opt == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion invalida. Intente de nuevo")
            intentos -= 1

if __name__ == "__main__":
#    main()
    menuInicio()
#    consultarAlumnos()
