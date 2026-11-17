import os

def limpiarTerm():
    if os.name == "nt":  # Windows
        os.system("cls")
    else:  # UNIX
        os.system("clear")


def menuInicio():
    limpiarTerm()
    respuesta = 0
    while respuesta == 0:
        print("ya mero")


def logon(usr: str, psswd: str):
    # verificar que:
    #   no sea nulo
    #   contrasenia no menor o mayor de 8 a 64 caracteres
    #   usuario no menor o mayor de 5 a 20 caracteres
    #   la contrasenia son caracteres y numeros
    #   El usuario solo puede ser numero

    respuesta = False

    if usr != "" and psswd != "":
        if (len(usr) >= 5 and len(usr) <= 20) and ( len(psswd) >= 8 and len(psswd) <= 64):
            if usr.isdigit():
                respuesta = True
        else:
            respuesta = False
    else:
        respuesta = False

    return respuesta


def main():
    intentos = 3
    while intentos > 0:
        limpiarTerm()
        usuario = input("Usuario (De 5 a 20 Caracteres): ").strip()
        contrasenia = input("Contrasenia (De 8 a 64 Caracteres): ").strip()
        if logon(usuario, contrasenia) == True:
            print("Inicio de sesión exitoso")
            menuInicio()
            break
        else:
            print("Usuario o contraseña incorrectos")
            print("intenta de nuevo")
            intentos = intentos - 1

if __name__ == "__main__":
    main()
