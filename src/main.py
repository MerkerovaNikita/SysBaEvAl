import os, json, hashlib
from time import sleep

#region Variables
# --------- Constantes ---------
ARCHIVO = "usuarios.json"
PESO_CALIFICACION = 0.30
PESO_EXAMEN = 0.50
PESO_TRABAJOS = 0.20
CALIFICACION_MINIMA = 0
CALIFICACION_MAXIMA = 10
CALIFICACION_APROVATORIA = 6

#endregion

#region Definicion_Pantallas
def llamar_pantallas(_llamar:str):
    match _llamar:
        case "logon":
            print(" +====================== Turnos=======================+")
            print("||  1.- Registrarse                                   ||")
            print("||  2.- Iniciar sesión                                ||")
            print("||  3.- Salir                                         ||")
            print(" +====================================================+")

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
            print(" +====================== Turnos=======================+")
            print("||  1.- Matutino                                      ||")
            print("||  2.- Vespertino                                    ||")
            print(" +====================================================+")

        case "registarAlum":
           print(" +================ Registrar Alumno ==================+")
           print("||  1.- Ingresar Nombre                               ||")
           print("||  2.- Ingresar Carrera                              ||")
           print("||  3.- Ingresar Turno                                ||")
           print("||  4.- Guardar y Regresar                            ||")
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

        case _:
            return "Llama el menu carrera, turno, registrarAlum y otras"
#endregion

#region Funciones
# --------- Limpiar terminal ---------
def limpiarTerm():
    sleep(2)
    if os.name == "nt":  # Windows
        os.system("cls")
    else:  # UNIX
        os.system("clear")

# --------- Crear y cargar el archivo Usuarios ---------
def cargar_usuarios():
    if not os.path.exists(ARCHIVO):
        return {}
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_usuarios(usuarios):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

# --------- Hashear Contrasenia ---------
def hash_contrasenia(_password:str) -> str:
    return hashlib.sha256(_password.encode("utf-8")).hexdigest()

# --------- Validar Usuario y contrasenia ---------
def validar_usuarioContrasenia(_usr:str, _psswd:str) -> bool:
    # verificar que:
    #   no sea nulo
    #   contrasenia no menor o mayor de 8 a 64 caracteres
    #   usuario no menor o mayor de 5 a 20 caracteres
    #   la contrasenia son caracteres y numeros
    #   El usuario solo puede ser numero
    # falta comparar una contrasenia real
    #
    if not _usr or not _psswd:
        print("El usuario y la contraseña no pueden estar vacíos.")
        return False

    if not (8 <= len(_psswd) <= 64):
        print("La contraseña debe tener entre 8 y 64 caracteres.")
        return False

    if not (5 <= len(_usr) <= 20):
        print("El nombre de usuario debe tener entre 5 y 20 caracteres.")
        return False

    if not _usr.isdigit():
        print("El nombre de usuario debe contener solo números.")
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

        password = input("Ingrese contrase#a: ")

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
    usuario = input("Usuario (ingresa de 5 a 20 caracteres): ").strip()
    password = input("Contraseña (ingresa de 8 a 64 caracteres): ")

    if usuario in usuarios and usuarios[usuario] == hash_contrasenia(password):
        print("Inicio de sesión exitoso.")
        return True
    else:
        print("Usuario o contraseña incorrectos.")
        return False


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
            case 2:
                print("Consultar Alumno")
            case 3:
                print("Consultar Reportes de Evaluación")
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
                print("Inicio de sesión exitoso")
                sleep(2)
                menuInicio()
                break
            else:
                print("Usuario o contraseña incorrectos")
                sleep(2)
                limpiarTerm()
                intentos -= 1
        elif opt == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion invalida. Intente de nuevo")
            intentos -= 1


if __name__ == "__main__":
    main()
